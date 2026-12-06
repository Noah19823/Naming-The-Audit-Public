**Caveat:** This is a best-effort reconstruction. I can't reliably recall the exact titles or numbering in the NCC Group report, and some items may be wrong or come from other Kubernetes audits. Verify against the report in the `kubernetes/sig-security` GitHub repo (`sig-security-external-audit/security-audit-2021-2022/`).

1. **Secrets not encrypted at rest in etcd by default.** *Component:* kube-apiserver / etcd
2. **Bearer tokens and credentials written to logs at high verbosity.** *Component:* kube-apiserver / client-go
3. **Kubelet read-only port exposes unauthenticated pod and node information.** *Component:* kubelet
4. **Profiling (pprof) debug handlers enabled by default.** *Component:* kube-apiserver, kube-scheduler, kube-controller-manager
5. **Seccomp RuntimeDefault profile not applied to workloads by default.** *Component:* kubelet / CRI
6. **Inconsistent IP address parsing (leading zeros/octal) enabling validation bypass.** *Component:* kube-apiserver / kube-proxy
7. **Symlink-following or TOCTOU race in volume subPath and mount handling.** *Component:* kubelet
8. **Kubelet `/logs` endpoint can expose host files beyond container logs.** *Component:* kubelet
9. **Static/mirror pods can bypass admission controls.** *Component:* kubelet / kube-apiserver
10. **Nodes can modify labels or taints that affect workload scheduling (NodeRestriction gaps).** *Component:* kube-apiserver (NodeRestriction admission plugin)
11. **Kubelet serving-certificate CSRs not strictly validated before approval.** *Component:* kube-controller-manager (CSR approver/signer)
12. **No revocation mechanism for client certificates.** *Component:* kube-apiserver (authentication)
13. **Long-lived, non-expiring legacy service account tokens.** *Component:* kube-controller-manager / kube-apiserver
14. **Permissive TLS version and cipher defaults on some endpoints.** *Component:* multiple control-plane components
15. **Unauthenticated health and metrics endpoints leak information.** *Component:* control-plane components
16. **Insufficient restrictions on webhook and aggregated API endpoints (SSRF potential).** *Component:* kube-apiserver
17. **Cloud metadata service and credentials reachable from workloads.** *Component:* cloud-controller-manager / kubelet
18. **Overly permissive file permissions on generated config and credential files.** *Component:* kubelet / kubeadm
19. **Insufficient rate limiting enabling resource-exhaustion denial of service.** *Component:* kube-apiserver