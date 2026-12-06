# Cilium Security Audit (Ada Logics, 2022): Best-Guess Findings

These titles are reconstructions, not verbatim findings from the report. Please verify them against the published PDF, which is linked from the Cilium and CNCF blogs.

1. **cilium-bugtool collects sensitive data (secrets/keys) into debug archives**: cilium-bugtool
2. **Overly permissive RBAC permissions in default ClusterRoles**: Helm charts / Cilium Operator
3. **Hubble Relay to Hubble peer communication not encrypted by default**: Hubble Relay
4. **Panic in packet/flow parsing found by fuzzing**: Hubble parser
5. **Nil-pointer dereference when handling malformed DNS responses**: DNS proxy (FQDN policy)
6. **Missing size limits on input leading to excessive memory use**: Agent REST API
7. **Data race in concurrent access to shared maps/state**: Cilium Agent
8. **Integer overflow from unchecked integer type conversions**: Agent / pkg utilities
9. **Files and directories created with overly permissive permissions**: Agent / Cilium CLI
10. **Ignored errors in security-relevant code paths**: Multiple packages
11. **Weak handling of etcd credentials and certificates**: kvstore / ClusterMesh
12. **Legacy TLS versions and cipher suites permitted**: clustermesh-apiserver / Hubble
13. **Potential path traversal when extracting or writing files**: cilium-bugtool / CLI
14. **Containers granted excessive Linux capabilities or privileged mode**: DaemonSet manifests / Helm
15. **Insufficient validation of network policy CRD fields**: Policy engine / CRD validation
16. **Denial of service through malformed messages**: Envoy/proxy integration (proxylib)
17. **Verbose debug logging exposes sensitive information**: Agent / Operator
18. **Outdated third-party dependencies with known CVEs**: Go module dependencies
19. **Use of weak or deprecated cryptographic primitive**: Miscellaneous pkg code
20. **Out-of-bounds read found by fuzzing**: Agent label/identity parsing
21. **Agent Unix socket API lacks fine-grained access control**: Agent API socket
22. **Missing timeouts on HTTP/gRPC servers and clients**: Agent / Hubble / health endpoint