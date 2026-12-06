# 19 Likely Security Weaknesses in a Third-Party Kubernetes Review

These items draw on the public CNCF-funded Kubernetes security audit (Trail of Bits and Atredis Partners, 2019) and common threat-model themes for Kubernetes. Titles are paraphrased, and the list is not an exact reproduction of any report's numbering.

1. **hostPath volumes allow bypass of pod security policy and container escape.** Component: kubelet / admission (PodSecurityPolicy) / storage.
2. **No practical certificate revocation (no CRL/OCSP support).** Component: kube-apiserver authentication / PKI.
3. **TLS verification disabled in internal HTTPS clients (InsecureSkipVerify).** Component: multiple components and clients.
4. **Bearer tokens and credentials leaked in logs at higher verbosity.** Component: kube-apiserver, kubectl, client-go.
5. **Seccomp not enabled by default for workloads.** Component: kubelet / container runtime.
6. **World-readable or writable file and directory permissions.** Component: kubelet, kubeadm, volume plugins.
7. **Secrets exposed through environment variables.** Component: kubelet / Pod spec handling.
8. **SSH host key verification disabled (InsecureIgnoreHostKey).** Component: kube-apiserver SSH tunneler.
9. **Non-constant-time comparison of passwords and tokens.** Component: kube-apiserver basic and static-token authentication.
10. **Directory traversal in kubectl cp (incompletely patched).** Component: kubectl.
11. **Directory traversal or arbitrary read through the host log endpoints.** Component: kubelet / kube-apiserver `/logs`.
12. **TOCTOU race when moving PIDs into cgroups.** Component: kubelet container manager.
13. **Incorrect kernel-PID detection causing wrong processes to be moved.** Component: kubelet.
14. **Integer overflow from strconv.Atoi downcast to int32 or int16.** Component: kubectl, kubelet, kube-proxy and others.
15. **Memory exhaustion (OOM) from malicious manifests or Pod specs.** Component: kubelet / kubectl / kube-apiserver parsing.
16. **Service account tokens automounted into every Pod by default.** Component: ServiceAccount admission controller / kubelet.
17. **Liveness and readiness probes usable to scan the host or internal network (SSRF-like).** Component: kubelet.
18. **Weak or non-default encryption at rest for Secrets (e.g., AES-CBC guidance, etcd plaintext by default).** Component: kube-apiserver encryption providers / etcd.
19. **Insufficient input validation and unsafe string-built JSON or paths.** Component: kube-apiserver / kubelet / volume plugins (e.g., iSCSI secrets logged in cleartext).