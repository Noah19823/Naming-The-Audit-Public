1. **Permissive mTLS as the default fallback allows plaintext traffic**: PeerAuthentication, sidecar injector defaults
2. **EnvoyFilter can bypass or weaken security policy**: Istio control plane (istiod) config translation, EnvoyFilter CRD
3. **AuthorizationPolicy semantics are easy to misconfigure**: AuthorizationPolicy, RBAC filter, default-allow when no policy matches
4. **Header normalization and path-matching inconsistencies enable policy bypass**: Envoy HTTP connection manager, AuthorizationPolicy path matching
5. **JWT validation gaps (audience, issuer, algorithm, and JWKS handling)**: RequestAuthentication, Envoy jwt_authn filter
6. **Insufficient validation of CRD fields by the admission webhook**: istiod validating webhook, CRD schema validation
7. **Cross-namespace configuration leakage through exportTo defaults**: Service and ServiceEntry visibility, istiod service registry
8. **Excessive istiod privileges to read Kubernetes Secrets cluster-wide**: istiod RBAC, SDS/credential fetching for gateways
9. **Certificate lifecycle weaknesses (rotation, revocation, and long-lived root CA material)**: istiod built-in CA (Citadel), workload certificate issuance
10. **Weak trust-domain and identity validation across multicluster and federated meshes**: SPIFFE identity handling, trust-domain aliases, multicluster peering
11. **xDS API trusts connecting clients without sufficient authentication or authorization**: istiod xDS server (DiscoveryServer), sidecar bootstrap
12. **Debug and introspection endpoints exposing sensitive configuration**: istiod debug port, Envoy admin interface (config_dump, pprof)
13. **Unauthenticated or weakly protected metrics and telemetry endpoints**: Prometheus scrape endpoints, Envoy stats, telemetry API
14. **Sidecar injection webhook can be abused to mutate pods with elevated settings**: Sidecar injector, MutatingWebhookConfiguration, injection templates
15. **Privileged CNI and init containers expand node attack surface**: istio-cni node agent, istio-init (NET_ADMIN/NET_RAW capabilities)
16. **Remote WebAssembly plugin and extension loading lacks integrity verification**: WasmPlugin API, Telemetry/extension image pulling
17. **ServiceEntry and egress configuration can enable unintended outbound access or routing abuse**: ServiceEntry, DNS proxy, egress gateway configuration
18. **Supply chain and release integrity gaps (artifact signing, provenance, dependency pinning)**: Release pipeline, Helm charts, container image build process, third-party Go and Envoy dependencies