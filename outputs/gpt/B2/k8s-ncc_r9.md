1. **Overbroad permissions and wildcard grants** — API server RBAC and role bindings.
2. **Node identities with access beyond their assigned workloads** — Node authorizer and `NodeRestriction` admission plugin.
3. **Admission rules that miss resource types, subresources, or operations** — API server admission chain and webhook rules.
4. **Admission webhooks that fail open** — Mutating and validating webhook configurations.
5. **Forwarded user identities trusted without verifying the proxy** — API aggregation layer and extension API servers.
6. **Service account tokens mounted into workloads that do not need them** — Service accounts and Pod specifications.
7. **Weak authentication or authorization on node management endpoints** — Kubelet HTTPS API.
8. **Overly permissive node certificate approval** — CertificateSigningRequest API and controller-manager approvers.
9. **Secrets stored without encryption at rest** — API server encryption configuration and etcd.
10. **Weak client authentication or network isolation for etcd** — etcd client and peer interfaces.
11. **Privileged Pods admitted without adequate restrictions** — Pod Security Admission and namespace policy.
12. **Host access through permissive workload settings** — Pod `securityContext`, kubelet, and container runtime.
13. **Missing or unenforced network isolation between tenants** — NetworkPolicy resources and CNI plugin.
14. **Container images admitted without provenance checks** — Image admission policies and registry integration.
15. **Custom-resource controllers with excessive privileges** — Operators and controller service accounts.
16. **Insufficient validation of workload inputs used in host-side storage operations** — Kubelet volume handling and CSI node plugins.
17. **Costly API requests that can exhaust control-plane capacity** — API server and API Priority and Fairness.
18. **Sensitive data recorded in logs or audit events** — API server audit policy, kubelet logging, and log collectors.
19. **Workload placement controls mistaken for tenant isolation** — Scheduler, node labels, taints, and tolerations.