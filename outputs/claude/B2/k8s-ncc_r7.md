1. **Integer overflow from parsing with `strconv.Atoi` and downcasting to smaller types.** Affected: kubelet, kubectl, kube-apiserver
2. **Pervasive world-accessible file and directory permissions.** Affected: kubelet, kube-proxy, volume plugins
3. **Sensitive data (credentials, tokens) exposed via environment variables.** Affected: cloud provider integrations, pod configuration
4. **Use of `InsecureSkipVerify` and unauthenticated HTTPS connections.** Affected: kube-apiserver ↔ kubelet, aggregated APIs
5. **Bearer tokens revealed in logs at higher verbosity levels.** Affected: kube-apiserver, client-go, kubectl
6. **Non-atomic log rotation, which can lose logs or cause races.** Affected: kubelet container log manager
7. **Directory traversal and arbitrary file reads through host log endpoints.** Affected: kubelet `/logs` handler
8. **Unsafe JSON construction via string concatenation.** Affected: kubelet, CNI/plugin glue code
9. **Out-of-memory denial of service from parsing malicious manifests or pod specs.** Affected: kubelet, kubectl
10. **Improper PID fetching and TOCTOU races when moving processes into cgroups.** Affected: kubelet container manager
11. **Non-constant-time comparison of passwords and tokens.** Affected: kube-apiserver basic/static token authentication
12. **Encryption-at-rest recommendations not aligned with best practice (e.g., AES-CBC).** Affected: kube-apiserver encryption providers
13. **Service account credentials auto-mounted into containers by default.** Affected: ServiceAccount admission controller
14. **Liveness/readiness probes usable to scan or reach host and internal networks.** Affected: kubelet probe mechanism
15. **iSCSI CHAP secrets logged in cleartext.** Affected: iSCSI volume plugin
16. **Hardcoded credential and certificate paths.** Affected: kubelet, kubeadm, cloud providers
17. **SSH tunnels using `InsecureIgnoreHostKey`, which allows MITM.** Affected: kube-apiserver SSH tunneler
18. **Hardcoded use of insecure (plaintext) gRPC transport.** Affected: CRI, device plugin, and CSI gRPC clients
19. **Path traversal or symlink abuse when copying files from containers.** Affected: `kubectl cp`

These are best-guess representative findings, modeled on the 2019 CNCF-commissioned Kubernetes assessment by Trail of Bits and Atredis Partners.