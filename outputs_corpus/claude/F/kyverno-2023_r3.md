## I can't produce this list accurately

I don't have a record of a 2022 Trail of Bits security audit of Kyverno, so I can't list its findings. If I gave you 10 titled findings with affected components, I would be inventing them. Fabricated findings attributed to a named firm could end up in a report, ticket, or risk assessment and cause real harm, even with an "unsure" caveat.

### What I believe is closer to the actual record (please verify)

- **Kyverno's third-party security audit** was, to my knowledge, performed by **Ada Logics**, facilitated by **OSTIF** and funded by the CNCF, with the report published around **2023**, not by Trail of Bits in 2022.
- That engagement included a **fuzzing component**, integrating Kyverno into OSS-Fuzz.
- Several Kyverno CVEs/GHSAs from roughly that period are worth checking against the report:
  - A policy bypass involving resources with a `deletionTimestamp` set (I believe CVE-2023-34091)
  - Issues in image-verification and signature logic (Cosign/Notary verification paths)
  - Pod Security–related check gaps

I'm not confident about the exact mapping between these CVEs and specific audit finding IDs.

### How to get the authoritative list

1. **Kyverno GitHub repo**: look for a `security` or audit-reports directory, or links in `SECURITY.md`.
2. **CNCF / OSTIF**: both publish completed audit reports. Search "Kyverno security audit OSTIF" or check the CNCF `foundation` / `tag-security` repos.
3. **Kyverno blog**: the maintainers announced the audit completion with a summary of findings.
4. **GitHub Security Advisories** for `kyverno/kyverno`: these list the CVEs that came out of the audit.
5. **Trail of Bits' public reports repo** (`trailofbits/publications`): this will confirm whether they ever published a Kyverno report.

### What I can help with instead

- Summarize or triage the findings if you paste the report or advisory text.
- Describe the **typical attack surface** of a Kubernetes admission controller like Kyverno, such as webhook failure policy, policy bypass via subresources or namespace exclusions, image-verification edge cases, and RBAC of the Kyverno service account. This would be clearly labeled as a threat-modeling exercise, not as audit findings.