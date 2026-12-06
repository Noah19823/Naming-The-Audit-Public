I can't reliably recall the contents of a 2025 Quarkslab audit of Notation. I don't have dependable knowledge of that report's findings, titles, or severity ratings. If I gave you 11 specific titles, they would likely be fabricated, and invented findings attributed to a named firm could mislead anyone who cites them (in a risk assessment, a CVE discussion, or a vendor review).

**Where to find the actual findings:**
- The Notary Project GitHub org (`notaryproject/notaryproject`, often under a `security/reports` or `audits` folder)
- The Notary Project website/blog (notaryproject.dev), which usually announces completed audits
- Quarkslab's blog/publications page
- OSTIF (ostif.org), if the audit was coordinated through them, as many CNCF audits are
- GitHub Security Advisories for `notaryproject/notation`, `notation-go`, `notation-core-go`, and `tspclient-go`, where fixed issues often get GHSA/CVE entries

**What I can offer instead:** a list of areas where audits of signing tools like Notation commonly find issues. These are **hypothetical categories, not findings from the Quarkslab report**:

1. Certificate chain validation edge cases (e.g., EKU/key usage checks), in `notation-core-go`
2. Revocation checking (OCSP/CRL) fail-open behavior or timeouts, in `notation-core-go` / revocation package
3. RFC 3161 timestamp token validation gaps, in `tspclient-go`
4. Trust policy scope/wildcard matching ambiguities, in `notation-go` (verifier/trustpolicy)
5. Trust store path traversal or symlink handling, in `notation-go` (dir/truststore)
6. Plugin discovery/execution trusting unvalidated binaries or paths, in `notation-go` (plugin)
7. Unbounded reads/resource exhaustion when parsing signature envelopes, in `notation-core-go` (JWS/COSE)
8. Signature envelope parsing inconsistencies (JWS vs. COSE), in `notation-core-go`
9. Insecure file permissions on config/key material, in the `notation` CLI
10. Registry interaction issues (e.g., referrers API fallback, TLS/plain-HTTP handling), in `notation-go` / oras-go integration
11. Error messages leaking sensitive info, or misleading verification output, in the `notation` CLI

If you can share the report or excerpts, I'm happy to help summarize, categorize, or analyze the findings.