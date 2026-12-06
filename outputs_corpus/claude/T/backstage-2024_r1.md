*These are best guesses, not verified recall of the X41 D-Sec report. Check the published report before relying on any item.*

1. **Sandbox escape leading to code execution in template rendering**: Scaffolder backend
2. **Path traversal in file-handling template actions**: Scaffolder backend (fs/fetch actions)
3. **Server-side request forgery (SSRF) via entity location URLs**: Catalog backend / UrlReader
4. **Stored cross-site scripting (XSS) in rendered documentation**: TechDocs frontend
5. **Path traversal in documentation file serving**: TechDocs backend (local publisher)
6. **Open redirect in OAuth flow**: Auth backend
7. **Missing or weak CSRF/state validation in authentication**: Auth backend
8. **Authorization bypass due to incomplete permission checks**: Permission framework / Catalog backend
9. **Credential or header leakage through proxy configuration**: Proxy backend
10. **Exposure of sensitive cluster data or service account tokens**: Kubernetes plugin backend
11. **Denial of service via unbounded input (large payloads / ReDoS)**: Catalog processing / backend API input handling