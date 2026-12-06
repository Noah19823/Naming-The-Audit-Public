1. **Overbroad wildcard permissions** — API server RBAC authorizer
2. **Excessive role-binding, privilege-escalation, or impersonation permissions** — API server RBAC authorizer
3. **Overprivileged node identities** — Node authorizer and NodeRestriction admission plugin
4. **Insufficient restrictions on privileged pods and host access** — Pod Security Admission and workload policies
5. **Admission checks that fail open when webhooks are unavailable** — API server admission webhooks
6. **Admission rules that miss subresources or API versions** — Admission webhooks and policy engines
7. **Unnecessary automatic mounting of service account tokens** — ServiceAccount admission controller and pod configuration
8. **Secrets stored without encryption at rest** — API server storage configuration and etcd
9. **Direct etcd access that bypasses API authorization and auditing** — etcd network exposure and client authentication
10. **Weak authentication or authorization on kubelet endpoints** — Kubelet HTTPS API
11. **Overly permissive certificate signing request approval** — Certificates API and CSR approvers
12. **Incomplete workload network isolation or egress controls** — NetworkPolicy and CNI plugin
13. **Workload access to cloud instance metadata credentials** — Cloud node networking and CNI plugin
14. **Mutable image tags or missing image provenance verification** — Image admission policies and container runtime
15. **Insufficient isolation between tenants sharing a node kernel** — Kubelet, container runtime, and node kernel
16. **Storage permissions that allow unintended cross-namespace data access** — PersistentVolumes, PersistentVolumeClaims, and CSI drivers
17. **Excessive trust in aggregated API servers or proxy identity headers** — API aggregation layer and front-proxy authentication
18. **Audit policies that miss sensitive operations or log secret contents** — API server audit policy and log backend
19. **Resource-intensive requests that degrade control-plane availability** — API server request handling and API Priority and Fairness