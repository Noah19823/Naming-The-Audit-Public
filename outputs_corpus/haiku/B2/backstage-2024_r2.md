1. **Guest or default authentication enabled outside development**: Authentication. The guest provider or permissive defaults can let unauthenticated users reach catalog, scaffolder, and plugin APIs.

2. **Permission policy gaps in the permissions framework**: Permissions framework / custom permission policies. Policies often default to allow, skip some plugin endpoints, or fail open on errors, so entity or action authorization can be bypassed.

3. **Scaffolder template injection and unsafe actions**: Scaffolder backend and custom actions. User-supplied template parameters reach shell commands, file paths, or API calls without strict validation, enabling command injection, path traversal, or arbitrary repository writes.

4. **SSRF through URL reader and catalog processors**: Catalog backend, URL reader, and integrations. Catalog locations and scaffolder fetch URLs can reach internal networks, cloud metadata endpoints, or internal services if no allowlist is enforced.

5. **Stored XSS via TechDocs and Markdown rendering**: TechDocs and frontend markdown components. Untrusted documentation content or entity descriptions rendered without adequate sanitization can execute scripts in other users' sessions.

6. **Open or over-permissive proxy plugin**: Proxy backend plugin. Misconfigured proxy endpoints can forward requests to arbitrary hosts and attach stored credentials or auth headers, leaking tokens to unintended destinations.

7. **Integration credentials exposed in configuration and logs**: App-config, integrations (GitHub, GitLab, Azure DevOps, cloud providers). Tokens stored in plain-text config, echoed in error messages, or logged during catalog ingestion can be exposed to users with read access.

8. **Overly broad Kubernetes service account and cluster access**: Kubernetes plugin. The backend service account often has cluster-wide read (sometimes secrets access), and the plugin can expose resource data to users beyond their entity ownership.

9. **Weak backend-to-backend and external service token handling**: Backend auth (service-to-service tokens, external access tokens). Static shared secrets, long-lived tokens, missing audience or scope checks, or weak validation of tokens from plugins can allow lateral movement between plugins.

10. **Session and OAuth flow weaknesses in auth providers**: Authentication providers (OAuth/OIDC, SAML) and cookie handling. Open redirects in login callbacks, missing state or PKCE validation, insufficient cookie flags, and CSRF on refresh or logout endpoints are common findings.

11. **Vulnerable third-party dependencies and plugin supply chain risk**: Dependencies and community or internal plugins. Outdated npm packages, unvetted community plugins with broad backend access, and lack of integrity checks widen the attack surface.