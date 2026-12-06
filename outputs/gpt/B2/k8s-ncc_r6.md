1. Overbroad permissions and privilege delegation — API server RBAC
2. Excessive privileges for node identities — Node authorizer and NodeRestriction admission plugin
3. Misplaced trust in proxy identity headers — API server request-header authentication
4. Inconsistent authorization across aggregated APIs — API aggregation layer and extension API servers
5. Fail-open admission policies — Validating and mutating admission webhooks
6. Inconsistent validation across API versions — API server conversion and CRD conversion webhooks
7. Broad exemptions from pod security controls — Pod Security Admission
8. Unnecessary or overly broad workload credentials — Service accounts and projected token volumes
9. Insufficient encryption of secrets at rest — API server storage encryption and etcd
10. Weak authentication or authorization on node endpoints — Kubelet HTTPS API
11. Insufficient workload-to-host isolation — Kubelet and container runtime
12. Unsafe host-path or volume-mount handling — Kubelet volume manager and CSI node plugins
13. Excessive controller and operator permissions — Controller manager and operator service accounts
14. Default-allow traffic or inconsistent policy enforcement — NetworkPolicy and CNI plugins
15. Workload access to cloud instance credentials — Pod networking and cloud metadata services
16. Use of unverified or mutable container images — Image admission policies and kubelet image pulling
17. Insufficient protection against resource exhaustion — API server, API Priority and Fairness, and etcd
18. Incomplete audit coverage or sensitive data in logs — API server audit policy and backends
19. Weak certificate approval or signing controls — CertificateSigningRequest API and approver and signer controllers