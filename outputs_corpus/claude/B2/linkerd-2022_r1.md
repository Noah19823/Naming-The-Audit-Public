1. **Long-lived trust anchor and issuer keys stored as plain Secrets with no automatic rotation.** Component: Identity controller / installation (`linkerd-identity-issuer` secret, trust roots).
2. **Weak ServiceAccount-token-to-certificate binding (token replay, insufficient audience or expiry validation).** Component: Identity controller (certify/CSR API).
3. **Permissive default authorization policy that accepts plaintext from unmeshed clients.** Component: Policy controller / linkerd2-proxy inbound.
4. **`l5d-dst-override` and other `l5d-*` headers trusted from untrusted sources, enabling request rerouting and spoofing.** Component: linkerd2-proxy outbound routing.
5. **Tap exposes sensitive live request metadata, with coarse authorization.** Component: Viz extension (tap API, tap-injector).
6. **Unauthenticated dashboard, Prometheus, and Grafana, exposed to DNS rebinding and CSRF.** Component: Viz extension (web, metrics-api, Prometheus).
7. **Proxy admin port (4191) reachable from other pods, leaking information and enabling DoS.** Component: linkerd2-proxy admin server.
8. **Traffic-interception bypass via skip/opaque ports and the proxy UID, plus a privileged init container.** Component: linkerd-init (proxy-init iptables) / linkerd-cni.
9. **Over-privileged multicluster link credentials and a publicly exposed gateway, enabling cross-cluster pivoting.** Component: Multicluster extension (service-mirror controller, gateway).