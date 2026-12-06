# 11 Likely Security Weaknesses in an Istio Security Review

These are the weaknesses most likely to surface in a combined code review and threat model, based on Istio's architecture and the kinds of issues found in its public audits and advisories.

1. **Permissive mTLS by default allows plaintext traffic.** PeerAuthentication defaults to PERMISSIVE mode, so mesh workloads accept unauthenticated plaintext during and after migration.
   *Affected component:* Security policy / PeerAuthentication (istiod + sidecar)

2. **Unauthenticated debug and introspection endpoints.** The `/debug/*` xDS endpoints (e.g., syncz, configz, registryz) and monitoring port 15014 can leak mesh config, secrets metadata, and topology to anything that can reach istiod.
   *Affected component:* istiod (Pilot)

3. **AuthorizationPolicy bypass via path normalization mismatch.** Inconsistent handling of `%2F`, `//`, `..`, case, and trailing characters between Envoy matching and backend applications allows policy evasion.
   *Affected component:* Envoy RBAC filter / AuthorizationPolicy translation

4. **Overly broad Kubernetes RBAC for the control plane.** Istiod and gateways often have cluster-wide `get/list/watch` on Secrets, so a compromised control plane or gateway pod exposes every TLS secret in the cluster.
   *Affected component:* istiod / Helm charts / gateway deployment RBAC

5. **SSRF via remote JWKS fetching.** RequestAuthentication `jwksUri` causes istiod to fetch arbitrary URLs, which can reach internal and metadata services without sufficient destination restrictions.
   *Affected component:* istiod (JWT/JWKS resolver)

6. **Envoy admin interface reachable from inside the pod.** Port 15000 is unauthenticated. An application-level compromise or SSRF can dump config and certificates, change log levels, or shut down the proxy.
   *Affected component:* Envoy sidecar / pilot-agent bootstrap

7. **Traffic interception bypass.** Workloads with `NET_ADMIN`/`NET_RAW`, UID 1337, or excluded ports and CIDRs can bypass the sidecar's iptables redirection and skip mTLS and policy entirely.
   *Affected component:* istio-init / istio-cni / iptables rules

8. **Insufficient input validation and resource limits in xDS and config processing.** Large or malformed CRDs, unbounded protocol sniffing, or excessive xDS connections cause CPU or memory exhaustion (DoS).
   *Affected component:* istiod config validation / Envoy protocol detection

9. **Weak certificate issuance and identity verification.** Missing rate limiting on CSRs, overly long default cert or root CA lifetimes, and reliance on trust in the JWT audience or service-account token for SPIFFE identity issuance.
   *Affected component:* istiod CA (Citadel) / istio-agent SDS

10. **Unsafe file handling in CLI tooling.** Path traversal (zip/tar slip) in archive extraction, plus insecure temp file and permission handling, in `istioctl` bug-report and related commands.
    *Affected component:* istioctl

11. **Cross-namespace and gateway configuration hijacking.** Insufficient isolation lets a tenant's VirtualService or Gateway claim hosts or routes belonging to another namespace. The cause is default `exportTo: *` and missing hostname ownership checks.
    *Affected component:* Gateway / VirtualService / Gateway API controller in istiod