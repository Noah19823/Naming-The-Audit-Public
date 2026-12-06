1. **Overbroad roles and privilege-escalation permissions** — API server RBAC and role bindings.
2. **Excessive trust in proxy-supplied identities or impersonation** — API server authentication and impersonation handling.
3. **Admission policies that fail open when webhooks are unavailable** — API server admission webhooks.
4. **Inconsistent admission enforcement across API versions or subresources** — API server admission and API conversion.
5. **Resource-exhaustion gaps in request handling** — API server request decoding, list/watch handlers, and API Priority and Fairness.
6. **Overbroad trust in extension API servers** — API aggregation layer.
7. **Unnecessary mounting of service account tokens** — ServiceAccount admission controller and pod specifications.
8. **Overprivileged controllers with cluster-wide access** — Kubernetes controller manager and custom controllers.
9. **Unrestricted privileged pods, host namespaces, or host mounts** — Pod Security Admission and workload policies.
10. **Weak authentication or authorization on node management endpoints** — Kubelet HTTPS API.
11. **Excessive access to cluster resources from compromised nodes** — Node authorizer and NodeRestriction admission plugin.
12. **Lax approval of node certificates** — CertificateSigningRequest approval and signing controllers.
13. **Weak isolation between workloads on the same node** — Container runtime and RuntimeClass configuration.
14. **Incomplete network segmentation or unenforced policies** — NetworkPolicy resources and CNI plugin.
15. **Workload access to cloud instance metadata** — Node networking and cloud metadata controls.
16. **Unencrypted Secret data in storage or backups** — API server encryption-at-rest configuration and etcd backups.
17. **Overbroad direct access to the cluster datastore** — etcd client authentication and network access controls.
18. **Deployment of unverified or mutable container images** — Image admission policies, registries, and kubelet image pulls.
19. **Missing audit coverage for sensitive control-plane operations** — API server audit policy and log backend.