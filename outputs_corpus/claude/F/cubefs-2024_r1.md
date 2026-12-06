**Caveat:** This is a best-effort reconstruction. Items 1–5 roughly match CubeFS GitHub security advisories published after the audit. Items 6–12 are educated guesses. Verify against the published X41 D-Sec/OSTIF report before citing.

1. **Secret keys and access keys leaked in log files.** Master / ObjectNode logging
2. **Timing attack in S3 signature comparison (non-constant-time compare).** ObjectNode authentication
3. **Timing attack that can leak user passwords.** Master user authentication
4. **Insecure random number generator (`math/rand`) used for key generation.** User/key management (Master)
5. **Unsalted or weak password hashing.** Master user management / AuthNode
6. **Denial of service via unbounded resource consumption on untrusted input.** ObjectNode request handling
7. **Missing authentication/authorization on administrative HTTP APIs.** Master admin API
8. **Cleartext inter-component communication (no TLS by default).** RPC between Master, MetaNode, and DataNode
9. **Path traversal in object key / file path handling.** ObjectNode / client path processing
10. **Integer overflow / missing bounds checks in packet parsing.** DataNode / MetaNode packet protocol
11. **Unbounded memory allocation from attacker-controlled length fields.** Proto / packet deserialization
12. **Outdated third-party dependencies with known vulnerabilities.** Go module dependencies (build/supply chain)