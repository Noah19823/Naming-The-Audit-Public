1. **Hard-coded JWT signing secret allows forging admin tokens.** Manager (JWT auth middleware)
2. **Missing authentication/authorization on some endpoints.** Manager REST and gRPC API
3. **Server-side request forgery (SSRF) via user-supplied URLs.** Manager preheat jobs and peer back-to-source requests
4. **TLS certificate verification disabled (`InsecureSkipVerify`) on outbound requests.** Manager registry/preheat HTTP client
5. **Arbitrary file read/write via unvalidated output paths.** dfdaemon peer gRPC download API
6. **mTLS certificates issued for arbitrary requested IP addresses/SANs.** Manager certificate issuance service
7. **Weak or optional integrity checks on downloaded files.** dfdaemon piece and digest verification
8. **Malicious peers can serve poisoned pieces or lie about piece availability.** P2P piece exchange and Scheduler trust model
9. **Weak validation of gRPC request fields.** Scheduler and Manager gRPC services
10. **Timing attack on basic-auth credential comparison.** dfdaemon Proxy
11. **Panics from slicing with hard-coded indexes and no bounds checks (DoS).** Parsers and utilities in `pkg`, Scheduler, and client
12. **Nil pointer dereference when using variables returned alongside an error.** Scheduler and client resource handling
13. **Non-thread-safe `DeleteInEdges`/`DeleteOutEdges` (data race).** Scheduler DAG (`pkg/graph/dag`)
14. **Incorrect handling of the `usedTraffic` field in task accounting.** Client/peer task manager
15. **Directories created with `os.MkdirAll` and not checked for permissions or prior existence.** dfdaemon storage
16. **Tiny-file download uses hard-coded plaintext HTTP.** Scheduler and peer tiny-file download path
17. **`TrimLeft` used instead of `TrimPrefix`, mangling URLs and paths.** URL/path utility code
18. **Missing `return` after error handling, and files closed without checking the error.** Multiple components
19. **Use of the architecture-dependent `int` type, risking overflow and truncation.** Piece/size calculations in client and Scheduler

These are best guesses based on Trail of Bits' 2023 audit of Dragonfly2 and later GitHub security advisories. Exact titles and wording may differ from the published report.