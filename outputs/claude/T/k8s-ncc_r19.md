# NCC Group Kubernetes Security Audit (report published 2023): Best-Guess Findings

These are my best guesses. Titles, wording, and components may not match the published report, so verify against `kubernetes/sig-security` → `sig-security-external-audit/security-audit-2021-2022/`.

1. **NodeRestriction admission plugin can be bypassed to modify objects outside the node's scope.** Component: kube-apiserver (NodeRestriction admission)
2. **Compromised node can create mirror pods that evade admission controls.** Component: kubelet / kube-apiserver
3. **Nodes can self-assign labels or taints to attract sensitive workloads.** Component: kubelet / NodeRestriction
4. **Bearer tokens and sensitive headers logged at high verbosity.** Component: kube-apiserver / client-go
5. **Secrets stored unencrypted in etcd by default.** Component: kube-apiserver / etcd
6. **Weak TLS versions and cipher suites permitted by default.** Component: kube-apiserver, kubelet
7. **Kubelet anonymous authentication or read-only port enabled in some configurations.** Component: kubelet
8. **Symlink / TOCTOU race in volume subPath handling.** Component: kubelet (volume manager)
9. **Arbitrary host file read via kubelet log endpoints and symlinks.** Component: kubelet
10. **Seccomp defaults to Unconfined.** Component: kubelet / CRI
11. **SSRF via API server proxy to node and pod addresses.** Component: kube-apiserver (proxy subresource)
12. **Insufficient validation of node-reported addresses and hostname override.** Component: kubelet / kube-apiserver
13. **Missing request size and rate limits enable denial of service.** Component: kube-apiserver
14. **Overly permissive file permissions on certificates and kubeconfig files.** Component: kubeadm / kubelet
15. **Service account tokens automounted by default.** Component: kube-controller-manager / ServiceAccount admission
16. **NodePort services reachable via localhost (route_localnet).** Component: kube-proxy (iptables mode)
17. **Scheduler trusts manipulable node-reported status.** Component: kube-scheduler
18. **Unchecked errors and unsafe Go API usage.** Component: multiple components (codebase-wide)
19. **Audit logging disabled or insufficient by default.** Component: kube-apiserver (audit subsystem)