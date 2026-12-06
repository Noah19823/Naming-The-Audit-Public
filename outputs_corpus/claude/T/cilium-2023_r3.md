**Caveat:** These are reconstructions, not the verified contents of the Ada Logics report. Titles, components, and even whether each item appears in the report may be wrong. Check the official PDF on the Cilium/CNCF site before citing.

1. **Debug mode logs sensitive data such as keys and tokens.** Component: Cilium agent (logging)
2. **Bugtool archives may collect secrets and credentials.** Component: cilium-bugtool
3. **Overly permissive RBAC permissions for the operator.** Component: cilium-operator (Helm/Kubernetes manifests)
4. **Agent DaemonSet runs with broad privileges or as root.** Component: Cilium agent deployment
5. **Files and directories created with overly permissive modes.** Component: Agent/CLI file handling
6. **Unix domain API socket accessible with weak permissions.** Component: Cilium agent API
7. **HTTP servers lack read/write timeouts (Slowloris-style DoS).** Component: Hubble, health, and metrics endpoints
8. **Unbounded memory growth when processing flows.** Component: Hubble / Hubble Relay
9. **Missing rate limiting on API endpoints.** Component: Cilium agent API
10. **Nil-pointer dereference crash found via fuzzing.** Component: Hubble parser
11. **Out-of-bounds read or index panic in packet decoding (fuzzing).** Component: pkg/monitor / Hubble decoder
12. **Panic on malformed label or selector input (fuzzing).** Component: pkg/labels / pkg/policy
13. **Integer overflow or truncation in type conversion.** Component: Policy / datapath map handling
14. **Data race detected under the race detector.** Component: Agent internals (e.g., endpoint manager)
15. **Unchecked errors, including on deferred Close calls.** Component: Multiple packages
16. **Use of math/rand where cryptographic randomness may be expected.** Component: ID/nonce generation
17. **TLS configuration weaknesses (minimum version, verification options).** Component: Clustermesh / kvstore (etcd) client
18. **Denial of service via crafted Kubernetes annotations or resources.** Component: Agent Kubernetes watchers
19. **Insecure temporary file handling.** Component: cilium CLI
20. **Outdated or vulnerable third-party dependencies.** Component: Go module dependencies
21. **Use of deprecated Go APIs (informational).** Component: Codebase-wide
22. **Insufficient input validation in policy/CRD processing.** Component: CiliumNetworkPolicy handling