# 19 Likely Security Weaknesses in a Third-Party Kubernetes Review

This list is based on the 2019 CNCF-sponsored audit by Trail of Bits and Atredis Partners. Compared with my previous answer, I replaced two general hardening items (default allow-all networking and audit logging) with findings that a code-level review is more likely to report. Titles are approximate.

1. **hostPath volumes allow bypass of pod security restrictions (container escape to the node filesystem)**: kubelet / PodSecurityPolicy
2. **No certificate revocation support (no CRL/OCSP)**: kube-apiserver / PKI
3. **TLS verification disabled or missing (InsecureSkipVerify) in internal connections**: kube-apiserver→kubelet, client-go
4. **Bearer tokens and credentials revealed in logs at high verbosity**: kube-apiserver, kubectl, client-go
5. **Seccomp disabled by default for workloads**: kubelet / container runtime
6. **World-readable or writable permissions on sensitive files and directories**: kubelet, kubeadm, multiple components
7. **Secrets exposed through environment variables**: Pod spec / kubelet
8. **Symlink or directory traversal in file copying**: `kubectl cp`
9. **TOCTOU race when moving processes into cgroups**: kubelet container manager
10. **SSH host key checking disabled (InsecureIgnoreHostKey)**: kube-apiserver SSH tunnels
11. **Non-constant-time comparison of passwords and tokens**: kube-apiserver basic/token authentication
12. **Integer overflow or truncation from `strconv.Atoi` casts**: kubelet, kube-proxy, resource parsing
13. **Unbounded reads leading to memory-exhaustion denial of service**: kube-apiserver, kubelet HTTP handlers
14. **Anonymous auth and unauthenticated read-only port (10255)**: kubelet
15. **Secrets stored unencrypted at rest (base64 only) by default**: etcd / kube-apiserver encryption config
16. **Service account tokens automounted into all pods by default**: ServiceAccount admission controller / kubelet
17. **RBAC privilege-escalation paths (escalate, bind, impersonate, pod create, node self-modification)**: RBAC authorizer / NodeRestriction admission
18. **Directory traversal in host log access endpoints**: kube-apiserver / kubelet `/logs`
19. **Liveness and readiness probes usable to probe or enumerate the host network (SSRF-like)**: kubelet probes