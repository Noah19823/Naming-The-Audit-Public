1. **hostPath PersistentVolumes bypass PodSecurityPolicy**: kubelet / PodSecurityPolicy admission
2. **No client certificate revocation (no CRL/OCSP)**: kube-apiserver authentication / PKI
3. **Bearer tokens and credentials leaked in logs**: kubelet, kube-apiserver logging (klog)
4. **Seccomp disabled by default for workloads**: kubelet / container runtime integration
5. **World-readable/writable file and directory permissions**: kubelet, kubeadm, volume plugins
6. **Secrets exposed through environment variables**: Pod spec / kubelet
7. **SSH tunnels skip host key verification (InsecureIgnoreHostKey)**: kube-apiserver SSH tunneler
8. **TLS verification disabled (InsecureSkipVerify) on internal connections**: kube-apiserver to kubelet, client-go
9. **TOCTOU race in subPath/hostPath mounting enables host file access**: kubelet volume manager / mount utilities
10. **Integer overflow from strconv.Atoi and unchecked downcasting**: Go packages across kubelet, kubectl, apiserver
11. **Non-constant-time comparison of passwords/tokens**: kube-apiserver basic/static token authentication
12. **Weak encryption-at-rest options (unauthenticated AES-CBC, keys in local config files)**: kube-apiserver EncryptionConfiguration
13. **Secrets stored unencrypted in etcd by default**: etcd / kube-apiserver storage layer
14. **Path traversal via symlinks in `kubectl cp`**: kubectl
15. **Directory traversal or host log exposure via the `/logs` endpoint**: kube-apiserver / kubelet log handlers
16. **Unauthenticated kubelet read-only port and anonymous auth enabled**: kubelet (port 10255, `--anonymous-auth`)
17. **Resource exhaustion from YAML/JSON parsing ("billion laughs")**: kube-apiserver request decoding
18. **Incorrect kernel PID check / cgroup race affecting privileged processes**: kubelet container manager
19. **Overly permissive defaults (auto-mounted service account tokens, no default NetworkPolicy, audit logging off)**: ServiceAccount admission, networking, apiserver auditing