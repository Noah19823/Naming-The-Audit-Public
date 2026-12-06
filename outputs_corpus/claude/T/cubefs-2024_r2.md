Here are 12 items, numbered. Items 1–5 are my most confident recollections. Items 6–12 are best guesses and may not match the actual report, so please check them against the published Ada Logics report and the CubeFS GitHub Security Advisories.

1. **Non-constant-time secret key comparison (timing attack)**: Object node / S3 auth signature verification
2. **Insecure randomness (`math/rand`) used to generate keys/tokens**: Master / key generation utilities
3. **User secret/access keys leaked in logs**: Master / user management
4. **Secret/magic key leaked in startup logs**: Blobstore (access / blobnode)
5. **Denial of service via unbounded HTTP request body reads**: Master and object node HTTP handlers
6. **Credentials and sensitive config values written to logs**: Common config/logging utilities
7. **Missing or weak authentication on administrative endpoints**: Master admin API
8. **Path traversal via unsanitized file/object names**: Object node / client path handling
9. **Nil-pointer dereference panic on malformed input (found by fuzzing)**: Metanode / proto unmarshalling
10. **Out-of-bounds slice access on crafted packets**: Proto / datanode packet parsing
11. **Unchecked length fields / integer overflow during deserialization**: Blobstore codec / metanode
12. **Overly permissive file and directory permissions**: Datanode / blobnode storage setup