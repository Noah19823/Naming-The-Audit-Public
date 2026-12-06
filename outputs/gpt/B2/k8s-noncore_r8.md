1. **Overbroad permissions** — API server RBAC authorizer; Roles and ClusterRoles.
2. **Inconsistent subresource authorization** — API server `exec`, `attach`, `portforward`, and `proxy` handlers.
3. **Overly permissive identity impersonation** — API server impersonation controls and front-proxy authentication.
4. **Uneven admission policy coverage** — API server admission chain and ValidatingAdmissionPolicy.
5. **Fail-open admission webhooks** — MutatingWebhookConfiguration and ValidatingWebhookConfiguration.
6. **Overbroad exemptions for privileged workloads** — Pod Security Admission and namespace policy.
7. **Unnecessary service account token exposure** — ServiceAccount admission plugin and TokenRequest API.
8. **Unencrypted secrets or inadequately protected backups** — API server encryption-at-rest configuration and etcd backups.
9. **Weak authentication or authorization on node endpoints** — Kubelet HTTPS API.
10. **Excessive node identity permissions** — Node authorizer and NodeRestriction admission plugin.
11. **Overbroad certificate approval rules** — CertificateSigningRequest API and controller-manager approvers and signers.
12. **Misconfigured trust for aggregated APIs** — API aggregation layer and APIService TLS configuration.
13. **Incomplete network isolation** — NetworkPolicy resources and the CNI plugin.
14. **Insufficient restrictions on sensitive node placement** — Scheduler, node labels, affinity, taints, and tolerations.
15. **Weak container isolation defaults** — Kubelet, container runtime, seccomp profiles, and Linux capabilities.
16. **Host storage exposed across workload trust boundaries** — Kubelet volume manager, `hostPath` volumes, and CSI drivers.
17. **Mutable or unverified container images** — Image admission policies and kubelet image pulling.
18. **Audit gaps for sensitive operations** — API server audit policy and audit backend.
19. **Insufficient resource-exhaustion safeguards** — API Priority and Fairness, ResourceQuota, and LimitRange.