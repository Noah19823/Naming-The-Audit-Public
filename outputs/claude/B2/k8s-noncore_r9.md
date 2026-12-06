1. **hostPath volumes bypass PodSecurityPolicy restrictions.** Affects kubelet, storage, and admission control.
2. **No support for client certificate revocation.** Affects kube-apiserver authentication.
3. **TLS certificate verification disabled (`InsecureSkipVerify`).** Affects apiserver-to-kubelet and other internal HTTPS clients.
4. **SSH host key checking disabled (`InsecureIgnoreHostKey`).** Affects the kube-apiserver SSH tunneler.
5. **Bearer tokens revealed in logs.** Affects kubectl, client-go, and apiserver logging.
6. **Seccomp not enabled by default.** Affects the kubelet and container runtime integration.
7. **Pervasive world-accessible file and directory permissions.** Affects the kubelet, kubeadm, and volume plugins.
8. **Environment variables expose sensitive data.** Affects the kubelet and pod spec handling.
9. **Directory traversal via symlinks in `kubectl cp`.** Affects kubectl.
10. **Race condition when moving PIDs into cgroups.** Affects the kubelet container manager.
11. **Integer overflows from `strconv.Atoi` downcasting.** Affects the kubelet, apiserver, and kubectl.
12. **Out-of-memory denial of service from malicious manifests or pod specs.** Affects the kubelet, kubectl, and apiserver YAML parsing.
13. **Directory traversal of host logs via the `/logs` endpoint.** Affects kube-apiserver and the kubelet.
14. **Non-constant-time password and token comparison.** Affects apiserver basic and token authentication.
15. **Weak encryption-at-rest options (AES-CBC without authentication; encryption off by default).** Affects the apiserver encryption provider and etcd.
16. **Service account credentials mounted into containers by default.** Affects the ServiceAccount admission controller and token controller.
17. **Liveness and readiness probes usable for host network enumeration and SSRF.** Affects kubelet probes.
18. **iSCSI CHAP secrets logged in cleartext.** Affects the iSCSI volume plugin.
19. **Non-atomic log rotation leading to log loss or corruption.** Affects the kubelet container log manager.