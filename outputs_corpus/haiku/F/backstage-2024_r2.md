I can't reliably recall the specific findings in a 7ASecurity audit of Backstage from 2023. I'm also not certain of the report's contents, so I won't present specific titles as if they came from it.

Instead, here are 11 security-sensitive areas of Backstage that auditors commonly examine. These are **not confirmed report findings**:

1. **SSRF via catalog URL processing**: Catalog location and URL readers fetching remote entity definitions. *Component: catalog backend, URL reader.*
2. **Open proxy abuse**: Misconfigured proxy routes that could forward requests with injected credentials to internal or third-party services. *Component: proxy backend plugin.*
3. **Stored XSS in TechDocs**: Untrusted documentation content rendered in the portal origin. *Component: TechDocs plugin and sanitizer.*
4. **Scaffolder template injection**: Untrusted template input evaluated in templating or executed as actions. *Component: scaffolder backend, Nunjucks templating.*
5. **Authorization gaps in permission checks**: Endpoints or plugin routes that don't consistently enforce the permission framework. *Component: permission backend, plugin route handlers.*
6. **OAuth/session weaknesses**: Token handling, state validation, or session cookie configuration issues in auth providers. *Component: auth backend, provider modules.*
7. **Credential exposure in configuration**: Secrets leaking through app-config, API responses, or frontend bundles. *Component: config loader, frontend config API.*
8. **Overly broad integration token scopes**: SCM or cloud integration tokens with more permissions than required. *Component: integration backend (GitHub, GitLab, Azure DevOps).*
9. **Content Security Policy gaps**: Permissive CSP directives that weaken XSS defenses in the frontend app. *Component: app frontend, backend CSP headers.*
10. **Insufficient input validation on entity metadata**: Malformed or oversized catalog entity fields causing injection or denial of service. *Component: catalog processors and validators.*
11. **Information disclosure in error responses**: Stack traces or internal details returned to clients on failure. *Component: backend error handling middleware.*

To get the actual findings, check the report directly: Backstage's security documentation, the CNCF or Spotify published audit materials, or 7ASecurity's website, which publishes its audit reports.