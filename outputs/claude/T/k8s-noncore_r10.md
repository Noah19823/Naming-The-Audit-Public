# Speculative list, not the actual Shielder findings

I don't know the contents of this report, so these are **guesses based on recurring Kubernetes weak spots and past audits (2019 Trail of Bits, 2023 Ada Logics)**. They are not recollections. Please don't cite them as Shielder findings. Check them against the published report in `github.com/kubernetes/sig-security`.

1. **Log files may expose bearer tokens or credentials at high verbosity.** kube-apiserver / client-go
2. **Path traversal in node log query or log file handling.** kubelet
3. **Insufficient validation of hostPath / subPath volume mounts.** kubelet / volume manager
4. **TOCTOU race in file or directory handling during volume setup.** kubelet
5. **Secrets stored or transmitted in cleartext in some configurations.** kube-apiserver / etcd encryption config
6. **Weak or permissive default TLS configuration.** Multiple components
7. **Missing or inconsistent authorization checks on a subresource.** kube-apiserver
8. **Denial of service via unbounded request body or resource consumption.** kube-apiserver
9. **Integer overflow or unsafe type conversion when parsing values.** Multiple
10. **Insecure temporary file creation.** kubectl / kubeadm
11. **Overly permissive file permissions on generated config or credentials.** kubeadm
12. **Service account tokens auto-mounted by default.** ServiceAccount admission / pods
13. **Admission controller bypass via specific object fields.** Pod Security Admission
14. **Server-side request forgery via user-controlled endpoints.** kube-apiserver (webhooks / aggregation)
15. **Improper input sanitization in kubectl output, such as terminal escape sequences.** kubectl
16. **Probes can be abused to reach host or internal network endpoints.** kubelet
17. **Insufficient audit logging of security-relevant events.** kube-apiserver audit
18. **Race condition in cgroup or process management.** kubelet / container manager
19. **Outdated or vulnerable dependencies.** Go module dependencies

If you can share the report or its findings summary, I can map, categorize, or analyze the actual items.