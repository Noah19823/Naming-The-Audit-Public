# 27 Likely Security Weaknesses in a Backstage Review

These are anticipated findings based on Backstage's architecture and its class of past CVEs. They are not quotes from any specific audit report.

1. **Server-side template injection / sandbox escape in template rendering.** Component: Scaffolder backend (Nunjucks/isolated-vm template evaluation)
2. **Path traversal in scaffolder actions writing outside the workspace.** Component: Scaffolder backend (`fetch:template`, `fs:*` actions)
3. **Symlink following during template fetch or archive extraction.** Component: Scaffolder backend / backend-common URL readers
4. **Server-side request forgery (SSRF) via user-registered catalog locations.** Component: Catalog backend (location registration, UrlReader)
5. **SSRF and credential leakage via integration URL readers sending tokens to attacker-controlled hosts.** Component: `@backstage/integration` / UrlReaders
6. **Stored XSS through unsanitized TechDocs HTML.** Component: TechDocs (frontend addons, DOMPurify configuration)
7. **Arbitrary code execution during docs generation via MkDocs plugins or config.** Component: TechDocs backend / techdocs-cli (local generator)
8. **Overly permissive proxy endpoints exposing upstream credentials to any authenticated user.** Component: Proxy backend plugin
9. **Open redirect in OAuth sign-in/callback flow.** Component: Auth backend (OAuth providers, `redirect`/`env` handling)
10. **Weak or misconfigured sign-in resolvers allowing identity spoofing (e.g., email-local-part matching).** Component: Auth backend (sign-in resolvers)
11. **Unauthenticated or guest access enabled in production by default/misconfiguration.** Component: Auth backend (guest provider) / app config
12. **Permission framework defaults to allow, leaving plugins without authorization checks.** Component: Permission framework / plugin integration
13. **Inconsistent permission enforcement across catalog read, refresh, and delete endpoints.** Component: Catalog backend REST API
14. **Shared static secret or weak key management for service-to-service auth.** Component: Backend auth (backend-to-backend tokens, `backend.auth.keys`)
15. **Insufficient JWT validation and long-lived user identity tokens without revocation.** Component: Auth backend token issuer / identity API
16. **Signing key storage and rotation weaknesses (keys stored in DB, no rotation policy).** Component: Auth backend key store
17. **Secrets exposed to the frontend via misconfigured `@visibility frontend` config.** Component: Config loader / app-backend config injection
18. **Kubernetes plugin exposing cluster service account privileges to all users.** Component: Kubernetes backend plugin
19. **Entity data injection allowing spoofed ownership/relations via crafted YAML.** Component: Catalog processors / entity validation
20. **YAML/large-payload denial of service (billion laughs, huge files, deep nesting).** Component: Catalog backend processing / UrlReader
21. **Missing rate limiting on expensive endpoints (search, scaffolder, catalog refresh).** Component: Backend HTTP router / search backend
22. **Lack of plugin isolation: third-party plugins run with full backend privileges and DB access.** Component: Backend system / plugin architecture
23. **CSRF exposure on cookie-authenticated endpoints.** Component: Auth backend (refresh cookies) / app-backend
24. **Permissive CORS configuration in example and default setups.** Component: Backend HTTP config (`backend.cors`)
25. **Verbose error responses leaking stack traces, internal URLs, or tokens.** Component: Backend error handler / scaffolder task logs
26. **Secrets visible in scaffolder task logs and stored task parameters.** Component: Scaffolder backend (task log/event storage)
27. **Supply chain risk from a large npm dependency tree and unpinned plugin packages.** Component: Monorepo build / plugin ecosystem