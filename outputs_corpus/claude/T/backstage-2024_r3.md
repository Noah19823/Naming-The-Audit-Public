**Caveat:** These are best guesses, not verified findings from the X41 D-Sec report. Please confirm them against the actual audit PDF.

1. **Path traversal via symlinks bypassing safe-path checks.** Component: `@backstage/backend-plugin-api` / `backend-common` (`resolveSafeChildPath`)
2. **Arbitrary file read/write outside the workspace in Scaffolder actions.** Component: `@backstage/plugin-scaffolder-backend` (`fetch:*` actions, archive extraction)
3. **Secrets exposed in Scaffolder task logs.** Component: `@backstage/plugin-scaffolder-backend`
4. **Template sandbox escape / injection in Nunjucks rendering.** Component: Scaffolder `SecureTemplater` (`@backstage/plugin-scaffolder-node`)
5. **Cross-site scripting in rendered TechDocs content.** Component: `@backstage/plugin-techdocs` (HTML sanitization)
6. **Code execution via untrusted MkDocs configuration during local generation.** Component: `@backstage/plugin-techdocs-node` (generator)
7. **Insufficient redirect/origin validation in OAuth flows.** Component: `@backstage/plugin-auth-backend`
8. **Weak token validation (algorithm, expiry, or audience handling).** Component: Backend auth service / `@backstage/plugin-auth-node`
9. **Missing permission checks on catalog mutations or location registration.** Component: `@backstage/plugin-catalog-backend` / permission framework
10. **Server-side request forgery via user-supplied URLs.** Component: `UrlReader` / catalog locations / `@backstage/plugin-proxy-backend`
11. **Missing security headers / CSP and verbose error disclosure.** Component: `@backstage/backend-app-api` (HTTP/router layer)