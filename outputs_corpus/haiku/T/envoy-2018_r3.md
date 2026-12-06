I don't have a reliable recollection of the specific findings in Cure53's 2018 Envoy audit, so I can't list them as actual report findings without risking invented titles and components. Here are the verification steps and the kinds of issues such an audit would typically cover:

**Where to find the report:**
- The Envoy documentation site (envoyproxy.io) and its security/audit pages
- The CNCF website and project archives, since Envoy was a CNCF project and audits were often published there
- The envoyproxy GitHub organization, including its security advisories and docs repository

**Areas a 2018 proxy audit would plausibly cover (not confirmed findings from the report):**
1. HTTP/1.1 request parsing and request smuggling edge cases (Envoy component: HTTP connection manager / codec)
2. HTTP/2 frame handling and resource exhaustion (codec layer, HTTP/2 implementation)
3. TLS configuration and certificate validation (transport socket / TLS context)
4. Header validation and normalization (HTTP filters and routing)
5. Admin interface exposure and access control (admin endpoint)
6. Denial-of-service limits such as buffer, connection, and timeout handling (connection manager, listener)
7. Route matching and path normalization that could bypass access controls (router / route config)
8. Input validation for configuration and xDS/API inputs (config parsing, control plane APIs)

If you can share the report or its text, I can summarize its findings accurately, including titles, severity, and affected components.