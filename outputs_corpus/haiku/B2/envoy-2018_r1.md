1. **HTTP/1.x request smuggling via parser discrepancies**: Inconsistent handling of Content-Length, Transfer-Encoding, and malformed headers between Envoy and upstreams can enable desync. *Component: HTTP/1 codec (`source/common/http/http1/`)*

2. **HTTP/2 resource exhaustion (control-frame floods)**: Attackers can abuse SETTINGS, PING, RST_STREAM, CONTINUATION, or empty-frame patterns to consume CPU and memory. *Component: HTTP/2 codec (nghttp2 integration, `source/common/http/http2/`)*

3. **Unbounded or weakly bounded buffering**: Gaps in per-stream and per-connection buffer limits, or in how backpressure propagates, allow memory growth under slow-read or large-body conditions. *Component: Buffer and watermark handling (`source/common/buffer/`, connection and stream managers)*

4. **Authorization bypass through path and header normalization**: Differences between how RBAC, ext_authz, or route matching normalize paths, encodings, and headers versus how backends interpret them can let requests evade policy. *Component: RBAC filter, route matching, path normalization (`source/extensions/filters/http/rbac/`, `source/common/router/`)*

5. **Unauthenticated or overly privileged admin interface**: The admin endpoint can expose configuration, stats, and mutating operations (such as draining, logging changes, or heap profiling), and its default exposure and access controls are a frequent review finding. *Component: Admin server (`source/server/admin/`)*

6. **Weak trust model for xDS control plane communication**: Deployments that skip mTLS or validation of the management server allow config injection, and the trust boundary is often under-documented. *Component: xDS/config subscription (`source/common/config/`, grpc mux)*

7. **Memory-safety defects in C++ parsing and filter code**: Use-after-free, out-of-bounds access, and integer overflow in complex filters and codecs remain the highest-severity risk category for a C++ codebase of this size. *Component: Core network and HTTP code, extensions such as the Lua and WASM filters and the JWT filter*

8. **Sensitive data exposure in logs and telemetry**: Access logs and tracing can capture authorization headers, cookies, tokens, or query-string secrets unless operators configure redaction, and defaults may not redact them. *Component: Access logging and tracing (`source/extensions/access_loggers/`, `source/extensions/tracers/`)*