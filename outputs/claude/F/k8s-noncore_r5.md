# I can't attribute findings to this audit

I can't list findings from a Cure53 Kubernetes audit because, as far as I know, that audit doesn't exist. Any list I gave would be fabricated, not a best guess. It would look authoritative and could end up in reports, threat models, or citations as fact.

# 19 findings from the 2019 Trail of Bits / Atredis audit

This is the real CNCF-commissioned third-party audit of Kubernetes. Titles are paraphrased from memory, so verify them against the published report (kubernetes/sig-security repository).

1. **hostPath PersistentVolumes enable PodSecurityPolicy bypass** (PSP admission / volumes)
2. **No support for certificate revocation** (PKI / apiserver authentication)
3. **Seccomp disabled by default** (kubelet / container runtime)
4. **Integer overflows from downcast `strconv.Atoi` results** (multiple components)
5. **Directory traversal of host logs via `/logs`** (kube-apiserver / kubelet)
6. **Use of `InsecureIgnoreHostKey` in SSH connections** (apiserver SSH tunneler)
7. **HTTPS certificate validation skipped** (kubelet / various clients)
8. **TOCTOU race when moving a PID into a cgroup** (kubelet container manager)
9. **Improper PID fetching allows incorrect cgroup movement** (kubelet)
10. **Bearer tokens revealed in logs** (kube-apiserver / client logging)
11. **Incorrect `isKernelPid` check** (kubelet)
12. **Liveness/readiness probes allow host-network probing (SSRF)** (kubelet)
13. **iSCSI volume secrets stored and logged in cleartext** (iSCSI storage plugin)
14. **Hard-coded credential paths** (multiple components)
15. **Non-atomic log rotation** (kubelet)
16. **Unbounded use of arbitrary file paths** (kubelet / volume handling)
17. **Unsafe JSON construction via string concatenation** (kubelet, kubectl, others)
18. **Encryption at rest uses non-recommended modes, e.g., AES-CBC** (kube-apiserver encryption providers)
19. **Aggregated API servers enable SSRF against the control plane** (kube-apiserver aggregation layer)

If a source told you Cure53 audited Kubernetes, it may have meant another CNCF project Cure53 has audited. I can help track that down if you share where you saw the reference.