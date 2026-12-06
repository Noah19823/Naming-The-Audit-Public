1. Overbroad roles and bindings — API server RBAC authorizer
2. Excessive impersonation or role delegation permissions — API server authorization and RBAC APIs
3. Insufficient restrictions on node identities — Node authorizer and `NodeRestriction` admission plugin
4. Inconsistent authorization across API subresources — API server subresource handlers
5. Incomplete admission policy coverage across API versions or operations — Validating admission webhooks and API conversion
6. Fail-open behavior when policy webhooks are unavailable — API server admission webhook dispatcher
7. Overly broad pod security exemptions — Pod Security Admission
8. Insufficient validation of host filesystem paths — Kubelet volume manager
9. Weak access controls on node management endpoints — Kubelet HTTPS API
10. Overly permissive certificate request approval — Certificate signing request approvers and signing controllers
11. Improper trust of forwarded identity headers — API aggregation layer and extension API servers
12. Unnecessary mounting of service account tokens — ServiceAccount admission plugin and kubelet token projection
13. Secrets stored without encryption at rest — API server storage layer and etcd
14. Sensitive data recorded in audit logs — API server audit policy and logging backends
15. Excessive privileges for controller identities — `kube-controller-manager` and controller RBAC
16. Inconsistent enforcement of network isolation policies — CNI plugin’s NetworkPolicy implementation
17. Insufficient verification of container image provenance — Image admission controls and kubelet image pulling
18. Weak isolation at privileged device or storage plugin boundaries — Kubelet device plugin and CSI interfaces
19. Inadequate limits on resource-intensive API requests — API server request handling and API Priority and Fairness