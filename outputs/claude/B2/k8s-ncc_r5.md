Here are the 19 items as a numbered list. They are informed by public audits (the 2019 Trail of Bits/Atredis review and the 2022–2023 audit) and common Kubernetes threat models, but they are a best-guess list, not a reproduction of any single report.

1. **hostPath volumes enable host filesystem access and container escape.** Affects kubelet, volume plugins, and Pod Security admission.
2. **No support for X.509 client certificate revocation.** Affects kube-apiserver authentication and cluster PKI.
3. **Bearer tokens and credentials leaked into logs at high verbosity.** Affects kube-apiserver, kubelet, and client-go.
4. **Seccomp not enforced by default (Unconfined).** Affects kubelet and container runtime integration.
5. **Service account tokens auto-mounted into every pod.** Affects ServiceAccount admission and kubelet.
6. **Weak encryption-at-rest options and keys stored in plaintext config.** Affects kube-apiserver EncryptionConfiguration and etcd.
7. **TLS verification bypasses (`InsecureSkipVerify`) in internal connections.** Affects client-go, kubelet, and component clients.
8. **SSH tunneler ignores host keys, enabling MITM.** Affects the legacy kube-apiserver SSH tunneler.
9. **Path traversal via the `/logs` endpoint exposing host files.** Affects kube-apiserver and kubelet log handlers.
10. **Overly permissive file permissions on configs, keys and logs.** Affects kubeadm, kubelet, and other binaries.
11. **Secrets exposed through environment variables and command-line arguments.** Affects pod spec handling and control-plane component flags.
12. **Integer overflow from unchecked `strconv.Atoi` and type downcasting.** Affects multiple Go packages, including kubelet and apimachinery.
13. **Memory-exhaustion DoS from malicious manifests, archives or large API requests.** Affects kubelet, kubectl cp, and kube-apiserver.
14. **Symlink and TOCTOU races during file copy and volume mounting.** Affects kubectl cp and kubelet subPath handling.
15. **SSRF via probes, webhooks and aggregated API endpoints.** Affects kubelet probes, admission webhooks, and the API aggregation layer.
16. **Non-constant-time credential comparison (timing side channel).** Affects kube-apiserver static token and basic auth.
17. **RBAC privilege escalation paths (`escalate`, `bind`, `impersonate`, pod-create to node access).** Affects the RBAC authorizer and NodeRestriction.
18. **No default network isolation and cross-namespace discovery via DNS.** Affects the NetworkPolicy defaults and CoreDNS.
19. **Unsafe bootstrap and reset operations (long-lived bootstrap tokens, `kubeadm reset` deleting unintended paths).** Affects kubeadm.