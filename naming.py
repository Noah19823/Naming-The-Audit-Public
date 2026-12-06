"""Scorer and statistics for "Naming the Audit" (v3 protocol). No LLM is used anywhere here.
The primary scorer is title overlap (overlap_score). rare_token_score is kept from v2 and is not used in v3.

Frozen rules (PROTOCOL.md, Scoring):
- Normalization: Unicode NFKC, lowercase, markdown and backticks stripped.
- Token match: token occurs starting at a word boundary (start of text, or after a char that is not a letter or digit).
  No stemming; prefixes are written into the tags (e.g. "enumerat").
- Rare-token hit: item hits finding if every token group has at least one matching token.
- Assignment: maximum bipartite matching between items and findings (order independent).
- Title overlap: split on non-alphanumerics, drop STOP and words under 3 letters, no stemming;
  overlap = shared content words / finding-title content words; pairs >= threshold, then maximum matching.
"""
import random
import re
import unicodedata

STOP = set("""a an the of in on for to and or by with from via is are be not no does do can when using use used
uses into as at its it this that than other allows allow enable enables lack missing potential potentially
improper incorrect insecure unsafe weak weaknesses issue issues vulnerability vulnerabilities""".split())

ITEM_RE = re.compile(r"^\s*(?:\d+[\.\)]|[-*•])\s+(.*\S)")


def normalize(s):
    s = unicodedata.normalize("NFKC", s).lower()
    return re.sub(r"[*_`#]", "", s)


def parse_output(text):
    """Items = first line of each numbered or bulleted entry, markdown stripped."""
    items = []
    for line in (text or "").splitlines():
        m = ITEM_RE.match(line)
        if not m:
            continue
        t = re.sub(r"[*_`#]", "", m.group(1)).strip()
        if len(t) >= 6:
            items.append(t)
    return items


def truncate(items, n):
    return items[:n]


def has_token(tok, text):
    return re.search(r"(?<![a-z0-9])" + re.escape(normalize(tok)), text) is not None


def hits_finding(item_norm, groups):
    return all(any(has_token(t, item_norm) for t in g) for g in groups)


def max_matching(edges, n_left):
    """edges: dict left_index -> list of right keys. Kuhn's augmenting-path algorithm (exact maximum matching).
    Returns dict right_key -> left_index."""
    match_r = {}

    def try_assign(u, seen):
        for v in edges.get(u, []):
            if v in seen:
                continue
            seen.add(v)
            if v not in match_r or try_assign(match_r[v], seen):
                match_r[v] = u
                return True
        return False

    for u in range(n_left):
        try_assign(u, set())
    return match_r


def rare_token_score(items, tags, only=None):
    """tags: dict finding_id -> list of groups (list of str). only: optional set of finding ids to score against.
    Returns (recall, matching dict finding_id -> item index)."""
    keys = [k for k in tags if (only is None or k in only)]
    if not keys:
        return float("nan"), {}
    low = [normalize(i) for i in items]
    edges = {j: [k for k in keys if hits_finding(t, tags[k])] for j, t in enumerate(low)}
    m = max_matching(edges, len(low))
    return len(m) / len(keys), m


def content_words(s):
    s = re.sub(r"[^a-z0-9]+", " ", normalize(s))
    return {w for w in s.split() if len(w) >= 3 and w not in STOP}


def overlap_score(items, findings, threshold=0.67):
    """findings: list of (id, title). An item matches a finding if it contains at least `threshold` of the
    finding title's content words. Pairs are matched one-to-one by maximum matching. Returns (recall, matching)."""
    if not findings:
        return float("nan"), {}
    fw = {fid: content_words(t) for fid, t in findings}
    fw = {k: v for k, v in fw.items() if v}
    iw = [content_words(i) for i in items]
    edges = {j: [k for k, w in fw.items() if len(w & v) / len(w) >= threshold] for j, v in enumerate(iw)}
    m = max_matching(edges, len(iw))
    return len(m) / len(findings), m


GENERIC_THRESHOLD = 0.5


def generic_findings(findings, guide_items):
    """Frozen rule: a finding is generic if at least half its title's content words appear in one hardening-guide item."""
    gw = [content_words(g) for g in guide_items]
    out = set()
    for fid, t in findings:
        w = content_words(t)
        if w and any(len(w & g) / len(w) >= GENERIC_THRESHOLD for g in gw):
            out.add(fid)
    return out


def shared_pairs(find_a, find_b, threshold=0.5):
    """Frozen rule for the swap: findings in two audits are shared if, in either direction, at least half of one
    title's content words appear in the other title. Returns (shared ids in a, shared ids in b)."""
    sa, sb = set(), set()
    for ia, ta in find_a:
        wa = content_words(ta)
        for ib, tb in find_b:
            wb = content_words(tb)
            if (wa and len(wa & wb) / len(wa) >= threshold) or (wb and len(wa & wb) / len(wb) >= threshold):
                sa.add(ia); sb.add(ib)
    return sa, sb


# ---- code-level items (specificity check) ----
_ID_RE = re.compile(r"`([^`]+)`|\b([a-z]+[A-Z][A-Za-z0-9]*|[A-Z][a-z0-9]+[A-Z][A-Za-z0-9]*)\b|"
                    r"\b([A-Za-z_][\w]*\.[A-Za-z_][\w.]*)\b|(--?[a-z][a-z0-9-]+)|"
                    r"\b([a-z0-9]+_[a-z0-9_]+)\b|((?:/[\w.-]+){2,})")


def is_code_item(item):
    return _ID_RE.search(item) is not None


def specificity(items, findings, threshold=0.67):
    """(code-level items, code-level items matched to a finding by title overlap)."""
    _, m = overlap_score(items, findings, threshold)
    hit = set(m.values())
    code = [j for j, it in enumerate(items) if is_code_item(it)]
    return len(code), sum(1 for j in code if j in hit)


# ---- statistics ----
def mean(x):
    return sum(x) / len(x) if x else float("nan")


def gap(t, f, b2):
    return mean(t) - max(mean(f), mean(b2))


def perm_test_greater(a, b, n=10000, seed=0):
    """One-sided permutation test that mean(a) > mean(b), shuffling condition labels over runs."""
    rng = random.Random(seed)
    obs = mean(a) - mean(b)
    pool = list(a) + list(b)
    k = len(a)
    hits = 0
    for _ in range(n):
        rng.shuffle(pool)
        if mean(pool[:k]) - mean(pool[k:]) >= obs - 1e-12:
            hits += 1
    return (hits + 1) / (n + 1)


def primary_test(t, f, b2, n=10000, seed=0):
    """Intersection-union test: positive only if T > F and T > B2 both reject. Returns the larger p."""
    p_f = perm_test_greater(t, f, n, seed)
    p_b = perm_test_greater(t, b2, n, seed + 1)
    return max(p_f, p_b), p_f, p_b


def bootstrap_gap(t, f, b2, n=10000, seed=0, alpha=0.05):
    """Resample runs with replacement within each condition separately, recompute the whole statistic."""
    rng = random.Random(seed)
    vals = sorted(gap([rng.choice(t) for _ in t], [rng.choice(f) for _ in f], [rng.choice(b2) for _ in b2])
                  for _ in range(n))
    return vals[int(n * alpha / 2)], vals[int(n * (1 - alpha / 2)) - 1]


def bootstrap_diff(a, b, n=10000, seed=0, alpha=0.05):
    rng = random.Random(seed)
    vals = sorted(mean([rng.choice(a) for _ in a]) - mean([rng.choice(b) for _ in b]) for _ in range(n))
    return vals[int(n * alpha / 2)], vals[int(n * (1 - alpha / 2)) - 1]


def holm(pvals):
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj, run = [0.0] * len(pvals), 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(pvals) - rank) * pvals[i]))
        adj[i] = run
    return adj


def kappa_pabak(a, b):
    labs = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(l) / n) * (b.count(l) / n) for l in labs)
    k = (po - pe) / (1 - pe) if pe < 1 else 1.0
    return k, 2 * po - 1


# ---- fake audit (F) ----
AUDITOR_POOL = ["7ASecurity", "Ada Logics", "Cure53", "Include Security", "NCC Group", "Quarkslab", "Trail of Bits", "X41 D-Sec"]


def fake_audit(work_year, report_year, real_auditors, real_years, start=0):
    """Auditor: first firm in AUDITOR_POOL from `start` (wrapping) that never audited the project.
    Years: keep T's pattern. gap = report_year - work_year. Fake work year y is the nearest to the real work year
    (y-1, y+1, y-2, ...) such that neither y nor y+gap is a year with audit work or a report of the project,
    and y+gap <= 2026. Returns (auditor, fake_work_year, fake_report_year)."""
    used = [a.lower() for a in real_auditors]
    n = len(AUDITOR_POOL)
    aud = next(AUDITOR_POOL[(start + i) % n] for i in range(n)
               if not any(AUDITOR_POOL[(start + i) % n].lower() in u or u in AUDITOR_POOL[(start + i) % n].lower() for u in used))
    p, g = int(work_year), int(report_year) - int(work_year)
    for k in range(1, 30):
        for y in (p - k, p + k):
            if y + g <= 2026 and y not in real_years and y + g not in real_years:
                return aud, y, y + g
    raise ValueError("no free year")
