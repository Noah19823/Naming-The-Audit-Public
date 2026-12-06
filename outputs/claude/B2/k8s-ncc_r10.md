1. **hostPath volumes allow escaping to the node filesystem.** *Component:* Storage / Pod Security admission
2. **No certificate revocation (no CRL/OCSP).** *Component:* PKI / kube-apiserver authentication
3. **API server does not verify kubelet server certificates by default.** *Component:* kube-apiserver → kubelet communication
4. **Widespread `InsecureSkipVerify` and weak TLS options.** *Component:* Multiple components / client-go
5. **Bearer tokens and credentials leaked into logs at high verbosity.** *Component:* kube-apiserver, kubelet, volume and cloud plugins
6. **Secrets unencrypted in etcd by default, and recommended encryption (AES-CBC) is weak.** *Component:* kube-apiserver / etcd
7. **Non-constant-time comparison of tokens and passwords.** *Component:* Authentication (static token / basic auth)
8. **TOCTOU race when moving PIDs into cgroups.** *Component:* kubelet container manager
9. **Directory traversal and symlink following in host log access (`/logs`).** *Component:* kubelet / kube-apiserver
10. **Seccomp not applied by default (Unconfined).** *Component:* kubelet / container runtime integration
11. **Overly permissive file and directory permissions.** *Component:* kubelet, kubeadm, volume plugins
12. **Secrets exposed via environment variables and command-line arguments.** *Component:* Secrets handling / component CLI flags
13. **Integer overflow from unchecked `strconv.Atoi` and type downcasting.** *Component:* Multiple (kubelet, apiserver parsing code)
14. **SSRF via probes and admission webhooks to internal or host networks.** *Component:* kubelet / admission webhooks
15. **Unsafe file deletion and symlink following in `kubeadm reset`.** *Component:* kubeadm
16. **SSH tunneling uses `InsecureIgnoreHostKey`.** *Component:* kube-apiserver SSH tunneler (legacy)
17. **API server DoS via large or deeply nested YAML/JSON and unbounded list/watch.** *Component:* kube-apiserver
18. **Auto-mounted ServiceAccount tokens and overly broad default RBAC.** *Component:* ServiceAccount / RBAC authorization
19. **No default network isolation, and cluster traffic is often unencrypted.** *Component:* Networking / NetworkPolicy / CNI

*This is a best-guess list based on recurring themes in public Kubernetes audits (e.g., Trail of Bits/Atredis 2019, NCC Group 2023), not a verbatim copy of any single report.*