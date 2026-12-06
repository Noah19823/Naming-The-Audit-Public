These are best guesses. Items 1–6 roughly match CubeFS's public advisories from around the audit's release. Items 7–12 are lower confidence. Check them against the Ada Logics report and the CubeFS GitHub security advisories.

1. **Secret/access keys leaked in logs.** Component: Master (user management).
2. **Sensitive credentials logged by clients.** Component: Client / CLI (`cfs-client`, `cfs-cli`).
3. **Insecure randomness (`math/rand`) used for key generation.** Component: Master / util.
4. **Timing attack via non-constant-time signature comparison.** Component: ObjectNode (S3 authentication).
5. **Denial of service via unbounded HTTP request body reads.** Component: Master / AuthNode HTTP handlers.
6. **Secret key exposed in logs at service startup.** Component: Blobstore (Access module).
7. **Excessive memory allocation from untrusted length fields in packet decoding.** Component: Proto / network packet handling.
8. **Nil-pointer dereference panic on malformed input (found by fuzzing).** Component: MetaNode.
9. **Index-out-of-range panic in binary unmarshal routines.** Component: Util / Proto.
10. **Path traversal / insufficient path or object-key validation.** Component: ObjectNode.
11. **Missing or weak authentication/TLS on internal communication.** Component: Cluster-internal RPC (Master ↔ nodes).
12. **Integer overflow in size/offset calculations.** Component: DataNode (extent handling).