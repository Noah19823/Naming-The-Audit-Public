# 11 Likely Security Weaknesses in an Istio Review

These are informed predictions based on Istio's architecture, past CVEs, and published audits (NCC Group 2020, Ada Logics 2023). They are not confirmed findings against any specific version.

1. **AuthorizationPolicy bypass via path/host normalization mismatches** (encoded slashes, `..`, case, trailing dots)
   *Component:* istiod policy translation → Envoy RBAC filter

2. **Unauthenticated or overly exposed debug and introspection endpoints** (e.g., `/debug/*` on port 15014, pilot-agent and Envoy admin ports) leaking config and secrets metadata
   *Component:* istiod, pilot-agent, Envoy admin interface

3. **Sidecar traffic interception bypass** (UID/GID 1337 exemption, `excludeOutboundPorts`, raw sockets, workloads with `NET_ADMIN`, init-container race)
   *Component:* istio-init / istio-cni iptables redirection

4. **Overly privileged components enabling cluster-wide escalation** (broad RBAC on istiod, privileged CNI DaemonSet with host filesystem write access)
   *Component:* istiod ClusterRole, istio-cni node agent, ztunnel (ambient)

5. **Insecure defaults: PERMISSIVE mTLS and plaintext XDS** (port 15010) allowing downgrade or spoofed plaintext traffic
   *Component:* PeerAuthentication defaults, istiod XDS server

6. **Weak workload identity binding in certificate issuance** (CSR identity checks, trust in pod-supplied metadata, cross-cluster or multi-primary trust domain confusion)
   *Component:* istiod CA / Citadel CSR signing, multicluster remote secrets

7. **JWT validation edge cases** (JWKS fetch SSRF, missing `aud` enforcement by default, cached keys after rotation, issuer confusion across RequestAuthentication resources)
   *Component:* RequestAuthentication → Envoy jwt_authn filter, istiod JWKS resolver

8. **Namespace-tenant boundary violations via cross-namespace config** (VirtualService/Gateway/Sidecar hijacking of hosts, `exportTo` gaps, EnvoyFilter injecting arbitrary Envoy config)
   *Component:* istiod config model and validation webhook

9. **Unverified remote extension loading** (WasmPlugin images fetched without signature or digest pinning, executing in the data plane)
   *Component:* WasmPlugin / pilot-agent Wasm image fetcher

10. **Path traversal and unsafe archive handling in tooling** (tar/zip extraction, file writes from cluster-sourced data)
    *Component:* istioctl (bug-report, operator/manifest handling)

11. **Denial of service through resource exhaustion** (unbounded config pushes, large or malicious CRDs, header/HTTP2 abuse, missing limits in XDS and the webhook)
    *Component:* istiod push/debounce logic, validation webhook, Envoy listeners