# Likely Security Weaknesses in a Third-Party Review of Dragonfly2

This is my best estimate, based on Dragonfly2's architecture and publicly disclosed advisories. It is not a verbatim copy of any audit report.

1. **Hard-coded JWT signing key allows token forgery** (Manager)
2. **Server-side request forgery via attacker-controlled download URLs** (dfdaemon / seed peer back-to-source)
3. **Arbitrary file read/write on peer machines via unvalidated paths** (dfdaemon / dfget)
4. **Weak integrity checks on downloaded files, enabling data poisoning by malicious peers** (dfdaemon piece manager)
5. **Manager issues mTLS certificates for arbitrary IP addresses/hosts** (Manager certificate service)
6. **Timing attack on the proxy's basic authentication** (dfdaemon proxy)
7. **TLS certificate verification disabled (`InsecureSkipVerify`)** (dfdaemon, source clients)
8. **mTLS optional or off by default for gRPC traffic** (Scheduler, Manager, peers)
9. **Insufficient authorization (RBAC gaps) on Manager API endpoints** (Manager API)
10. **Incorrect handling of task IDs enabling task collisions or hijacking** (Scheduler / pkg/idgen)
11. **Peers can forge registration or piece information to manipulate scheduling** (Scheduler)
12. **Denial of service through unbounded resource consumption** (Scheduler, dfdaemon)
13. **Unhandled panics (nil dereference, index out of range) on malformed input** (Scheduler, dfdaemon gRPC handlers)
14. **Incorrect HTTP `Range` header parsing and integer overflows** (dfdaemon upload server / proxy)
15. **Tiny-file download uses hard-coded plaintext HTTP** (Scheduler / dfdaemon)
16. **Use of insecure, non-cryptographic random number generation** (Manager, pkg utilities)
17. **TOCTOU race conditions in storage file operations** (dfdaemon storage manager)
18. **Overly permissive file, directory and Unix socket permissions** (dfdaemon storage, dfget/dfdaemon socket)
19. **Sensitive data (tokens, credentials, auth headers) written to logs** (Manager, dfdaemon, proxy)