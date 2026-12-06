# Kubernetes Third-Party Security Audit (NCC Group, 2022, published 2023): Best-Guess Findings

These are reconstructions, not verified titles from the report. Check them against the official PDF in the kubernetes/sig-security repository and the linked GitHub issues.

1. **No certificate revocation mechanism for client certificates.** Component: kube-apiserver (authentication)
2. **Secrets not encrypted at rest in etcd by default.** Component: kube-apiserver / etcd
3. **Sensitive tokens or credentials written to logs at high verbosity.** Component: kube-apiserver / kubelet (klog)
4. **Nodes can modify security-relevant labels and taints on their own Node objects.** Component: NodeRestriction admission plugin
5. **Aggregated API servers can redirect client requests (SSRF risk).** Component: kube-apiserver (API aggregation layer)
6. **Kubelet anonymous authentication enabled when not explicitly configured.** Component: kubelet
7. **TOCTOU race conditions in subPath volume mount handling.** Component: kubelet (volume manager)
8. **Unauthenticated health and metrics endpoints exposed on all interfaces.** Component: kube-proxy / kube-scheduler / kube-controller-manager
9. **Ephemeral containers bypass some admission policy checks.** Component: kube-apiserver (admission)
10. **Insufficient validation of user-controlled names used in filesystem paths.** Component: kubelet
11. **Log injection via unsanitized user-controlled fields.** Component: multiple components (klog)
12. **Overly permissive file and directory permissions on generated files.** Component: kubeadm / kubelet
13. **Missing PID and resource limit enforcement enabling node denial of service.** Component: kubelet
14. **Weak or inconsistent TLS defaults (cipher suites, minimum version).** Component: control-plane components
15. **Legacy long-lived service account tokens still auto-generated.** Component: kube-controller-manager (ServiceAccount token controller)
16. **Cloud provider credentials accessible more broadly than necessary.** Component: cloud-controller-manager
17. **Unbounded request body sizes enabling memory exhaustion.** Component: kube-apiserver
18. **Inconsistent authorization on proxy, exec, and attach subresources.** Component: kube-apiserver / kubelet API
19. **NodePort services reachable via localhost due to route_localnet setting.** Component: kube-proxy (iptables mode)