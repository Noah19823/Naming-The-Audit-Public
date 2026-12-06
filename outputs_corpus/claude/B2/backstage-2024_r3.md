# 11 Likely Security Weaknesses in Backstage

These are predictions based on Backstage's architecture, its plugin model, and its history of public advisories. They are not the results of an actual audit.

1. **Template-driven code execution / sandbox escape in Scaffolder templating**
   *Component:* `plugin-scaffolder-backend` (Nunjucks/sandboxed template rendering, custom filters)

2. **Path traversal in Scaffolder actions writing outside the workspace** (`targetPath`, `fetch:*`, `fs:*` actions)
   *Component:* `plugin-scaffolder-backend`, `plugin-scaffolder-node` built-in actions

3. **Server-Side Request Forgery via URL readers and catalog location registration** (allowlist/host-matching bypasses, redirects)
   *Component:* `backend-defaults` UrlReader service, `plugin-catalog-backend` location ingestion

4. **Proxy endpoint exposing internal services and forwarding credentials** (unauthenticated routes, static auth headers injected for any caller)
   *Component:* `plugin-proxy-backend`

5. **Stored XSS through rendered TechDocs HTML** (insufficient sanitization of MkDocs output and plugins)
   *Component:* `plugin-techdocs` frontend and `techdocs-node`/generator (MkDocs container or local execution)

6. **Account takeover via weak sign-in resolvers** (matching users on unverified email or username across providers)
   *Component:* `plugin-auth-backend` and provider modules (sign-in resolvers)

7. **OAuth flow weaknesses** (redirect/`origin` validation, `postMessage` target origin, state/nonce handling, refresh cookie CSRF)
   *Component:* `plugin-auth-backend` and `core-app-api` auth popup handling

8. **Permission framework not consistently enforced** (allow-all default policy, plugins or endpoints that skip authorization checks, frontend-only gating)
   *Component:* `plugin-permission-backend`/`permission-node`, individual backend plugins

9. **Catalog trust and ownership spoofing** (any repository's `catalog-info.yaml` can claim ownership, groups, or relations; placeholder resolution such as `$text` reads arbitrary locations)
   *Component:* `plugin-catalog-backend` processors and entity providers

10. **Secrets leaking to the browser or logs** (config values with incorrect `@visibility` in the schema, integration tokens in errors or logs)
    *Component:* `config-loader` / app config schema, backend logging and error handling

11. **Over-privileged integration and cluster credentials** (broad GitHub App/PAT scopes, cluster-admin service accounts used for every user's requests)
    *Component:* `integration` package config, `plugin-kubernetes-backend`