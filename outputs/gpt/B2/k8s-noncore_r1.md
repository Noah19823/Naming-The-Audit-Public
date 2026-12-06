1. Overbroad roles and bindings — API server RBAC authorizer
2. Excessive node identity permissions — Node authorizer and NodeRestriction admission plugin
3. Unnecessary service account token exposure — Service accounts and kubelet token projection
4. Overbroad certificate approval or signing permissions — CertificateSigningRequest API and controller manager
5. Overbroad identity impersonation permissions — API server authorization
6. Admission webhooks that fail open — API server admission webhooks
7. Inconsistent policy enforcement across API versions or subresources — API server admission chain and CRD conversion
8. Excessive trust in extension API servers — API aggregation layer
9. Weak access controls on node management endpoints — Kubelet HTTPS API
10. Unrestricted privileged workloads or host access — Pod Security Admission and kubelet
11. Unsafe path handling during volume mounts — Kubelet volume manager and CSI node plugins
12. Insufficient isolation between workloads sharing a node — Container runtime and Linux security profiles
13. Inadequate encryption of secrets at rest — API server encryption configuration and etcd
14. Overbroad access to control-plane data or backups — etcd client access and snapshot storage
15. Incomplete network isolation — NetworkPolicy and CNI plugin
16. Unnecessary exposure of node or workload services — Kubernetes Services, kube-proxy, and cloud load balancers
17. Unverified images or mutable image tags — Image admission controls and container runtime
18. Resource exhaustion from costly requests or watches — API server request handling and API Priority and Fairness
19. Missing audit coverage or sensitive data in audit logs — API server audit policy and logging backend