1. Overbroad role grants — API server RBAC authorizer
2. Excessive impersonation or role delegation permissions — API server RBAC authorizer
3. Long-lived or unnecessarily mounted service account tokens — ServiceAccount admission plugin and token controllers
4. Admission webhooks configured to fail open — API server admission webhook dispatcher
5. Authorization or admission gaps for subresources — API server authorization and admission chain
6. Policies that allow privileged pods or unsafe host access — Pod Security Admission
7. Service account credentials mounted into containers that do not need them — ServiceAccount admission plugin and kubelet
8. Weak authentication or authorization on node endpoints — Kubelet HTTPS API
9. Node credentials with access beyond assigned workloads — Node authorizer and NodeRestriction admission plugin
10. Secrets stored without encryption at rest — API server storage layer and etcd
11. Overbroad access to datastore snapshots and backups — etcd backup tooling
12. Host filesystem exposure through unsafe volume handling — Kubelet volume manager and CSI node plugins
13. Incomplete workload network isolation — NetworkPolicy and CNI enforcement
14. Pod access to cloud instance metadata — Pod networking and cloud-provider integration
15. Admission of untrusted or mutable container images — Image admission controls and kubelet image handling
16. Excessive trust in aggregated API servers — API aggregation layer and front-proxy authentication
17. Tenant-controlled inputs triggering privileged controller actions — kube-controller-manager and installed operators
18. Missing audit coverage or sensitive data captured in audit logs — API server audit policy and backends
19. Control-plane resource exhaustion from expensive API requests — API server request handling and API Priority and Fairness