These are my best recollection. Items 1–5 correspond to later CubeFS advisories; items 6–12 are educated guesses. Please verify against the published X41/OSTIF report.

1. **Secret keys of users leaked in logs** (Master / user management)
2. **Sensitive credentials written to log files** (AuthNode / Master)
3. **Non-constant-time comparison of secrets enabling timing attacks** (AuthNode / signature verification)
4. **Insecure random number generator used for key generation** (AuthNode)
5. **Remote denial of service via unchecked request input** (DataNode / MetaNode packet handling)
6. **Missing authentication on administrative HTTP API** (Master)
7. **Unencrypted communication between cluster components** (inter-node RPC)
8. **Weak cryptographic primitives in ticket-based authentication** (AuthNode)
9. **Insufficient input validation causing panics/crashes** (MetaNode / DataNode)
10. **Path traversal weakness in object key handling** (ObjectNode / S3 gateway)
11. **Weaknesses in S3 signature verification** (ObjectNode)
12. **Outdated third-party dependencies with known vulnerabilities** (build / dependency management)