# Kubernetes NCC Group Audit (2022, published 2023): Best-Guess Findings

These titles are reconstructed from memory and are not verified against the actual report. Some may be conflated with findings from other Kubernetes audits.

1. **Kubelet anonymous authentication / weak authorization defaults**: kubelet
2. **Read-only port exposes pod and node information**: kubelet
3. **Debugging/profiling (pprof) handlers enabled by default**: kubelet / kube-apiserver
4. **Secrets not encrypted at rest by default**: kube-apiserver / etcd
5. **Sensitive data (tokens, secrets) written to logs at high verbosity**: multiple components (klog)
6. **Log injection via unsanitized user-controlled input**: kube-apiserver
7. **Webhook / aggregated API redirect handling enabling SSRF**: kube-apiserver
8. **Insufficient NodeRestriction enforcement allowing a node to modify other objects**: kube-apiserver (NodeRestriction admission)
9. **Symlink / TOCTOU race in volume subPath handling**: kubelet (volume manager)
10. **Path traversal in file copy operations**: kubectl (`kubectl cp`)
11. **Seccomp not applied by default (Unconfined profile)**: kubelet / pod security defaults
12. **Unbounded request body reads leading to memory exhaustion (DoS)**: kube-apiserver
13. **No rate limiting on authentication attempts**: kube-apiserver
14. **Weak or legacy TLS cipher suites permitted by default**: kube-apiserver / kubelet
15. **Use of weak hash algorithms (SHA-1/MD5)**: client-go / utility libraries
16. **Long-lived, auto-mounted service account tokens**: kube-controller-manager / ServiceAccount admission
17. **Metrics and health endpoints bound to all interfaces**: kube-proxy
18. **Inconsistent validation of resource names and labels across components**: kube-apiserver (validation)
19. **Insufficient isolation between scheduler extenders and the core scheduler**: kube-scheduler

To verify, check the published report in the `kubernetes/sig-security` repository under `sig-security-external-audit/`.