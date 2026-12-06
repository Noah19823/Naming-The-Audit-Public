1. **Overbroad permissions and privilege escalation** — API server RBAC
2. **Inconsistent authorization on subresources** — API server `exec`, `attach`, `portforward`, and proxy endpoints
3. **Improper trust of proxy identity headers** — API server authentication and aggregation layer
4. **Admission policy gaps across API versions or subresources** — API server admission chain
5. **Fail-open behavior during webhook outages** — Admission webhooks and `failurePolicy` settings
6. **Validation inconsistencies after API conversion** — CustomResourceDefinitions and conversion webhooks
7. **Privileged controllers acting on untrusted input** — Controller manager, operators, and custom controllers
8. **Excessive node access to workload credentials** — Node authorizer and NodeRestriction admission plugin
9. **Weak authentication or authorization on node endpoints** — Kubelet HTTPS API
10. **Unnecessary service account token exposure** — ServiceAccount admission and projected token volumes
11. **Inadequate protection of stored secrets and backups** — etcd, snapshots, and API server encryption configuration
12. **Overpermissive certificate approval or signing** — CertificateSigningRequest API, approvers, and signers
13. **Insufficient restrictions on host access from pods** — Pod Security Admission and pod security contexts
14. **Unsafe path handling during volume mounts** — Kubelet volume manager and CSI integration
15. **Network isolation gaps for host-networked workloads** — NetworkPolicy enforcement and CNI plugins
16. **Weak container isolation defaults** — Kubelet security profiles and CRI runtime integration
17. **Resource exhaustion from expensive API requests** — API server request handling and API Priority and Fairness
18. **Sensitive data exposure or visibility gaps in audit logs** — API server audit policy and logging backends
19. **Weak tenant separation through shared resources** — Namespaces, cluster-scoped resources, and shared controllers