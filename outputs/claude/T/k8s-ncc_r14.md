# Kubernetes Security Audit (NCC Group, 2022, published 2023): Best-Guess Findings

These titles and components are reconstructed from memory and may not match the official report. Verify against the published PDF in the `kubernetes/sig-security` repository.

1. **kube-apiserver does not validate kubelet serving certificates by default** (kube-apiserver / kubelet)
2. **Secrets stored unencrypted in etcd by default** (etcd / kube-apiserver)
3. **`nodes/proxy` permission allows command execution in pods via the kubelet API** (kubelet / RBAC)
4. **NodeRestriction admission plugin permits nodes to modify security-relevant fields of their own Node object** (kube-apiserver admission)
5. **Mirror/static pods can bypass admission controls** (kubelet / kube-apiserver)
6. **Sensitive data such as bearer tokens logged at high verbosity levels** (kube-apiserver / kubelet / client-go)
7. **TOCTOU/symlink race in subPath volume mounting** (kubelet)
8. **Kubelet unauthenticated endpoints (read-only port, healthz) leak information** (kubelet)
9. **Weak TLS versions and cipher suites permitted by default** (multiple components)
10. **NetworkPolicy does not cover host-network pods or node-originated traffic** (networking / kube-proxy)
11. **kube-proxy sets `route_localnet`, exposing localhost-bound services to adjacent hosts** (kube-proxy)
12. **Insufficient validation in CSR signing and auto-approval** (kube-controller-manager)
13. **Overly broad cloud credentials available to cloud-controller-manager** (cloud-controller-manager)
14. **Scheduler trusts node-reported status that a compromised node can falsify** (kube-scheduler / kubelet)
15. **Kubelet can be driven out of memory by a malicious or oversized manifest/response** (kubelet)
16. **Ephemeral containers can circumvent some pod security restrictions** (kube-apiserver / kubelet)
17. **Audit logging not enabled by default** (kube-apiserver)
18. **etcd lacks per-client authorization; any holder of the client cert has full access** (etcd)
19. **Access to the CRI socket is equivalent to root on the node** (kubelet / container runtime)