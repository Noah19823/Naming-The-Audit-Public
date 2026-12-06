I can't list 19 findings from a Cure53 audit of Kubernetes because I don't believe that report exists. Any titles I gave would be invented, which could be misleading in security work. Here are 19 findings from the **2019 Trail of Bits / Atredis Partners audit of Kubernetes**, which I believe you may be thinking of. Titles are paraphrased from memory, so please verify them against the published report in the `kubernetes/sig-security` repository.

1. **hostPath PersistentVolumes enable PodSecurityPolicy bypass**: PodSecurityPolicy / storage
2. **Kubernetes does not facilitate certificate revocation**: PKI / kube-apiserver
3. **HTTPS connections are not authenticated**: multiple components
4. **Bearer tokens are revealed in logs**: kube-apiserver / client logging
5. **Seccomp is disabled by default**: kubelet
6. **Pervasive world-accessible file permissions**: multiple components
7. **Environment variables expose sensitive data**: multiple components
8. **Use of InsecureIgnoreHostKey in SSH connections**: kube-apiserver SSH tunneler
9. **Use of InsecureSkipVerify and other TLS weaknesses**: multiple components
10. **kubeadm performs potentially dangerous reset operations**: kubeadm
11. **Overflows when using strconv.Atoi and downcasting the result**: multiple components
12. **kubelet can be driven out of memory by a malicious manifest**: kubelet
13. **kubectl can be driven out of memory by a malicious Pod specification**: kubectl
14. **Improper fetching of PIDs allows incorrect cgroup movement**: kubelet
15. **Directory traversal of host logs**: kube-apiserver / kubelet
16. **Non-constant-time password comparison**: kube-apiserver (basic auth)
17. **Encryption recommendations not in accordance with best practices**: kube-apiserver (encryption at rest)
18. **kubelet liveness probes can be used to enumerate the host network**: kubelet
19. **TOCTOU when moving a PID to the manager's cgroup**: kubelet (container manager)

If you have a link or the project name for the Cure53 report, it may cover a different CNCF project, and I can help with that.