1. Overbroad permissions that allow privilege escalation — RBAC authorizer
2. Inconsistent authorization checks on API subresources — kube-apiserver request handlers
3. Overly permissive user or service account impersonation — kube-apiserver impersonation and RBAC
4. Excessive trust in authenticating proxies or extension API servers — API aggregation layer
5. Admission policy gaps across operations or subresources — kube-apiserver admission chain
6. Security-critical webhooks configured to fail open — Validating and mutating admission webhooks
7. Overly broad exemptions from pod security restrictions — Pod Security Admission
8. Unnecessary mounting of service account tokens — ServiceAccount admission plugin and kubelet
9. Excessive read, list, or watch access to Secrets — kube-apiserver Secrets API and RBAC
10. Incomplete encryption of sensitive data at rest — kube-apiserver storage encryption and etcd
11. Excessive access to node management endpoints — kubelet HTTPS API
12. Node credentials with access beyond assigned workloads — Node authorizer and NodeRestriction admission plugin
13. Insufficient identity verification before node certificate approval — kube-controller-manager CSR approver
14. Node labels used for trusted workload placement insufficiently protected from modification — NodeRestriction admission plugin and kube-scheduler
15. Host filesystem exposure through insufficiently restricted volume mounts — kubelet volume manager and admission policies
16. Network isolation gaps for host-networked workloads or node-local endpoints — NetworkPolicy enforcement and CNI plugin
17. Resource exhaustion from expensive API requests — kube-apiserver request handling and API Priority and Fairness
18. Slow webhook calls tying up API requests — Admission and CRD conversion webhooks
19. Missing audit coverage for sensitive operations such as pod exec or impersonation — kube-apiserver audit policy and backend