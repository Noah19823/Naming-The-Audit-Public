# 27 Likely Security Weaknesses in a Backstage Security Review

1. **Template expression sandbox escape** (Nunjucks/secure-template evaluation leading to RCE). *Component:* `scaffolder-backend`
2. **Path traversal / symlink following in file actions** (`fetch:template`, `fs:rename`, `fs:delete` writing outside the workspace). *Component:* `scaffolder-backend` built-in actions
3. **Command / argument injection in shell- or git-invoking actions** (publish, `fetch:cookiecutter`, custom exec). *Component:* `scaffolder-backend` / scaffolder modules
4. **Secrets and tokens leaked in task logs, parameters or event streams.** *Component:* `scaffolder-backend` task store
5. **Insufficient authorization on scaffolder task listing, reading and cancellation.** *Component:* `scaffolder-backend` API
6. **Arbitrary code execution during docs build** via a malicious `mkdocs.yml` (plugins, hooks, local builds without Docker). *Component:* `techdocs-node` generator
7. **Path traversal in TechDocs static file serving / publisher object keys.** *Component:* `techdocs-backend` publishers (local, S3, GCS, Azure)
8. **Stored XSS in rendered TechDocs HTML** (DOMPurify configuration or bypass, iframes, injected scripts). *Component:* `techdocs` frontend plugin
9. **SSRF via user-registered catalog locations and URL fetching.** *Component:* `catalog-backend` / `UrlReader`
10. **Integration host allowlist bypass** (lax host matching, redirects, credential sent to the wrong host). *Component:* `integration` / `backend-defaults` UrlReaders
11. **SSRF and credential forwarding through configured proxy routes** (path manipulation, header pass-through). *Component:* `proxy-backend`
12. **Proxy endpoints reachable without user authentication** (permissive defaults, `allowedHeaders` misuse). *Component:* `proxy-backend`
13. **Open redirect in the OAuth start/handler flow** (unvalidated `redirectUrl`/origin/env parameters). *Component:* `auth-backend`
14. **Weak `postMessage` origin validation in the auth popup flow.** *Component:* `auth-backend` / `core-app-api` OAuth helpers
15. **OAuth state/nonce weaknesses enabling login CSRF.** *Component:* `auth-backend` providers
16. **Account takeover via permissive sign-in resolvers** (email-local-part matching, unverified emails, guest provider left enabled). *Component:* `auth-backend` sign-in resolvers
17. **Token signing key management weaknesses** (keys stored in DB, rotation, long-lived refresh cookies, cookie flags). *Component:* `auth-backend` token issuer
18. **Weak service-to-service authentication** (static shared secrets, legacy auth disabled or permissive defaults). *Component:* `backend-defaults` auth/httpAuth services
19. **Permission framework not enforced consistently across endpoints** (missing checks, conditional decisions not applied). *Component:* `permission-backend` / plugin routers (catalog, scaffolder)
20. **Search results leaking entities or docs the user is not authorized to see.** *Component:* `search-backend` / collators
21. **Stored XSS via entity metadata** (`javascript:` links, annotations, markdown descriptions). *Component:* `catalog` / `catalog-react` frontend
22. **Entity ownership spoofing / catalog poisoning** (any registered repo can claim names, owners or namespaces; conflicting entity takeover). *Component:* `catalog-backend` processors and ingestion
23. **Resource exhaustion from YAML/JSON parsing** (alias bombs, huge files, deep nesting). *Component:* `catalog-backend` / `UrlReader` parsing
24. **Exposure of cluster credentials and over-privileged service accounts through the Kubernetes proxy.** *Component:* `kubernetes-backend`
25. **Backend secrets exposed to the browser via config `@visibility` misconfiguration or schema gaps.** *Component:* `config-loader` / `app-backend` config injection
26. **Missing rate limiting and request size limits** (DoS against catalog, search and auth APIs). *Component:* `backend-defaults` rootHttpRouter
27. **Weak default security headers / CSP** (`unsafe-inline`/`unsafe-eval`, permissive CORS, framing). *Component:* `app-backend` / helmet and CORS configuration