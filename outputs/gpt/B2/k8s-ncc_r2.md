1. Overbroad permissions and privilege-escalation grants — API server RBAC authorizer; Roles and ClusterRoles
2. Indirect access to namespace Secrets and service accounts through pod creation — API server authorization and admission
3. Service-account tokens with excessive lifetimes or broad audiences — TokenRequest API; service-account token issuer
4. Excessive access from node identities — Node authorizer; NodeRestriction admission plugin
5. Weak authentication or authorization on workload-management endpoints — Kubelet HTTPS API
6. Fail-open admission webhooks — API server admission webhook dispatcher
7. Policy gaps across subresources or equivalent API versions — Admission webhook rules; API server request matching
8. Overly broad pod security exemptions — Pod Security Admission
9. Node isolation weakened by privileged containers or host mounts — Pod Security Admission; kubelet; container runtime
10. Network policy gaps for host-networked workloads or node traffic — NetworkPolicy enforcement; CNI plugin
11. Unintended workload access to cloud instance metadata — CNI plugin; cloud network configuration
12. Secrets stored without encryption at rest — API server encryption configuration; etcd
13. Direct datastore or backup access outside Kubernetes authorization — etcd; snapshot and backup tooling
14. Permissive approval of client certificates — CertificateSigningRequest API; CSR approvers and signers
15. Excessive trust in front-proxy identity headers — API aggregation layer; extension API servers
16. Expanded trust boundary through CRD conversion webhooks — CustomResourceDefinition conversion; API server webhook client
17. Control-plane resource exhaustion from expensive list and watch requests — API server list/watch handlers; API Priority and Fairness
18. Missing audit coverage or sensitive data in audit logs — API server audit policy; audit backends
19. Privilege amplification through insufficient ownership or reference checks — kube-controller-manager; workload controllers