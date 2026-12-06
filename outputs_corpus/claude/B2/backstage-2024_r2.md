# 11 Likely Security Weaknesses in a Backstage Security Review

These are informed predictions, not findings from any specific published audit. They draw on Backstage's architecture, its documented threat model, and classes of issues that have appeared in its advisories and CVEs.

1. **Template sandbox escape leading to remote code execution**
   *Component:* Scaffolder backend (Nunjucks template rendering and the `fetch:template` action). Untrusted template content can break out of the isolation layer, as with the earlier vm2-based sandbox issues.

2. **Path traversal and symlink following in workspace file operations**
   *Component:* Scaffolder actions (`fetch:plain`, `fetch:template`, `fs:*`). Crafted paths or symlinks in fetched repos can read or write outside the task workspace.

3. **Server-side request forgery via location registration and URL readers**
   *Component:* Catalog backend and the `UrlReader` and integrations layer. User-registered URLs can make the backend fetch internal endpoints or cloud metadata services.

4. **Stored cross-site scripting in rendered documentation**
   *Component:* TechDocs (frontend rendering of MkDocs-generated HTML, and its sanitizer configuration).

5. **Code execution during docs generation from untrusted repos**
   *Component:* TechDocs backend and generator. Local MkDocs builds with arbitrary plugins or config from `mkdocs.yml` can execute code.

6. **Credential and header forwarding to upstream targets**
   *Component:* Proxy backend plugin. Overly permissive proxy endpoints can expose injected secrets or tokens to any authenticated user, or forward the user's Backstage token to third parties.

7. **Authorization gaps because the permission framework is opt-in and inconsistently enforced**
   *Component:* Permission framework, catalog, and search. Some endpoints, the search index, or plugin routes may return entities the user should not see.

8. **Weak default service-to-service and backend authentication**
   *Component:* Backend system and auth (service tokens, unauthenticated plugin routes, the guest provider enabled outside development).

9. **OAuth flow weaknesses: open redirects, `postMessage` origin validation, state handling**
   *Component:* Auth backend and frontend auth popup flow.

10. **Exposure of secrets through configuration visibility**
    *Component:* Config loader (`@visibility frontend` misuse, config schema gaps, and secrets bundled into the frontend app).

11. **Over-privileged cluster and integration credentials reachable through plugins**
    *Component:* Kubernetes backend plugin, plus the shared GitHub and GitLab integration tokens used by the scaffolder and catalog. Excessive scope enables lateral movement.