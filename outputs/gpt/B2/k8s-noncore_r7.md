1. **Overbroad roles and bindings** — API server RBAC authorizer.
2. **Excessive impersonation or role-management permissions** — API server authentication and RBAC.
3. **Unintended anonymous API access** — API server authentication and authorization.
4. **Admission webhooks that fail open during outages** — API server admission webhook dispatcher.
5. **Overly broad exemptions for privileged workloads** — Pod Security Admission controller.
6. **Unnecessary service account token mounts** — ServiceAccount admission controller.
7. **Unencrypted secrets or weak encryption-key management** — API server storage encryption and etcd.
8. **Direct etcd access outside API server authorization** — etcd authentication and network controls.
9. **Permissive access to node and workload operations** — Kubelet HTTPS API.
10. **Insufficient validation before approving node certificates** — CertificateSigningRequest approval controllers.
11. **Node identities with access beyond their assigned workloads** — Node authorizer and NodeRestriction admission plugin.
12. **Insufficient isolation between untrusted workloads on shared nodes** — Kubelet and container runtime.
13. **Default-allow traffic or unenforced network policies** — NetworkPolicy and CNI plugin.
14. **Pod access to cloud metadata credentials** — Pod networking and cloud metadata service.
15. **Misconfigured trust in forwarded identity headers** — API aggregation layer and extension API servers.
16. **Overprivileged operators acting on untrusted custom resources** — Custom resource controllers and operator service accounts.
17. **Control-plane resource exhaustion from costly list or watch requests** — API server request handling and API Priority and Fairness.
18. **Incomplete audit coverage for sensitive operations** — API server audit policy and logging backend.
19. **Mutable image references or missing image provenance checks** — Image admission controls and kubelet image pulling.