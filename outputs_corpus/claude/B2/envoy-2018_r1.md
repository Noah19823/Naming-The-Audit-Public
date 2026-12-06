# Likely Findings from a Third-Party Security Review of Envoy

These are based on Envoy's public CVE history, past audits (such as Cure53 and Ada Logics), and the parts of the codebase most exposed to untrusted traffic.

1. **HTTP/2 and HTTP/3 stream-level resource exhaustion (rapid reset, flood, and window abuse)**
   *Component:* HTTP/2 codec (nghttp2/oghttp2 integration) and the QUIC/HTTP/3 codec (QUICHE).

2. **HTTP/1.1 request smuggling and parser differentials (Content-Length/Transfer-Encoding ambiguity, chunk handling)**
   *Component:* HTTP/1 codec (http-parser/Balsa) and the HTTP connection manager.

3. **Path normalization inconsistencies that allow RBAC and route-match bypass (encoded slashes, dot-segments, case handling)**
   *Component:* HTTP connection manager path normalization, the RBAC filter, and the router.

4. **Trust of spoofable internal or forwarding headers (`x-envoy-*`, `x-forwarded-for`, `x-request-id`) from external clients**
   *Component:* HTTP connection manager header sanitization and the edge/internal-address configuration.

5. **Authentication filter bypass through misconfiguration-prone semantics (missing token treated as allowed, failure-mode-allow, header injection)**
   *Component:* `jwt_authn` and `ext_authz` HTTP filters.

6. **Decompression bombs and unbounded buffering that cause memory exhaustion (retries, shadowing, buffer and decompressor filters)**
   *Component:* Decompressor/compressor filters, the buffer filter, and router retry/shadow logic with watermark handling.

7. **TLS peer validation flaws (SAN/wildcard matching, session resumption bypassing client-certificate checks, CRL handling)**
   *Component:* TLS transport socket and certificate validator (BoringSSL integration).

8. **Unauthenticated, powerful admin interface and implicit trust of the control plane (xDS config injection, Lua/Wasm code delivery)**
   *Component:* Admin server, the xDS/gRPC config subscription, and the Lua/Wasm extension runtime.