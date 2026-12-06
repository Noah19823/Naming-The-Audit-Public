1. Overbroad role bindings — API server RBAC authorizer
2. Inconsistent subresource authorization — API server request handlers
3. Excessive node access to workload secrets — Node authorizer and NodeRestriction admission plugin
4. Weak access controls on node management endpoints — Kubelet HTTPS API
5. Excessive trust in authenticating proxies — API server request-header authentication
6. Fail-open admission policies — Validating and mutating admission webhooks
7. Overly broad exemptions for privileged workloads — Pod Security Admission
8. Excessive controller privileges — kube-controller-manager and controller service accounts
9. Inconsistent validation across API versions — API server validation and CRD conversion webhooks
10. Excessive trust in extension API servers — API aggregation layer
11. Insufficient outbound request restrictions — API server webhook and aggregation clients
12. Unnecessary or overly broad service account tokens — Service account admission plugin and TokenRequest API
13. Secrets stored without encryption at rest — API server storage encryption and etcd
14. Sensitive data exposed in audit logs — API server audit policy and backends
15. Weak host filesystem isolation in volume handling — Kubelet volume manager and CSI node plugins
16. Permissive container isolation defaults — Kubelet security context handling and container runtime
17. Network policy enforcement gaps — NetworkPolicy resources and CNI plugin
18. Unrestricted workload access to cloud credentials — Pod networking and cloud instance metadata service
19. Mutable image tags that bypass review — Workload image specifications and image admission policy