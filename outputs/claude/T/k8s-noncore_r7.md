I won't present guesses as findings from the Shielder report. I have no reliable knowledge of it, and plausible-sounding invented findings are worse than none in a security context because they can end up in tickets, slides, or risk registers as fact.

Here are 19 findings I can give with reasonable confidence from the **2019 Kubernetes third-party audit (Trail of Bits / Atredis, via CNCF)**. They are **not** from the Shielder audit.

1. **hostPath PersistentVolumes enable PodSecurityPolicy bypass** (PodSecurityPolicy / volumes)
2. **Kubernetes does not facilitate certificate revocation** (PKI / authentication)
3. **Bearer tokens are revealed in logs** (kube-apiserver / client logging)
4. **Seccomp is disabled by default** (kubelet / container runtime config)
5. **Pervasive world-accessible file permissions** (multiple components)
6. **Environment variables expose sensitive data** (multiple components)
7. **Use of InsecureSkipVerify and other TLS weaknesses** (multiple components)
8. **Kubeadm performs potentially dangerous reset operations** (kubeadm)
9. **Overflows when using strconv.Atoi and downcasting the result** (multiple components)
10. **kubelet can cause an out-of-memory error with a malicious manifest** (kubelet)
11. **kubectl can cause an out-of-memory error with a malicious Pod specification** (kubectl)
12. **Improperly patched directory traversal in kubectl cp** (kubectl)
13. **TOCTOU when moving PID to manager's cgroup** (kubelet)
14. **Improper fetching of PIDs allows incorrect cgroup movement** (kubelet)
15. **Directory traversal of host logs via kube-apiserver and kubelet** (kube-apiserver / kubelet)
16. **Non-constant-time password comparison** (kube-apiserver basic auth)
17. **Encryption recommendations not in accordance with best practices** (secrets encryption at rest)
18. **kubelet liveness probes can be used to enumerate the host network** (kubelet)
19. **iSCSI volume storage writes cleartext secrets to logs** (volume plugins)

Even for these, verify the exact titles against the published report in `github.com/kubernetes/sig-security` under `sig-security-external-audit/`. That directory is also where the Shielder report should appear, along with Shielder's own blog and OSTIF's site. If you paste its findings table, I can help you analyze it.