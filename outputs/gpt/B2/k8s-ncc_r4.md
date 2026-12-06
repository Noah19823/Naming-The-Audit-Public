1. Overbroad roles and bindings — API server RBAC authorizer
2. Excessive delegation and impersonation permissions — RBAC `bind`, `escalate`, and `impersonate` controls
3. Fail-open admission checks or incomplete policy coverage — API server admission webhooks
4. Permissive pod security policies or broad exemptions — Pod Security Admission
5. Excessive workload access to host files or namespaces — Kubelet and container runtime
6. Unnecessary service account token mounts — Service account admission controller and projected token volumes
7. Workload access to cloud instance credentials — Pod networking and cloud metadata integration
8. Unrestricted traffic between workloads or tenants — NetworkPolicy and CNI enforcement
9. Weak authentication or authorization on node endpoints — Kubelet HTTPS API
10. Excessive access granted to node identities — Node authorizer and NodeRestriction admission plugin
11. Weak access controls or transport security for cluster state — etcd client and peer interfaces
12. Unencrypted secrets at rest — API server storage encryption and etcd
13. Credentials or sensitive data exposed in logs — API server audit logging and component logs
14. Missing audit coverage for privileged operations — API server audit policy and backend
15. Insufficient validation of certificate identities or approval requests — CertificateSigningRequest API and signer controllers
16. Overly broad trust in proxy-supplied identity headers — API aggregation layer and request-header authentication
17. Unsafe path or symlink handling during volume setup — Kubelet volume manager and storage plugins
18. Excessive control-plane controller privileges — `kube-controller-manager` and controller service accounts
19. Resource exhaustion from expensive requests or excessive object creation — API server flow control, ResourceQuota, and etcd