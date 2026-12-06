1. **Server-side request forgery via catalog URL processors**: Catalog backend (location/URL processors)
2. **SSRF through the proxy plugin's upstream forwarding**: Proxy backend plugin
3. **Credential forwarding to unintended hosts via proxy**: Proxy backend plugin
4. **Weak or missing host/path allowlisting for proxied requests**: Proxy backend plugin
5. **Template injection in scaffolder templating engine**: Scaffolder backend (Nunjucks rendering)
6. **Arbitrary command or file operations via custom scaffolder actions**: Scaffolder backend (actions framework)
7. **Secrets leaked into scaffolder task logs and outputs**: Scaffolder backend (task logging and output)
8. **Path traversal in template skeleton fetching and file writes**: Scaffolder backend (fetch:template action)
9. **Stored XSS via unsanitized Markdown or HTML in entity descriptions**: Frontend (catalog and software templates UI)
10. **Insufficient sanitization of TechDocs rendered content**: TechDocs frontend and backend
11. **Cross-site scripting through plugin-provided custom cards and components**: Frontend plugin extension points
12. **Overly permissive Content Security Policy defaults**: App frontend and backend HTTP headers
13. **Insecure default CORS configuration**: Backend HTTP server (app-config `backend.cors`)
14. **Session token exposure in browser storage or cookies**: Auth backend and frontend session handling
15. **OAuth state, nonce, or redirect URI validation weaknesses**: Auth providers (OAuth/OIDC flows)
16. **Open redirect in authentication callback handling**: Auth backend (provider callback routes)
17. **Weak or unbound service-to-service token validation**: Backend auth service (external and internal token handling)
18. **Permission checks missing or inconsistent across plugin routes**: Permissions framework (plugin API routes)
19. **Permission filtering bypass in search results and aggregations**: Search backend and permission integration
20. **Authorization gaps in catalog entity mutation and ownership changes**: Catalog backend (entity write API and ownership model)
21. **Excessive privileges in Kubernetes plugin service accounts**: Kubernetes backend plugin (cluster credentials)
22. **Kubernetes cluster credentials and tokens exposed through configuration or responses**: Kubernetes backend plugin and app-config
23. **Long-lived integration tokens stored in plaintext configuration**: Integrations config (GitHub, GitLab, Azure DevOps, Bitbucket)
24. **Insufficient audit logging for security-relevant actions**: Backend logging and audit trail across plugins
25. **Lack of rate limiting on authentication and resource-intensive endpoints**: Backend HTTP server and auth routes
26. **Unsafe dynamic plugin loading and unverified plugin artifacts**: Dynamic plugin loader and supply chain
27. **Vulnerable transitive npm dependencies and outdated base images**: Monorepo dependencies and container build (Dockerfile)