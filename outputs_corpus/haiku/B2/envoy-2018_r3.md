1. **Request smuggling via HTTP/1.1 parsing discrepancies:** Ambiguous handling of `Content-Length`, `Transfer-Encoding`, and malformed headers can let Envoy and an upstream server disagree on message boundaries. *Component: HTTP/1.1 codec and HTTP connection manager.*

2. **Resource exhaustion through HTTP/2 control frames:** Flood patterns such as excessive CONTINUATION frames, SETTINGS or PING floods, and rapid stream resets can consume CPU and memory faster than limits trigger. *Component: HTTP/2 codec (nghttp2 integration) and its flood and overload protections.*

3. **Route and RBAC bypass through path normalization differences:** Inconsistent handling of percent-encoding, dot segments, slash merging, and case sensitivity can make authorization rules match a different path than the one routed upstream. *Component: router, route matching, and RBAC/ext_authz filters.*

4. **Insufficient trust validation of xDS control-plane updates:** Configuration pushed over xDS may be applied without sufficient semantic validation, and a compromised or misconfigured management server can impose unsafe routes, clusters, or secrets. *Component: xDS/ADS client and config subscription logic.*

5. **Admin interface exposure and mutating endpoints:** Privileged admin endpoints (config dump, runtime modification, shutdown, and heap or profiling endpoints) may leak secrets or allow state changes if the listener is reachable beyond localhost or lacks authentication. *Component: admin server and its endpoint handlers.*

6. **Extension sandbox and resource-limit weaknesses (Wasm/Lua):** Filters running untrusted or third-party code may lack sufficient CPU, memory, or host-call restrictions, enabling denial of service or access to data beyond their intended scope. *Component: Wasm runtime integration and Lua filter.*

7. **Sensitive data leakage through logs, stats, and tracing:** Access logs, debug logs, and tracing spans can capture authorization headers, cookies, tokens, or request bodies without redaction, and stats labels can expose high-cardinality or sensitive values. *Component: access logging, stats sinks, and tracing integration.*

8. **Buffer accounting and filter lifecycle races:** Asynchronous filter callbacks, watermark-based flow control, and connection teardown can interleave in ways that cause use-after-free conditions, unbounded buffering, or incorrect backpressure. *Component: filter manager, buffer abstractions, and async filter callback handling.*