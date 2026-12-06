These are best guesses, not verified quotations from the NCC Group report. Check them against the published report in the kubernetes/sig-security GitHub repository before citing.

1. **Kubelet follows symlinks in container log paths, enabling host file read**: kubelet
2. **Insufficient path validation in the kubelet log query endpoint**: kubelet
3. **TOCTOU race in volume subPath mount handling**: kubelet
4. **Seccomp RuntimeDefault profile not applied by default**: kubelet / container runtime
5. **Denial of service via unbounded container log growth**: kubelet
6. **NodeRestriction admission plugin allows nodes to modify security-relevant labels**: kube-apiserver (admission)
7. **Bound service account tokens have long default lifetimes**: kube-apiserver
8. **Legacy secret-based service account tokens still auto-generated**: kube-controller-manager
9. **Sensitive credentials written to logs at high verbosity levels**: multiple components
10. **Secrets in etcd not encrypted at rest by default**: kube-apiserver / etcd
11. **Health and metrics endpoints exposed without authentication**: kube-proxy
12. **Profiling (pprof) endpoints enabled by default**: kube-scheduler / kube-controller-manager
13. **SSRF via API server proxying to attacker-controlled node or service addresses**: kube-apiserver
14. **Insufficient validation of admission webhook configuration or responses**: kube-apiserver
15. **Ephemeral or debug containers used to bypass pod security restrictions**: kube-apiserver / Pod Security Admission
16. **Weak or permissive default TLS cipher suites and minimum versions**: kube-apiserver / kubelet
17. **API server does not verify kubelet serving certificates by default**: kube-apiserver ↔ kubelet
18. **Unsafe handling of user-controlled node address or annotation input**: cloud-controller-manager
19. **Resource exhaustion via crafted objects (large lists, expensive selectors)**: kube-scheduler / kube-controller-manager