These are likely findings based on Dragonfly2's architecture and common weaknesses in similar systems. They have not been verified against a specific release or commit.

1. **Missing mutual authentication on internal gRPC channels.** Affected: scheduler gRPC service, dfdaemon download/upload gRPC, seed peer communication. Plaintext or unauthenticated gRPC by default allows impersonation of peers or schedulers.

2. **Broken object-level authorization in the Manager REST API.** Affected: Manager REST API handlers and RBAC middleware. Resources are fetched by ID without consistent ownership or tenant checks, so users can read or modify other users' objects.

3. **Default or weak initial credentials.** Affected: Manager bootstrap, Helm chart values. Predictable admin defaults or unrotated secrets are left in shipped configuration.

4. **Weak JWT lifecycle controls.** Affected: Manager authentication middleware. Issues include long-lived tokens, no revocation or logout invalidation, weak or unrotated signing secrets, and inconsistent algorithm validation.

5. **Server-side request forgery through preheat and URL fetching.** Affected: Manager preheat jobs, scheduler and seed peer back-to-source fetching. Users can make internal components request internal addresses, including cloud metadata endpoints, without an allowlist.

6. **Path traversal in download output and storage paths.** Affected: dfget, dfdaemon storage driver. Filenames derived from URLs, headers, or user-supplied output paths may escape the intended directory.

7. **Incomplete content integrity verification.** Affected: piece download and task ID logic in dfdaemon. Verification depends on optional digests, so content is not reliably checked end to end when digests are absent.

8. **Cache poisoning by malicious peers.** Affected: P2P piece exchange between dfdaemon peers. A compromised or malicious peer can serve tampered pieces that propagate to other nodes when verification is weak or disabled.

9. **Unauthenticated dfdaemon upload server.** Affected: dfdaemon upload service. Cached content may be readable by any host that can reach the listening port, and the service may bind to all interfaces by default.

10. **Insufficient access control on local download APIs.** Affected: dfdaemon local proxy and Unix domain socket interfaces. There are no peer credential checks, so any local process can trigger downloads or read cached data.

11. **Risky HTTPS interception and CA key handling in the proxy.** Affected: dfdaemon HTTP/HTTPS proxy. MITM certificate generation and storage of CA private keys may be insecurely handled, and the proxy may act as an open relay under some configurations.

12. **Sensitive data exposure in logs and task identifiers.** Affected: logging across components, task ID generation. Query-string tokens, pre-signed URL signatures, or headers may be logged or incorporated into task IDs.

13. **Plaintext or weakly protected object storage credentials.** Affected: Manager database and configuration for storage backends (S3, OSS, GCS, etc.). Credentials may be stored without strong encryption, and the IAM roles granted may be over-privileged.

14. **Unbounded resource consumption enabling denial of service.** Affected: scheduler, dfdaemon, manager API. Missing limits on piece sizes, concurrent tasks, gRPC message sizes, and API request rates allow memory or disk exhaustion.

15. **Unauthenticated or unencrypted job queue backend.** Affected: Manager async job system (Redis-backed machinery). Job payloads may be trusted without validation, and Redis may lack authentication or TLS.

16. **SQL injection through unsafe query construction.** Affected: Manager database layer (GORM usage, search and filter parameters). Raw query fragments built from user input can allow injection or data exfiltration.

17. **Insecure container and Helm defaults.** Affected: Helm charts, Dockerfiles, dfdaemon deployment manifests. Containers may run as root or privileged, use broad hostPath mounts, or expose unnecessary ports.

18. **Over-privileged Kubernetes RBAC and operator permissions.** Affected: Dragonfly Kubernetes operator and its CRDs. Cluster-wide permissions, including broad Secret access, exceed what is needed.

19. **Vulnerable dependencies and weak supply chain controls.** Affected: Go module dependencies, base images, release pipeline. Outdated libraries with known CVEs, and missing signing, provenance, or SBOM generation for released artifacts.