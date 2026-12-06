1. **Guest/dev authentication provider enabled in production:** Authentication (`auth` backend plugin, guest provider). The unauthenticated guest sign-in is easy to leave on, which bypasses identity controls.

2. **Permissive default permission policy (allow-all):** Permission framework (`permission-backend`). Deployments that don't implement a real policy leave catalog, scaffolder, and plugin actions broadly accessible.

3. **Insufficient authorization on plugin REST endpoints:** Third-party and in-house backend plugin routers. Routes that skip `permissions.authorize` checks let authenticated users read or mutate data beyond their role.

4. **Catalog entity visibility leakage through relations and search:** Catalog backend and search index. Entity names, relations, and metadata can be exposed through search or related-entity views even when the viewer lacks read permission on the entity.

5. **Search index not filtered by permissions:** Search backend (`search-backend`, indexers). Indexed documents may return results the user cannot access, unless permission filtering is applied at query time.

6. **Scaffolder template injection (Nunjucks/Handlebars):** Scaffolder templating engine. Untrusted or user-supplied template parameters can be rendered in ways that reach filesystem or helper functions.

7. **Scaffolder custom action command execution:** Scaffolder actions (e.g., `fetch:template`, shell-invoking custom actions). Actions that execute commands or write files from template input risk arbitrary command execution on the backend host.

8. **Path traversal in scaffolder file operations:** Scaffolder `fetch:template` and workspace handling. Relative paths in template `targetPath` or fetched URLs can write outside the intended workspace.

9. **SSRF via scaffolder and catalog URL fetching:** Scaffolder `fetch:plain`/`fetch:template` actions and catalog `UrlReaderProcessor`. Backend fetches of user-supplied URLs can reach internal services and cloud metadata endpoints.

10. **SSRF via the proxy plugin:** Proxy backend plugin (`proxy-backend`). Misconfigured proxy targets or wildcard routing can forward requests to internal hosts, and may attach credentials to them.

11. **Credential forwarding through the proxy to untrusted targets:** Proxy backend and integration tokens. Authorization headers or integration tokens can be sent to hosts that were not intended to receive them.

12. **Integration tokens and secrets stored in app-config and entity annotations:** `app-config.yaml`, catalog YAML, and scaffolder template parameters. Long-lived PATs, GitHub App keys, and cloud credentials are committed or displayed in plaintext.

13. **Secrets exposed in scaffolder logs and task output:** Scaffolder task logging and the frontend task view. Secrets passed as template parameters can be echoed to logs or the UI.

14. **Overprivileged catalog entity providers and integration credentials:** Catalog providers (GitHub, GitLab, Azure DevOps, LDAP). Tokens granted org-wide read or write scope exceed what cataloging needs, which increases the blast radius of a compromise.

15. **Kubernetes plugin cluster credentials with excessive RBAC:** Kubernetes backend plugin. Service account tokens with cluster-admin or broad list/get permissions let portal users or compromised backends read secrets across namespaces.

16. **Kubernetes plugin exposes secrets or sensitive resource data to the UI:** Kubernetes backend and frontend. Resource views can return Secret objects or sensitive annotations without redaction.

17. **Weak or missing token validation for service-to-service calls:** Backend auth service (`/api/auth` service tokens, `auth.externalAccess`). Static or long-lived external access tokens, or weak validation, can allow unauthenticated plugin access.

18. **Session and token storage in browser-accessible storage:** Frontend auth flow (`@backstage/core-app-api`, OAuth helpers). Tokens or identity data in `localStorage` or readable cookies are exposed to any XSS.

19. **Stored and reflected XSS via entity descriptions and markdown:** Catalog UI, TechDocs, and markdown rendering. Insufficient sanitization of user-authored Markdown or HTML in entity metadata allows script injection.

20. **TechDocs rendering of untrusted content and insufficient sanitization:** TechDocs (`techdocs-backend`, `techdocs-node`). Rendering of repo-sourced HTML, scripts, or iframes can execute attacker content in the portal origin.

21. **Missing or weak Content Security Policy and CORS configuration:** Backend and frontend app-level headers. Permissive CORS or the absence of CSP amplifies XSS and cross-origin data access.

22. **OAuth redirect and callback validation weaknesses:** Auth providers and the OAuth proxy flow. Insufficient validation of `redirect`/`returnUrl` parameters can enable open redirects or token leakage.

23. **CSRF exposure on cookie-authenticated backend endpoints:** Auth cookies and POST/mutation routes. Endpoints that rely on ambient cookies without SameSite or token-based CSRF protection can be triggered cross-site.

24. **Dynamic plugin loading from untrusted sources:** Dynamic plugin loader and plugin packages. Loading unsigned or unvetted plugin packages at runtime grants code execution inside the backend.

25. **Sensitive data in backend and audit logs:** Winston logger configuration and request logging. Authorization headers, tokens, or PII are written to logs, and audit coverage for permission decisions is incomplete.

26. **Vulnerable transitive dependencies and unpinned container base images:** Monorepo dependencies, Dockerfiles, and Helm charts. Outdated npm packages and base images with known CVEs are shipped without an automated update process.

27. **Insecure default deployment configuration (baseUrl, TLS, database access):** `app-config.production.yaml`, Helm chart values, and PostgreSQL connectivity. Plaintext internal traffic, overly permissive database roles, and mismatched `baseUrl` settings weaken isolation and enable token or session misuse.