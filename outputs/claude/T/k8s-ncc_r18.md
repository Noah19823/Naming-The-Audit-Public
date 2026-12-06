# NCC Group Kubernetes Audit (2022/2023): Best-Guess Findings

These are best guesses from memory, not a verified list. Titles and components may be inaccurate. Verify against the official report in `kubernetes/sig-security` (`sig-security-external-audit/security-audit-2021-2022/`).

1. **Ephemeral containers bypass ImagePolicyWebhook admission.** Component: kube-apiserver (admission)
2. **Ephemeral containers bypass ServiceAccount mountable-secrets enforcement.** Component: kube-apiserver (admission)
3. **AES-CBC encryption-at-rest provider vulnerable to padding-oracle-style weaknesses.** Component: kube-apiserver (encryption config)
4. **Secrets not encrypted at rest in etcd by default.** Component: kube-apiserver / etcd
5. **Sensitive data (tokens, credentials) written to logs.** Component: kubelet / kube-apiserver
6. **Profiling (pprof) endpoints enabled by default.** Component: kube-scheduler / kube-controller-manager
7. **Weak or legacy TLS cipher suites allowed by default.** Component: kube-apiserver / kubelet
8. **Kubelet anonymous authentication and read-only port enabled in default configurations.** Component: kubelet
9. **Seccomp profile defaults to Unconfined.** Component: kubelet / container runtime
10. **Symlink handling issues in subPath and volume mounts.** Component: kubelet
11. **Windows path validation bypass for volume mounts.** Component: kubelet (Windows)
12. **Files and directories created with overly permissive permissions.** Component: kubelet
13. **TOCTOU race conditions in file operations.** Component: kubelet
14. **NodeRestriction does not fully constrain node-modifiable fields.** Component: kube-apiserver (admission)
15. **Memory exhaustion via unbounded responses from a compromised node.** Component: kube-apiserver
16. **Missing request size or rate limits enabling denial of service.** Component: kube-apiserver
17. **Long-lived ServiceAccount tokens and insufficient token expiry controls.** Component: kube-controller-manager / kube-apiserver
18. **NodePort services unexpectedly reachable on localhost (route_localnet).** Component: kube-proxy
19. **Insufficient input validation in cloud provider integrations.** Component: cloud-controller-manager