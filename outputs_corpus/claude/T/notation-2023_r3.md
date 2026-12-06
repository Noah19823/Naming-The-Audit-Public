These are best guesses. Items 1–3 roughly match published Notation advisories from 2023, and items 4–7 are reconstructions that may not match the actual report. Check the Ada Logics report before citing any of these.

1. **Unbounded memory allocation when fetching signature blobs from a malicious registry (DoS)**: notation-go, registry/verifier (likely related to CVE-2023-25656)
2. **Verification of the wrong artifact due to a digest/reference mismatch**: notation-go verify flow / notation CLI (likely related to CVE-2023-33959)
3. **DoS via an excessive number of signatures/referrers attached to an artifact**: notation-go registry referrers handling / notation CLI `verify` and `list`
4. **Missing size limits when reading local config, trust policy, and trust store files**: notation-go `dir`/config/trustpolicy packages
5. **Insufficient validation of plugin names/paths, enabling possible path traversal**: notation-go plugin manager
6. **Panic on malformed signature envelopes found via fuzzing**: notation-core-go JWS/COSE envelope parsing
7. **X.509 certificate validation edge cases (key usage, chain checks, symlinked trust store certs)**: notation-core-go x509 / trust store handling