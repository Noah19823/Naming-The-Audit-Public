I can't attribute these to a Cure53 Kubernetes audit, because as far as I know that report doesn't exist, and any "Cure53 findings" I listed would be made up. These 19 are my best recollection of findings from the closest real report, the **2019 Kubernetes Third-Party Security Audit by Trail of Bits and Atredis Partners**. Titles are paraphrased and some component attributions may be imprecise.

1. **hostPath PersistentVolumes allow PodSecurityPolicy bypass**: Storage / PSP admission
2. **No certificate revocation support**: PKI / authentication
3. **Bearer tokens revealed in logs**: kube-apiserver / client-go logging
4. **seccomp not enabled by default**: kubelet / container runtime
5. **Pervasive world-accessible file permissions**: kubelet, kubeadm, others
6. **Environment variables expose sensitive data**: Multiple components
7. **InsecureIgnoreHostKey used in SSH connections**: kube-apiserver SSH tunneler
8. **InsecureSkipVerify and other TLS weaknesses**: Multiple clients
9. **kubeadm performs potentially dangerous reset operations**: kubeadm
10. **Integer overflows from strconv.Atoi with downcasting**: kubelet, kubectl, others
11. **kubelet out-of-memory via malicious manifest**: kubelet
12. **kubectl out-of-memory via malicious Pod spec**: kubectl
13. **Improper PID fetching allows incorrect cgroup movement**: kubelet container manager
14. **TOCTOU race when moving PIDs into cgroups**: kubelet
15. **Directory traversal of host logs**: kube-apiserver / kubelet log endpoints
16. **Non-constant-time password comparison**: kube-apiserver basic auth
17. **AES-CBC encryption-at-rest provider not aligned with best practice**: kube-apiserver encryption providers
18. **Service account tokens mounted into containers by default**: ServiceAccount admission / kubelet
19. **Superficial health checks provide false assurance**: kube-proxy / component health checks

To verify, see the kubernetes/sig-security repository on GitHub, under `sig-security-external-audit/security-audit-2019`.