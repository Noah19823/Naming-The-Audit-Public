1. **Overbroad roles and bindings** — API server RBAC authorizer.
2. **Excessive delegation of role binding or impersonation privileges** — API server RBAC authorizer.
3. **Inconsistent authorization for `exec`, `attach`, and `portforward`** — API server pod subresource handlers.
4. **Anonymous access or weak client authentication** — API server authentication.
5. **Overbroad permissions for node identities** — Node authorizer and NodeRestriction admission plugin.
6. **Unnecessary token mounts or overly broad token audiences** — Service account admission plugin and TokenRequest API.
7. **Secrets stored without encryption at rest** — API server storage layer and etcd.
8. **Audit policies that miss sensitive operations or log secret values** — API server audit policy and backends.
9. **Admission webhooks that fail open** — API server admission webhook dispatcher.
10. **Inconsistent validation across API versions or subresources** — API server validation and conversion.
11. **Excessive trust in front-proxy identity headers** — API aggregation layer and request-header authenticator.
12. **Insufficient restrictions on privileged workloads and host access** — Pod Security Admission.
13. **Weak authentication or authorization on node management endpoints** — Kubelet HTTPS API.
14. **Unsafe volume path or symlink handling** — Kubelet volume manager and volume plugins.
15. **Missing or overly permissive workload network isolation** — NetworkPolicy and CNI enforcement.
16. **Unrestricted workload access to cloud instance metadata** — Pod networking and cloud metadata access controls.
17. **Unverified images or mutable image tags** — Image admission policy and kubelet image pulling.
18. **Insufficient limits on expensive API requests and watches** — API server request handling and API Priority and Fairness.
19. **Insufficient scheduling isolation for sensitive nodes** — Scheduler, node labels, taints, and tolerations.