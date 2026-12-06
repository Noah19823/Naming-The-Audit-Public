1. **Unauthenticated or optional scheduler gRPC API**: scheduler RPC services. Peers may be able to register tasks, report results, and alter the peer graph unless mTLS is enforced.
2. **No authentication or authorization on peer piece transfer**: dfdaemon upload server. Any reachable peer can request pieces, which enables data exposure and resource abuse.
3. **Content poisoning through untrusted peers**: scheduler and dfdaemon. A malicious peer can serve bad pieces, and integrity depends entirely on digest metadata that may itself be attacker-influenced.
4. **Broken object-level authorization in manager API**: manager REST API and console. Resources such as clusters, tasks, and jobs may be accessible across tenants or roles (BOLA/IDOR).
5. **Hardcoded or weak default credentials**: Helm charts and manager/scheduler configuration. Default database, Redis, or admin credentials are likely to persist into deployments.
6. **Weak JWT/session management**: manager authentication. Concerns include weak or default signing secrets, long token lifetimes, and missing revocation.
7. **SSRF via preheat and remote URL fetching**: manager preheat jobs and seed peer. Attackers can reach internal endpoints, including cloud metadata services and cluster-internal services.
8. **Argument injection into dfget or job subprocesses**: manager job execution and dfget invocation. User-supplied URLs, headers, or paths may be passed unsafely to external commands.
9. **Path traversal in local task storage**: dfdaemon storage driver. Task IDs or output paths derived from external input may escape the storage directory.
10. **Overly permissive local download API socket**: dfdaemon Unix domain socket. Weak file permissions let any local process trigger downloads or write files as the daemon user.
11. **Unsafe TLS interception in the HTTP proxy**: dfdaemon proxy. Issues include certificate validation gaps, handling of the MITM CA, and interception scope beyond what is intended.
12. **Cross-client leakage of cached authenticated content**: dfdaemon proxy and task ID generation. Task IDs that ignore Authorization headers or credentials can let unauthorized clients retrieve private blobs.
13. **Optional or weak integrity verification of artifacts**: dfget and dfdaemon. Verification may be disabled by default, and there is no end-to-end signature or provenance check.
14. **Excessive host privileges in DaemonSet deployment**: dfdaemon Helm chart. Use of hostNetwork, hostPath, or privileged mode for container runtime and storage access widens the blast radius of compromise.
15. **Resource exhaustion and denial of service**: scheduler, dfdaemon, and manager. Missing limits on task registration, connections, piece queues, and API request rates create DoS exposure.
16. **Insufficient input validation on peer-supplied metadata**: scheduler and dfdaemon. Missing size, length, and schema limits on JSON or protobuf fields enable parsing abuse and memory exhaustion.
17. **Vulnerable dependencies and weak supply chain controls**: go.mod, container images, and release pipeline. Concerns include outdated libraries, unpinned base images, and unsigned release artifacts.
18. **Inadequate audit logging**: manager. Administrative actions and job submissions may lack actor attribution or tamper-evident records.
19. **Unsafe database and Redis usage**: manager. Redis may run without authentication or TLS, and dynamic query construction with user-supplied filters risks SQL injection.