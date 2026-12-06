1. **Authorization bypass through request path and URI normalization differences.** Mismatches between how Envoy and backend applications parse paths (encoded characters, fragments, double slashes, dot segments) can let requests evade `AuthorizationPolicy` rules. Component: Envoy HTTP connection manager, `AuthorizationPolicy` enforcement.

2. **Gateway host and authority matching bypass.** Loose matching of `Host`/`:authority` and SNI against `Gateway` and `VirtualService` hosts can route traffic to unintended virtual hosts or bypass host-based policy. Component: Istio gateway listener and route config generation in istiod.

3. **Permissive mTLS as a default or left-on state.** `PERMISSIVE` mode accepts plaintext traffic alongside mTLS, and mesh-wide or namespace-wide policy is easy to leave unset, which silently weakens workload identity guarantees. Component: `PeerAuthentication` defaults and istiod policy resolution.

4. **Sidecar injection webhook trust and annotation abuse.** Users who can create or modify pods can use annotations to override the proxy image, add volumes, or exclude ports from traffic interception, bypassing mesh controls. Component: sidecar injector (mutating admission webhook).

5. **`EnvoyFilter` as an unrestricted escape hatch.** Anyone permitted to create `EnvoyFilter` (or inline Lua/patch configs) can inject arbitrary Envoy configuration, which can disable security filters, expose data, or crash proxies, with little validation. Component: `EnvoyFilter` CRD and istiod xDS config merging.

6. **Over-privileged istiod with cluster-wide secret access.** istiod's RBAC is broad, and because it acts as the CA and config distributor, its compromise gives an attacker cluster-wide secret reach and the ability to mint identities. Component: istiod service account, RBAC, and the Citadel CA.

7. **Root CA key handling and weak certificate lifecycle controls.** The default CA key and cert are stored as Kubernetes Secrets without HSM or external KMS by default, and revocation is limited, so compromise of a workload certificate is hard to contain before expiry. Component: istiod CA, `cacerts` / `istio-ca-secret`, SDS.

8. **Privileged init and CNI components expand the attack surface.** `istio-init` and `istio-cni` require elevated capabilities (`NET_ADMIN`, `NET_RAW`) to manipulate iptables, and misconfiguration or compromise of these components yields node-level or network-level control. Component: `istio-init` container and `istio-cni` DaemonSet.

9. **Control-plane and data-plane denial of service.** Unbounded configuration size, xDS push amplification across many namespaces or endpoints, and weak default limits on headers, bodies, and connections let an unprivileged tenant degrade istiod or Envoy. Component: istiod xDS push pipeline, Envoy overload handling.

10. **Exposed debug and admin interfaces leaking secrets and enabling config changes.** The Envoy admin API (port 15000) and istiod debug endpoints can expose config dumps (including key material and tokens) and, if reachable, allow runtime modification. Component: Envoy admin interface, istiod debug/pprof endpoints.

11. **JWT and external authorization validation gaps.** `RequestAuthentication` configurations often lack audience and issuer enforcement, JWKS fetches lack integrity protections, and `ext_authz` failure modes can default to fail-open, allowing unauthenticated requests through. Component: `RequestAuthentication` / Envoy `jwt_authn` filter and external authorization integration.