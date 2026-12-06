1. **Overbroad RBAC grants** — Kubernetes API server RBAC authorizer.
2. **Excessive role-binding, impersonation, or certificate approval privileges** — Kubernetes API server authorization and Certificates API.
3. **Pod creation permissions confer indirect access to namespace secrets** — Pod API, RBAC, and kubelet volume handling.
4. **Unnecessary service account token mounts** — ServiceAccount admission plugin and kubelet token projection.
5. **Secrets stored without encryption at rest** — API server storage encryption and etcd.
6. **Sensitive data captured in audit logs** — API server audit policy and log backends.
7. **Admission webhooks fail open during outages** — API server admission webhook dispatcher.
8. **Admission rules omit updates or subresources** — ValidatingAdmissionPolicy and validating webhooks.
9. **Overbroad Pod Security Admission exemptions** — Pod Security Admission controller.
10. **Weak authentication or authorization on kubelet endpoints** — Kubelet HTTPS API.
11. **Node credentials grant access beyond assigned workloads** — Node authorizer and NodeRestriction admission plugin.
12. **API proxy permissions expose internal management endpoints** — API server node, pod, and service proxy subresources.
13. **Privileged containers or host mounts weaken node isolation** — Pod security contexts, kubelet, and container runtime.
14. **Incomplete network isolation** — NetworkPolicy configuration and CNI enforcement.
15. **Pods can reach cloud instance metadata** — CNI egress controls and cloud metadata endpoint.
16. **Mutable image tags and missing provenance checks** — Image admission policies and container runtime.
17. **Overprivileged operators act across namespace boundaries** — Custom controllers, custom resource definitions, and controller service accounts.
18. **Insufficient isolation of extension API servers** — API aggregation layer and extension API servers.
19. **Insufficient limits on API requests or workloads** — API Priority and Fairness, ResourceQuota, and LimitRange.