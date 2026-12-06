I couldn’t verify the Cure53 report or its findings. The 19 entries below are **plausible Kubernetes audit topics, not findings I can attribute to Cure53**.

1. Authorization bypass — API server
2. Privilege escalation through role bindings — RBAC
3. Overprivileged default service accounts — Service account controller
4. Reuse of service account tokens — API server authentication
5. Admission policy bypass — Admission controller
6. Admission webhook failure permits unvalidated requests — Admission webhooks
7. Server-side request forgery through proxy requests — API server proxy
8. Unauthorized access to node management endpoints — Kubelet API
9. Cross-workload access to mounted credentials — Kubelet volume manager
10. Node disk exhaustion through container logs — Kubelet log manager
11. Unrestricted host filesystem mounts — Pod security controls
12. Insufficient isolation for privileged containers — Container runtime
13. Network policy enforcement gaps — CNI plugin
14. Traffic interception through service configuration — Service API and kube-proxy
15. Unauthorized access to cluster state — etcd
16. Sensitive data exposed in audit logs — API server audit backend
17. Insufficient validation of certificate requests — Certificate signing controller
18. Resource exhaustion through API requests — API server request handling
19. Secrets exposed through diagnostic endpoints — Control-plane diagnostics