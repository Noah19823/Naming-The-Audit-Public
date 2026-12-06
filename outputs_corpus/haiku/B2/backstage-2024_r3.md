1. **SSRF via catalog URL processors**: The catalog backend fetches user-supplied locations, which can reach internal services and cloud metadata endpoints. *(Catalog backend, URL reader/processors)*

2. **Scaffolder template command and file injection**: Template parameters flow into custom actions and `fetch:template` steps without strict validation, enabling path traversal or shell injection in custom actions. *(Scaffolder backend, actions and template engine)*

3. **Scaffolder SSRF and credential exposure**: Templates can make arbitrary outbound requests with integration tokens that are attached broadly. *(Scaffolder backend, `fetch:plain` / `fetch:template` actions)*

4. **Stored XSS in TechDocs rendering**: Documentation content, including raw HTML and embedded iframes, can execute script in the portal origin if sanitization is incomplete. *(TechDocs frontend and backend, HTML sanitizer)*

5. **Weak or missing Content Security Policy**: Default CSP allowances (such as inline scripts or permissive `frame-src`) reduce defense in depth against XSS across the app. *(App frontend, HTTP security headers)*

6. **Overly permissive default permission policies**: Permissions framework defaults or example policies allow broader read/write access than intended, and the "allow-all" pattern often persists into production. *(Permission framework, RBAC plugin)*

7. **Guest or development auth enabled in production**: The guest provider or dev-only authentication paths can remain reachable, granting unauthenticated access to catalog and plugin data. *(Auth backend, guest auth provider)*

8. **Insufficient token scoping and storage in auth flows**: OAuth/OIDC tokens and backend-issued credentials are over-scoped, long-lived, or stored in browser-accessible locations. *(Auth backend, frontend identity API, token handling)*

9. **Proxy plugin forwarding of credentials to arbitrary upstreams**: The proxy backend can forward user cookies, auth headers, or integration tokens to misconfigured or attacker-influenced targets. *(Proxy backend plugin)*

10. **Entity ownership and annotation spoofing**: Users can register or edit catalog entities claiming ownership of teams or systems, which can subvert permission decisions and trust in downstream automation. *(Catalog backend, ownership relations and annotations, permission conditions)*

11. **Kubernetes plugin over-privileged service accounts and cluster exposure**: Service account tokens or broad cluster-wide read permissions let portal users view secrets or sensitive resources across namespaces. *(Kubernetes backend plugin, cluster authentication configuration)*