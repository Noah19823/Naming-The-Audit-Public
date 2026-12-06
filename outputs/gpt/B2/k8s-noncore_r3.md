1. Overbroad permissions from wildcard or aggregated roles — API server RBAC.
2. Excessive delegation of impersonation or role-binding privileges — API server authorization and RBAC.
3. Inconsistent authorization between resources and subresources — API server request routing and authorization.
4. Improper trust of forwarded identity headers — API server aggregation layer and front proxy.
5. Admission policy gaps for updates, subresources, or exempt namespaces — Admission controllers and Pod Security Admission.
6. Fail-open behavior when admission webhooks time out or fail — API server admission webhooks.
7. Unnecessary token mounts or overly broad token audiences — ServiceAccount admission controller and TokenRequest API.
8. Secrets stored without encryption at rest — API server storage layer and etcd.
9. Overly permissive access to the backing data store — etcd client authentication and network controls.
10. Weak authentication or overly broad authorization on node endpoints — Kubelet HTTPS API.
11. Node credentials with access beyond node-scoped resources — Node authorizer and NodeRestriction admission plugin.
12. Unnecessary workload access to host filesystems or namespaces — Pod Security Admission and kubelet.
13. Insufficient isolation between workloads sharing a node — Container runtime and node kernel.
14. Network isolation gaps for traffic outside policy coverage — NetworkPolicy and CNI plugin.
15. Admission of unsigned images or images referenced by mutable tags — Image admission controls and container runtime.
16. Sensitive data exposure in audit or diagnostic logs — API server audit logging and control-plane logging.
17. Resource exhaustion from expensive requests or long-lived watches — API server and API Priority and Fairness.
18. Missing tenant ownership checks in extensions — Custom controllers, operators, and aggregated API servers.
19. Inconsistent validation across custom-resource versions — CRD schema validation and conversion webhooks.