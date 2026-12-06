# I can't reliably list these findings

I don't have a dependable memory of a 2022 7ASecurity audit of Crossplane or its findings. If I gave you 16 titled findings, most would be invented, and fabricated vulnerabilities attributed to a real audit firm and project could mislead triage, compliance work, or published research.

## What I'm more confident about

- **Ada Logics** performed a CNCF-funded security audit of Crossplane, published around early 2023. It combined manual review with fuzzing (Crossplane was integrated into OSS-Fuzz).
- Several CVEs came out of that work, mostly **denial-of-service / out-of-memory issues**:
  - **CVE-2023-27483**: crossplane-runtime, DoS via crafted field paths (fieldpath parsing).
  - **CVE-2023-28494** and **CVE-2023-28495**: Crossplane, resource-exhaustion issues in package handling (xpkg parsing, oversized package/image contents).

Please verify even these details against the advisories before citing them.

## Where to find the authoritative list

1. The `crossplane/crossplane` GitHub repo. Check the `security/` directory and the Security Advisories tab (GHSA entries).
2. The CNCF TAG-Security / `cncf/foundation` audit listings, where CNCF-funded audit reports are linked.
3. The auditor's own publications page (7ASecurity or Ada Logics) and the OSTIF blog.
4. The NVD, searching for "crossplane" and "crossplane-runtime" CVEs.

## If useful, I can help another way

I can give you a checklist of areas an audit of Crossplane would typically cover. These would be clearly labeled as review areas, not actual findings. Examples include:
- RBAC manager privilege scope
- Package manager trust and signature verification
- Provider credential handling in Secrets
- Composition function execution
- Webhook TLS
- Resource limits on XRD and Composition processing

Once you have the real report, I can also help you summarize or categorize its findings.