1. **Overly broad Kubernetes RBAC permissions (cluster-wide Secrets and CRD write access).** Component: cilium-agent / cilium-operator ClusterRoles (Helm chart)
2. **Excessive container privileges (CAP_SYS_ADMIN, CAP_NET_ADMIN, CAP_BPF, hostNetwork, host mounts), so a compromise leads to node takeover.** Component: cilium-agent DaemonSet
3. **Unauthenticated local API over a Unix socket allowing policy and endpoint changes.** Component: cilium-agent REST API (`/var/run/cilium/cilium.sock`)
4. **Hubble Relay/server exposed without mTLS or with weak TLS, leaking flow metadata.** Component: Hubble / Hubble Relay / Hubble UI
5. **Unauthenticated metrics, health, pprof and admin endpoints exposing internal state.** Component: cilium-agent, cilium-operator, Envoy admin interface
6. **Plaintext traffic leak during startup, restart or key rotation.** Component: transparent encryption (WireGuard / IPsec datapath)
7. **Weak IPsec key management (static PSK in a Secret, manual rotation, SPI/nonce reuse risk).** Component: IPsec key management
8. **Network policy bypass on specific paths (NodePort/hostPort, host-network pods, IP fragments).** Component: BPF datapath (bpf_lxc, bpf_host)
9. **L7 HTTP policy bypass via request smuggling or path/header normalization differences.** Component: Envoy-based L7 proxy / cilium-envoy filters
10. **DNS proxy cache poisoning or desync causing toFQDNs policy to allow unintended IPs.** Component: DNS proxy / FQDN policy engine
11. **Resource exhaustion via crafted DNS responses or high-cardinality FQDN rules.** Component: DNS proxy / identity allocator
12. **BPF map exhaustion (CT/NAT/policy maps) leading to denial of service or fail-open behavior.** Component: BPF datapath maps
13. **Namespace-scoped CiliumNetworkPolicy affecting endpoints outside its namespace.** Component: policy repository / CNP parsing
14. **Security identity spoofing via user-controllable labels.** Component: identity allocation (CRD/kvstore backend)
15. **ClusterMesh trust weaknesses (shared etcd credentials, broad cross-cluster access, weak certificate validation).** Component: clustermesh-apiserver / kvstoremesh
16. **Non-least-privilege kvstore access, where a single credential can rewrite global state.** Component: kvstore (etcd) backend
17. **TLS Secrets synced cluster-wide into the Cilium namespace, widening exposure.** Component: Ingress / Gateway API controller (operator secret sync)
18. **Unauthenticated BGP sessions or missing route filtering, enabling route injection.** Component: BGP Control Plane (GoBGP integration)
19. **Insecure host file permissions on the CNI binary/config, bpffs pins and state directories.** Component: CNI plugin installation / host filesystem
20. **Secrets, keys or tokens leaked in debug bundles and logs.** Component: cilium-cli sysdump / bugtool / agent logging
21. **Parser robustness bugs (panics, integer overflows, unchecked lengths) on untrusted input.** Component: Go packet parsers, Hubble parsers, CRD/policy decoding
22. **Supply-chain weaknesses (unpinned dependencies or GitHub Actions, CI workflow injection, image provenance gaps).** Component: GitHub Actions CI / release and image pipeline