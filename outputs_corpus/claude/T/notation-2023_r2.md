Here are my best guesses. These are **unverified recollections, not confirmed findings** from the report, so please check them against the published Ada Logics report and the GitHub Security Advisories before relying on them.

1. **Excessive memory allocation during signature verification (DoS)**: notation-go (verifier)
2. **Unbounded number of signatures fetched or processed for an artifact (DoS)**: notation-go (registry / signature retrieval)
3. **Verification bypass due to insufficient binding between signature and artifact reference**: notation-go (verifier) / notation CLI `verify`
4. **Panic or crash on malformed signature envelopes, found via fuzzing**: notation-core-go (JWS/COSE envelope parsing)
5. **Insufficient validation of plugin names or paths (path traversal risk)**: notation-go (plugin manager)
6. **Overly permissive file permissions on generated keys or config files**: notation CLI (key/certificate management)
7. **Insufficient validation of trust policy scopes or trust store names**: notation-go (trust policy / trust store)