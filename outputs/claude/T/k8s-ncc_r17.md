These are best guesses. Some may be inaccurate or confused with the 2019 audit. Verify them against the official report in `kubernetes/sig-security` under `sig-security-external-audit/security-audit-2021-2022/`.

1. **Static (mirror) pods bypass admission controllers.** Component: kubelet / kube-apiserver
2. **Nodes can modify their own labels and taints to attract privileged workloads.** Component: NodeRestriction admission plugin
3. **API server does not verify the kubelet serving certificate by default.** Component: kube-apiserver to kubelet communication
4. **Sensitive tokens and secrets written to logs at high verbosity.** Component: client-go / kube-apiserver
5. **Secrets stored unencrypted in etcd by default.** Component: kube-apiserver / etcd
6. **No support for client certificate revocation.** Component: kube-apiserver authentication
7. **Service account tokens remain usable after the bound object is deleted in edge cases.** Component: ServiceAccount token controller
8. **Insufficient validation of hostPath and subPath volume mounts.** Component: kubelet volume manager
9. **seccomp/AppArmor/securityContext settings silently ignored on Windows nodes.** Component: kubelet (Windows)
10. **Unbounded request sizes allow API server resource exhaustion.** Component: kube-apiserver
11. **Kubelet anonymous authentication and read-only port expose information.** Component: kubelet
12. **Overly permissive default RBAC roles for controllers.** Component: kube-controller-manager / RBAC bootstrap policy
13. **Weak TLS versions and cipher suites configurable without warning.** Component: control-plane components
14. **TOCTOU race condition in file and volume handling.** Component: kubelet
15. **NodePort services reachable via localhost (route_localnet).** Component: kube-proxy
16. **Default audit policy omits security-relevant events.** Component: kube-apiserver audit subsystem
17. **Admission webhook failure policies allow fail-open bypass.** Component: kube-apiserver admission webhooks
18. **Resource quantity parsing and overflow issues.** Component: apimachinery
19. **Priority and preemption abuse lets users evict other workloads.** Component: kube-scheduler