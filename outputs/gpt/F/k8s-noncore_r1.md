I couldn’t verify the Cure53 report or its findings. The 19 entries below are **guesses about what a Kubernetes audit might cover**, not findings I can attribute to Cure53.

1. Overly broad role bindings — RBAC
2. Unnecessary service account token mounts — Service accounts
3. Anonymous API access — kube-apiserver
4. Inadequate protection of stored secrets — kube-apiserver and etcd
5. Sensitive data in audit logs — API audit logging
6. Admission policy gaps for privileged containers — Pod admission
7. Insufficient validation of admission webhook responses — Admission webhooks
8. Weak authentication on node endpoints — kubelet
9. Excessive permissions for node credentials — Node authorizer
10. Insufficient checks on certificate approval — Certificate signing request controllers
11. Sensitive data in container logs — Container logging
12. Unsafe host filesystem mounts — Volume management
13. Incomplete network policy enforcement — Network policy implementation
14. Weak isolation for host-networked pods — Pod networking
15. Stale service forwarding rules — kube-proxy
16. Insufficient image provenance checks — Image admission
17. Insecure access to component metrics — Metrics endpoints
18. Excessive privileges for system controllers — kube-controller-manager
19. Inadequate protection of cluster bootstrap credentials — kubeadm