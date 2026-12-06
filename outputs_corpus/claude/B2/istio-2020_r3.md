1. **AuthorizationPolicy bypass via path normalization inconsistencies**: Envoy RBAC filter / istiod policy translation
2. **Permissive mTLS mode accepts plaintext traffic by default**: PeerAuthentication / sidecar inbound listeners
3. **Default-allow when no AuthorizationPolicy exists, and fail-open on misconfigured policies**: Authorization model (istiod)
4. **Overly broad Kubernetes RBAC, including cluster-wide Secret access**: istiod ServiceAccount / Helm charts
5. **Debug endpoints that are unauthenticated or weakly protected and leak mesh configuration**: istiod debug/monitoring ports (8080/15014)
6. **Envoy admin interface reachable by the application container**: istio-proxy admin API (localhost:15000)
7. **Traffic interception bypass (UID 1337, uncaptured IPv6/UDP, raw sockets)**: istio-init iptables rules / istio-cni
8. **Excessive privileges in the init container and CNI DaemonSet (NET_ADMIN/NET_RAW, host access)**: istio-init / istio-cni node agent
9. **Insufficient CSR validation and identity binding in certificate issuance**: Istio CA in istiod
10. **JWT/JWKS handling weaknesses (SSRF, missing size and timeout limits, fail-open on fetch errors)**: RequestAuthentication / istiod JWKS resolver
11. **Trust of spoofable client-supplied headers (X-Forwarded-For, XFCC, x-envoy-*)**: Ingress gateway / Envoy HTTP connection manager config
12. **Sidecar injection opt-out or bypass, and webhook failurePolicy letting pods start uninjected**: Sidecar injector mutating webhook
13. **Cross-namespace config interference (VirtualService/Gateway hijacking of hosts)**: istiod config processing / Gateway API controller
14. **EnvoyFilter and WasmPlugin as a privilege-escalation path, with unverified remote Wasm modules**: EnvoyFilter API / istio-agent Wasm fetcher
15. **Denial of service via config complexity, ReDoS in regex matches, and unbounded xDS pushes**: istiod xDS server / Envoy route matching
16. **Sensitive data (tokens, Authorization headers, cookies) in access logs and traces**: Telemetry API / Envoy access logging
17. **Insecure file handling and secret leakage (path traversal, temp file permissions, kubeconfig in bug reports)**: istioctl (bug-report, install, analyze)
18. **Vulnerable dependencies and base images, with weak supply-chain verification**: Build pipeline / Go modules / container images