# 8 Likely Security Weaknesses in an Envoy Review

1. **HTTP/2 and HTTP/3 resource exhaustion (stream/frame flooding, e.g., rapid reset, CONTINUATION floods)**
   *Component:* HTTP/2 codec (oghttp2/nghttp2 integration) and QUIC/HTTP/3 codec (QUICHE)

2. **Path normalization and URL-parsing inconsistencies enabling route or RBAC bypass (encoded slashes, `..` segments, case differences)**
   *Component:* HTTP Connection Manager path normalization, router, and RBAC filter

3. **Header-handling flaws (request smuggling via conflicting Content-Length/Transfer-Encoding, duplicate or invalid headers, trust in spoofable `x-forwarded-for` and `x-envoy-*` headers)**
   *Component:* HTTP/1.1 codec (Balsa/http-parser) and header validation in the Connection Manager

4. **Unauthenticated, overly powerful admin interface (config dump exposing secrets, `/quitquitquit`, runtime modification) when bound to non-loopback addresses**
   *Component:* Admin server (`source/server/admin`)

5. **Fail-open or inconsistent behavior in external authorization when the auth service times out or errors (`failure_mode_allow`, partial body buffering)**
   *Component:* ext_authz filter (HTTP and network)

6. **Memory and CPU exhaustion from unbounded buffering, decompression bombs, or regex evaluation without sufficient default limits**
   *Component:* Buffer management, watermarks, and overload manager; decompressor filter; regex matcher (RE2 program-size limits)

7. **Insufficiently strict or insecure-by-default TLS settings (missing SAN or certificate validation on upstream clusters, permissive cipher/version defaults, SNI/route mismatch)**
   *Component:* TLS transport socket and certificate validator (`extensions/transport_sockets/tls`)

8. **Excessive trust in the control plane and extension code (unvalidated xDS configuration causing crashes or policy changes; memory-unsafe or crash-prone Lua/Wasm extensions)**
   *Component:* xDS subscription and config ingestion; Lua filter and Wasm runtime extensions