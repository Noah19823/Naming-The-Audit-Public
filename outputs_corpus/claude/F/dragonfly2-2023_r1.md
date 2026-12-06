**Note:** As far as I know, there was no 2022 Cure53 audit of Dragonfly2. The closest match is the **Trail of Bits audit (2023, via CNCF/OSTIF)**, which reported 19 findings. The list below is my best-guess reconstruction of that report. Titles and some items are approximate, so verify them against the published report.

1. **Hard-coded default JWT secret allows token forgery**: Manager (auth middleware)
2. **Manager issues TLS certificates for arbitrary IPs/identities**: Manager (certificate service)
3. **Server-side request forgery via preheat/download URLs**: Manager preheat jobs / dfdaemon
4. **Path traversal enabling arbitrary file read/write via output paths**: dfget / dfdaemon
5. **TLS certificate verification disabled (InsecureSkipVerify)**: dfdaemon proxy / source clients
6. **Weak or optional integrity checks on downloaded pieces (MD5)**: dfdaemon piece manager
7. **Timing-unsafe comparison of proxy credentials**: dfdaemon proxy
8. **Peers can impersonate other peers/hosts**: Scheduler (peer registration)
9. **Insufficient authorization on REST API endpoints**: Manager API
10. **Predictable peer/task ID generation**: pkg/idgen
11. **Use of math/rand instead of crypto/rand**: Scheduler / pkg utilities
12. **Integer overflow in range/piece handling**: dfdaemon (range parsing)
13. **Nil-pointer dereference when values are used despite errors**: Scheduler / dfdaemon
14. **Slicing with unchecked hard-coded indexes causing panics**: pkg parsing code
15. **Insufficient validation of gRPC request fields**: Scheduler / dfdaemon gRPC services
16. **Overly permissive file and directory permissions**: dfdaemon storage / pkg/os
17. **Ignored error return values (Close/Write)**: Multiple components
18. **Lack of rate limiting/resource bounds enabling DoS**: Scheduler / Manager / upload server
19. **Unauthenticated debug/metrics endpoints (pprof)**: Manager / Scheduler / dfdaemon