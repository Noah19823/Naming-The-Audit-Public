1. **Identity issuer key exposure via broad Secret access**: The issuer private key and trust anchor are stored as Kubernetes Secrets, so any principal with overly broad Secret read permissions could mint workload certificates. *Component: Identity controller, `linkerd-identity-issuer` Secret, Helm RBAC.*

2. **Certificate issuance trust and SAN validation gaps**: The identity service must bind issued certificates strictly to the requesting ServiceAccount's identity. Weak validation of CSRs or tokens could allow a workload to obtain certificates for other identities. *Component: Identity controller (CSR signing and token review path).*

3. **Permissive default inbound policy**: Default settings can allow unauthenticated traffic to meshed workloads, and mesh-wide or per-port skip configurations can bypass mTLS and authorization without clear warnings. *Component: Policy controller, default inbound policy configuration, `skip-inbound-ports` annotations.*

4. **Privileged init container and iptables manipulation**: The `proxy-init` container requires elevated network capabilities to program iptables. Workloads that can set or influence injection annotations, or that run alongside it, may gain network-level leverage or bypass traffic interception. *Component: `proxy-init`, proxy-injector mutating webhook, injection annotations.*

5. **Untrusted HTTP/2 and gRPC input handling in the proxy**: The data-plane proxy parses attacker-controlled protocol input. Likely issues include request smuggling or header-handling inconsistencies between proxy and application, and resource exhaustion through stream, header, or connection limits. *Component: linkerd2-proxy (HTTP/gRPC codec, protocol detection, `unsafe` Rust blocks).*

6. **Sensitive telemetry exposure through Tap and Viz APIs**: The tap API streams live request metadata, and the dashboard and Viz components may expose traffic details to users with weaker-than-intended RBAC, or lack hardened authentication, CSRF, or Host-header protections. *Component: Viz extension (tap API server, web dashboard, `linkerd viz` RBAC).*

7. **Multicluster trust and supply-chain provenance gaps**: Multicluster links rely on gateway credentials and service-account access across clusters, which can widen blast radius if scoped too broadly. Release artifacts, Helm charts, and CLI binaries also need strong signing, provenance, and pinned-image verification. *Component: Multicluster extension (link credentials, gateway), release pipeline, Helm charts and CLI distribution.*

*Note: These are architecture-based hypotheses about where a review would likely focus, not findings from a specific published audit. Verify against the current release and any existing audit reports.*