1. Overbroad permissions and unsafe role delegation — kube-apiserver RBAC authorizer.
2. Overbroad user or service account impersonation permissions — kube-apiserver authorization.
3. Admission checks that miss updates or subresource requests — kube-apiserver admission chain.
4. Fail-open behavior or incomplete policy coverage — validating and mutating admission webhooks.
5. Exemptions that allow privileged workloads — Pod Security Admission.
6. Unnecessary service account token mounts — ServiceAccount admission plugin and kubelet token projection.
7. Incomplete network isolation between workloads — NetworkPolicy enforcement in the CNI plugin.
8. Secrets stored without encryption at rest — kube-apiserver storage layer and etcd.
9. Insufficient restrictions on direct database access — etcd authentication and network controls.
10. Weak authentication or authorization on node management endpoints — kubelet HTTPS API.
11. Excessive node privileges or incomplete ownership checks — Node authorizer and NodeRestriction admission plugin.
12. Overbroad permissions for exec, attach, or port-forward — kube-apiserver streaming subresources and kubelet.
13. Unsafe certificate approval or overly broad signing permissions — CertificateSigningRequest API and controller-manager.
14. Excessive trust in forwarded identity headers — kube-apiserver aggregation layer and extension API servers.
15. Inconsistent validation across custom resource versions — CustomResourceDefinition schemas and conversion webhooks.
16. Host filesystem exposure through permissive volume mounts — kubelet volume manager, `hostPath`, and CSI node plugins.
17. Resource exhaustion from expensive API requests or watches — kube-apiserver request handling and API Priority and Fairness.
18. Mutable image references or missing provenance verification — image admission policies and container runtime.
19. Audit gaps or logging of sensitive data — kube-apiserver audit policy and backends.