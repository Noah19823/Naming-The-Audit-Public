# 7 Likely Security Weaknesses in a Linkerd Review

These are informed predictions, not confirmed vulnerabilities. They are based on Linkerd's architecture, the classes of issues raised in its public audits (Cure53 2019, Trail of Bits 2022, and the OSTIF/Ada Logics fuzzing work), and common patterns in service-mesh threat models.

1. **Unauthenticated or weakly protected dashboard and Tap access**
   *Component:* linkerd-viz (web dashboard, Tap API)
   The dashboard relies on host-header enforcement and Kubernetes RBAC rather than its own authentication. Misconfiguration, port-forwarding, or DNS rebinding could expose live request metadata or let an attacker trigger Tap.

2. **Overly privileged proxy-init / CNI components**
   *Component:* linkerd-init container (NET_ADMIN/NET_RAW) and linkerd-cni DaemonSet
   These components need elevated capabilities to rewrite iptables. A compromise or iptables misconfiguration could enable traffic interception, or let traffic bypass the mesh, for example via skip-ports or races before the proxy is ready.

3. **Manual and fragile trust-anchor and issuer certificate lifecycle**
   *Component:* linkerd-identity (CA / issuer)
   Long-lived trust anchors, manual rotation, and issuer keys stored as Kubernetes Secrets create a risk of key theft and of expired or unrotated roots. Compromising the issuer allows forging any workload identity.

4. **Identity issuance tied solely to ServiceAccount tokens**
   *Component:* linkerd-identity controller
   Certificates are issued on the strength of the presented ServiceAccount token. Any pod able to mount or steal a token can obtain that identity's mTLS certificate. Token audience, scoping, and replay protections would be scrutinized.

5. **Permissive defaults in authorization policy**
   *Component:* policy controller (Server / AuthorizationPolicy, default `all-unauthenticated`)
   The default inbound policy allows unauthenticated traffic. Unmeshed or opaque ports, and gaps during policy rollout, can silently fall back to plaintext or unrestricted access.

6. **Missing timeouts and resource limits in Go control-plane servers**
   *Component:* control-plane Go services (destination, identity, webhooks, viz APIs)
   HTTP/gRPC servers without read, header, or idle timeouts, plus unbounded watches and caches, enable Slowloris-style or memory-exhaustion DoS against the control plane.

7. **Admission webhook injection and annotation trust**
   *Component:* proxy-injector mutating webhook
   Users with namespace or pod-create rights can set annotations that alter proxy configuration, such as skip ports, debug sidecars, log levels, or opaque ports. This allows weakening of mesh guarantees, and webhook failure modes (failurePolicy) could let pods start unmeshed.

**Honorable mentions:** admin-port (4191) exposure of metrics and debug endpoints, parser and fuzzing findings in the Rust proxy's HTTP/protocol-detection code, and supply-chain issues in CLI install scripts and images.