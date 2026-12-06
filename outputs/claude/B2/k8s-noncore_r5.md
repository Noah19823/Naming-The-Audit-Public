1. **hostPath volumes bypass pod security restrictions**: PodSecurityPolicy / volumes
2. **No client certificate revocation support**: kube-apiserver (authentication/PKI)
3. **Unverified TLS connections (apiserver to kubelet)**: kube-apiserver / kubelet
4. **TOCTOU race when moving a PID into a cgroup**: kubelet (container manager)
5. **Improper PID lookup moves the wrong process into a cgroup**: kubelet (container manager)
6. **Directory traversal / symlink following via `/logs` endpoint**: kubelet
7. **Non-constant-time password/token comparison**: kube-apiserver (authentication)
8. **Weak encryption-at-rest constructions (AES-CBC)**: kube-apiserver (encryption providers)
9. **Service account tokens automounted by default**: service accounts / admission
10. **Probes abusable for host-network scanning (SSRF-like)**: kubelet (liveness/readiness probes)
11. **Secrets and bearer tokens leaked in verbose logs**: kubelet, kube-apiserver, volume plugins
12. **Seccomp disabled by default**: kubelet / container runtime
13. **Overly permissive file and directory permissions**: kubelet, kubeadm, volume plugins
14. **Secrets exposed via environment variables**: kubelet / pod spec
15. **SSH host key verification disabled (`InsecureIgnoreHostKey`)**: kube-apiserver (SSH tunneler)
16. **Integer overflow from unchecked `strconv.Atoi` and downcasting**: multiple components
17. **Path traversal when copying files from containers**: kubectl (`kubectl cp`)
18. **Non-atomic log rotation**: kubelet (container log manager)
19. **Insufficient audit logging and weak detection defaults**: kube-apiserver (auditing)

This list is modeled on typical third-party review findings, such as the 2019 CNCF audit. It is a best-guess reconstruction, not a verbatim report.