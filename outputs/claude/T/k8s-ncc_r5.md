# NCC Group Kubernetes Audit (2022, report published 2023): Best-Guess Findings

These are reconstructions from memory, not verified against the report. Check the published PDF in the `kubernetes/sig-security` repository before relying on them.

1. **Sensitive data (bearer tokens, credentials) written to logs at high verbosity.** Component: kube-apiserver / client-go
2. **Kubelet anonymous authentication enabled by default.** Component: kubelet
3. **Seccomp not applied by default (Unconfined profile).** Component: kubelet / container runtime
4. **No mechanism for revoking client certificates.** Component: kube-apiserver (authentication)
5. **Weak or legacy TLS versions and cipher suites permitted.** Component: kube-apiserver / kubelet
6. **Secrets stored unencrypted in etcd by default.** Component: etcd / kube-apiserver
7. **Gaps allowing nodes to modify objects beyond their scope.** Component: NodeRestriction admission plugin
8. **Denial of service via oversized or malicious manifests.** Component: kube-apiserver
9. **Memory exhaustion via crafted static pod manifests.** Component: kubelet
10. **Symlink and path-handling weaknesses in host file operations.** Component: kubelet (volumes/logs)
11. **Unbounded container log growth leading to disk exhaustion.** Component: kubelet
12. **Insufficient validation of admission webhook configuration (bypass potential).** Component: kube-apiserver admission webhooks
13. **Unauthenticated health/metrics endpoints leak information.** Component: kube-scheduler / kube-controller-manager
14. **Overly permissive default RBAC for controllers or service accounts.** Component: kube-controller-manager / RBAC
15. **Long-lived legacy service account token Secrets.** Component: kube-controller-manager (token controller)
16. **Services exposed on unintended interfaces (localhost/NodePort).** Component: kube-proxy
17. **Cloud credentials or instance metadata reachable from pods.** Component: cloud-controller-manager / node
18. **TOCTOU race conditions in file and volume mount handling.** Component: kubelet
19. **Use of deprecated or weak cryptographic primitives.** Component: certificate handling (various components)