1. Overbroad permissions and privilege-escalation grants — RBAC authorizer, Roles, and ClusterRoles
2. Inconsistent authorization across API subresources — `kube-apiserver` handlers for `exec`, `attach`, `portforward`, and `proxy`
3. Excessive trust in front-proxy identity headers — `kube-apiserver` request-header authentication
4. Admission checks that fail open or miss resources — Admission webhooks and ValidatingAdmissionPolicy
5. Weak TLS verification for extension APIs — API aggregation layer and extension API servers
6. Insufficient validation of objects during API version conversion — CustomResourceDefinition conversion webhooks
7. Resource exhaustion from expensive API requests — `kube-apiserver` decoding, validation, and list/watch handlers
8. Sensitive request data captured in audit logs — `kube-apiserver` audit policies and backends
9. Inadequate encryption of stored secrets and backups — `kube-apiserver` encryption configuration and etcd
10. Unnecessary service-account token exposure — ServiceAccount admission and projected token volumes
11. Weak authentication or authorization on node endpoints — Kubelet HTTPS API
12. Node credentials with permissions beyond node-local needs — Node authorizer and NodeRestriction admission plugin
13. Privileged workloads and unsafe host access — Pod Security Admission, security contexts, and host volume settings
14. Unsafe path and symlink handling during volume mounts — Kubelet volume manager and `subPath` mounts
15. Residual data exposure when persistent volumes are reused — PersistentVolume lifecycle and CSI drivers
16. Network isolation gaps for host or node traffic — NetworkPolicy enforcement and CNI plugins
17. Workload access to cloud instance credentials — Pod networking and cloud instance metadata services
18. Controllers exercising authority beyond the requester’s permissions — `kube-controller-manager` and custom operators
19. Admission of unverified or mutable container images — Image admission controls and kubelet image-pull configuration