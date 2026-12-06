1. **Overbroad permissions and unintended privilege delegation** — API server RBAC authorizer.
2. **Inconsistent authorization on sensitive subresources** — API server handlers for `exec`, `attach`, `portforward`, and `proxy`.
3. **Excessive node access to other nodes’ workload data** — Node authorizer and NodeRestriction admission plugin.
4. **Incomplete validation of security-sensitive fields** — API server validation and version conversion.
5. **Admission policy coverage gaps** — Pod Security Admission and validating admission webhooks.
6. **Fail-open admission when webhooks are unavailable** — API server admission webhook dispatcher.
7. **Overbroad trust in proxy identities** — API aggregation layer and request-header authentication.
8. **Insufficient certificate request validation or approval** — CertificateSigningRequest API and controller-manager approvers.
9. **Unnecessary service account token exposure** — ServiceAccount admission plugin and kubelet token projection.
10. **Insufficient encryption of secrets at rest** — API server storage encryption and etcd.
11. **Weak access controls on node management endpoints** — Kubelet HTTPS API.
12. **Unsafe path or symlink handling during volume setup** — Kubelet volume manager and CSI integration.
13. **Excessive workload access to the host** — Pod security contexts, host namespaces, and `hostPath` volumes.
14. **Unverified image provenance and mutable image references** — Image admission policy and kubelet image pulling.
15. **Gaps in workload network isolation** — CNI plugins and NetworkPolicy enforcement.
16. **Resource exhaustion from costly requests or object growth** — API server, API Priority and Fairness, and etcd.
17. **Sensitive data exposure in logs or diagnostics** — Control-plane and kubelet logging, auditing, and debugging interfaces.
18. **Weak tenant isolation on shared nodes** — Scheduler, kubelet, and container runtime.
19. **Overprivileged cluster extensions** — Operators, custom controllers, and extension service accounts.