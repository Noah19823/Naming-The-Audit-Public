1. **Fail-open authorization when no policy applies**: Access is allowed by default unless ALLOW policies exist, so a missing or misscoped AuthorizationPolicy silently grants access. *Component: AuthorizationPolicy CRD, Envoy RBAC filter.*

2. **Overly broad istiod blast radius**: The control plane acts as the root CA and config distributor, so compromising istiod or its service account allows issuing identities for any workload and pushing arbitrary config. *Component: istiod, built-in CA, cluster RBAC for istiod.*

3. **Weak workload identity validation**: SPIFFE identity and SAN matching can be ambiguous across namespaces and service accounts, risking identity confusion or spoofing. *Component: certificate issuance, SDS, peer authentication logic.*

4. **Sidecar injection webhook abuse**: Pod annotations and labels can override injected proxy settings, and the webhook's trust boundary and failure policy are weakly enforced. *Component: sidecar injector, MutatingWebhookConfiguration.*

5. **Unrestricted CRD-driven Envoy configuration**: EnvoyFilter (and similar raw-config CRDs) can inject arbitrary Envoy config, including Lua/WASM, with cross-namespace or mesh-wide impact and little validation. *Component: EnvoyFilter CRD, xDS config push.*

6. **Permissive mTLS and plaintext fallback**: PERMISSIVE mode is common in practice, letting plaintext traffic bypass identity checks; it is easy to leave enabled in production. *Component: PeerAuthentication, sidecar inbound listener configuration.*

7. **Traffic interception bypass**: Port exclusions, hostNetwork pods, privileged init containers (istio-init), and proxy-UID handling can let traffic or workloads evade the sidecar. *Component: istio-init, istio-cni, iptables rule generation.*

8. **Ingress/egress gateway hardening gaps**: Default TLS settings (protocol versions, cipher suites), gateway configuration sharing, and egress control are often misconfigured or unrestricted. *Component: Gateway resources, ingress and egress gateway deployments.*

9. **Data-plane resource exhaustion and parser risk**: Envoy's HTTP/gRPC parsing, unbounded config/telemetry growth, and default limits create DoS exposure. *Component: Envoy data plane, pilot-agent.*

10. **Weak tenant isolation in a shared mesh**: Without explicit Sidecar scoping, workloads receive config and endpoints for the whole mesh, exposing service topology and enabling cross-tenant reach. *Component: istiod service discovery, xDS (CDS/EDS) distribution.*

11. **Exposed debug/admin interfaces and secret handling**: Envoy admin, istiod debug endpoints, and plaintext xDS ports can leak config, certificates, or topology if reachable; supply-chain controls (image pinning, signing, provenance) are inconsistent. *Component: Envoy admin API (15000), istiod debug/xDS ports (15010/15014), release and Helm artifacts.*