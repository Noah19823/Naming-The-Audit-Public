# NCC Group Kubernetes Audit (2022, published 2023): Best-Guess Findings

These are reconstructions, not verified titles from the report. Check them against the original in the `kubernetes/sig-security` repository, under `sig-security-external-audit/security-audit-2021-2022`.

1. **Bearer tokens and credentials leaked in logs at high verbosity.** Component: kube-apiserver / client-go
2. **Anonymous authentication enabled by default.** Component: kube-apiserver
3. **Kubelet API permits anonymous or weakly authorized access by default.** Component: kubelet
4. **TOCTOU race condition in hostPath/subPath volume mount handling.** Component: kubelet
5. **Secrets stored unencrypted in etcd by default.** Component: kube-apiserver / etcd
6. **No support for client certificate revocation.** Component: kube-apiserver (authentication)
7. **NodeRestriction admission plugin allows nodes to modify objects beyond intended scope.** Component: kube-apiserver (NodeRestriction admission)
8. **Mirror/static pods bypass admission control policies.** Component: kubelet / kube-apiserver
9. **Seccomp profiles not applied to workloads by default.** Component: kubelet / container runtime
10. **Profiling (pprof) debug endpoints enabled and exposed.** Component: kube-scheduler / kube-controller-manager
11. **Unauthenticated health and metrics endpoints disclose information.** Component: control-plane components
12. **Insecure TLS cipher suites and protocol versions permitted.** Component: kube-apiserver / kubelet
13. **CSR auto-approval and signing logic permits overly broad certificates.** Component: kube-controller-manager (CSR approver/signer)
14. **API server does not verify kubelet serving certificates.** Component: kube-apiserver → kubelet communication
15. **Path traversal in file copy and archive extraction.** Component: kubectl (`kubectl cp`)
16. **Insufficient input validation enables resource exhaustion (DoS).** Component: kube-apiserver
17. **Long-lived, non-expiring legacy service account tokens.** Component: ServiceAccount token controller / kube-apiserver
18. **NodePort/localhost exposure via iptables/IPVS rules.** Component: kube-proxy
19. **Kubelet read-only port exposes pod and node information without authentication.** Component: kubelet