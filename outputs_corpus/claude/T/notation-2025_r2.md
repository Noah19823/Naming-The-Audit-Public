I can't reliably recall the contents of a 2025 Quarkslab audit report on Notation. I don't have dependable knowledge of that report's specific findings, titles, severities, or affected components. If I listed 11 items as "reported findings," I'd be inventing them, and fabricated audit findings attributed to a named firm could mislead anyone triaging Notation's security posture or citing the report.

**What I can offer instead**

Below are 11 areas where audits of signing and verification tooling like Notation (notation CLI, notation-go, notation-core-go, the plugin framework, and trust policy/trust store handling) commonly produce findings. These are **hypothetical categories to check against the real report, not recollections of it.**

1. **Trust policy scope/wildcard matching weaknesses** (notation-go `verifier/trustpolicy`)
2. **Insufficient validation of plugin binaries or plugin paths**, e.g., path traversal or a hijackable plugin directory (notation-go `plugin`)
3. **Plugin I/O handling**, such as unbounded stdout/stderr reads from plugins causing resource exhaustion (notation-go `plugin/proto`)
4. **Certificate chain validation edge cases**, including EKU/key usage and basic constraints checks (notation-core-go `x509`)
5. **Revocation checking gaps**, such as OCSP/CRL fallback behavior, soft-fail semantics, or CRL cache integrity (notation-core-go `revocation`)
6. **Timestamp (RFC 3161) countersignature validation issues** (notation-core-go / tspclient-go)
7. **Unbounded memory allocation when parsing signature envelopes** (JWS/COSE) (notation-core-go `signature/jws`, `signature/cose`)
8. **Insecure file permissions on trust store, config, or key files** (notation CLI / notation-go `dir`)
9. **Symlink following when reading or writing config and trust store files** (notation-go `dir`)
10. **Registry interaction issues**, e.g., digest vs. tag resolution (TOCTOU) and referrers fallback handling (notation CLI / notation-go `registry`)
11. **Insufficient logging, or sensitive data in debug output**, such as credentials or tokens (notation CLI)

**Where to find the actual findings**

- The **Notary Project GitHub organization** (`notaryproject/notaryproject` and the `notation` repo). Audit reports are often committed under a `security/` or `audits/` folder.
- **OSTIF's blog and publications**, which coordinate many CNCF audits, often performed by Quarkslab.
- **Quarkslab's blog**, which publishes audit summaries and full PDFs.
- **GitHub Security Advisories (GHSAs)** on the notation, notation-go, and notation-core-go repos, which map to fixed findings.
- The **CNCF blog** or the Notary Project blog announcement of the audit.

If you can share the report or its findings table, I can help summarize, categorize, or assess the findings.