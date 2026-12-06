1. **Request smuggling via HTTP/1 parsing discrepancies.** Component: HTTP/1.1 codec (llhttp/http-parser integration) and downstream/upstream header handling. Differences in how Envoy and backends interpret ambiguous `Content-Length`/`Transfer-Encoding` headers or malformed framing.

2. **HTTP/2 resource exhaustion (rapid reset and CONTINUATION-style floods).** Component: HTTP/2 codec (nghttp2 integration) and connection/stream limit enforcement. Attackers can cause excessive CPU or memory use with cheap frames, as seen in past advisories.

3. **Path normalization and routing bypass.** Component: Router and route matching, including `merge_slashes`, percent-decoding, and `normalize_path` settings. Inconsistent normalization between Envoy and upstream services can let requests evade route-level authorization.

4. **Unsafe defaults in the admin interface.** Component: Admin API (`/config_dump`, `/quitquitquit`, `/logging`, and similar endpoints). Sensitive configuration and state can be exposed, or mutating endpoints reachable, if the admin listener is bound too broadly or lacks authentication.

5. **Insufficient validation of xDS control-plane input.** Component: xDS client (CDS/LDS/RDS/EDS/SDS) and config validation. Malformed or malicious configuration from a compromised or misconfigured management server can cause crashes, memory growth, or unintended routing and TLS changes.

6. **TLS configuration and certificate validation gaps.** Component: Transport socket and TLS context configuration (BoringSSL integration), including SAN/SPIFFE verification, cipher and protocol defaults, and SDS certificate rotation. Weak or permissive settings can allow downgrade or impersonation in mTLS deployments.

7. **Header and metadata trust boundary issues.** Component: Header sanitization, `x-envoy-*` internal headers, and filters that trust `X-Forwarded-*` or client-supplied identity. Clients may spoof internal headers or identity claims that downstream authorization relies on.

8. **Memory safety and parsing risks in extension points.** Component: Lua filter, Wasm runtime extensions, and ext_proc/ext_authz integrations. Untrusted request data crossing into extension code can trigger memory errors, sandbox escapes, or fail-open behavior when extensions time out or error.