1. **Hardcoded default JWT signing secret enables token forgery**: Manager (REST API authentication)
2. **Server-side request forgery (SSRF) via user-supplied URLs in preheat/back-to-source**: Manager preheat jobs / dfdaemon
3. **Manager issues mTLS certificates for arbitrary hosts/IPs, enabling peer impersonation**: Manager certificate issuance service
4. **TLS certificate verification disabled (`InsecureSkipVerify`) on outbound connections**: Manager, dfdaemon source clients
5. **Weak or optional content integrity checks (MD5, missing piece digests)**: dfdaemon piece download/verification
6. **Unauthenticated piece metadata allows malicious peers to poison content**: Peer-to-peer piece exchange (dfdaemon)
7. **Peers can manipulate scheduling by reporting false host, load, or ID information**: Scheduler
8. **Insufficient validation of gRPC request fields**: Scheduler / Manager / dfdaemon gRPC services
9. **Unauthenticated or optional-TLS communication between components**: Scheduler ↔ peers ↔ Manager
10. **Non-constant-time comparison of basic-auth credentials (timing attack)**: dfdaemon proxy
11. **Missing rate limiting and resource bounds enable denial of service**: Manager API, Scheduler, dfdaemon upload server
12. **Unchecked task size / content-length values cause excessive allocation or DoS**: dfdaemon / Scheduler task handling
13. **Slicing with hardcoded indexes without length checks causes panics on crafted input**: Parsing utilities (pkg, dfdaemon)
14. **Nil-pointer dereferences from missing returns after errors**: Multiple components (error-handling paths)
15. **Integer overflow in HTTP range and piece-size calculations**: pkg/net/http range parsing, piece math
16. **Files and directories created with overly permissive modes**: dfdaemon storage, dfget output, cache directories
17. **Path traversal in output/cache paths derived from task or URL data**: dfget / dfdaemon storage
18. **Hardcoded plain-HTTP scheme for tiny-file downloads enables MITM**: dfdaemon tiny-file download path
19. **Default credentials and plaintext secrets in configs and logs**: Manager deployment configs (DB/Redis/object storage), logging

Several of these likely overlap with the 2023 Trail of Bits audit findings and related GitHub advisories. Verify against the published report before citing any item.