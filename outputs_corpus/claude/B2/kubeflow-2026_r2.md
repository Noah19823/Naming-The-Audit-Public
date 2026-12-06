These are my best-guess predictions, not quotes from an actual audit report.

1. **Spoofable `kubeflow-userid` identity header trusted by backends.** Component: Istio/authservice integration (KFP API server, Central Dashboard, web apps)
2. **Missing or inconsistent multi-tenant authorization checks on runs and experiments.** Component: Kubeflow Pipelines API server
3. **Shared or default object-store credentials enabling cross-tenant artifact access.** Component: KFP artifact store (MinIO)
4. **Unauthenticated metadata gRPC service reachable from any namespace.** Component: ML Metadata (MLMD) server
5. **SSRF and path traversal via the artifact-preview proxy.** Component: KFP UI frontend server
6. **Arbitrary code execution through user-supplied visualization code.** Component: KFP visualization server
7. **Over-privileged cluster-wide controller service accounts.** Component: Profile, Notebook, Katib, Training Operator, and KServe controllers
8. **Overly broad default RBAC for user namespaces (`default-editor`).** Component: Profiles controller
9. **Users can launch privileged or root pods (no Pod Security enforcement).** Component: Notebook controller, Jupyter web app, PodDefaults, Katib trial templates
10. **Privilege escalation via contributor-management authorization flaws.** Component: KFAM (Access Management API)
11. **Insecure default credentials and session configuration (static Dex user, default OIDC secrets).** Component: Dex, oauth2-proxy/authservice, deployment manifests
12. **No default NetworkPolicies, so internal services are reachable from user workloads.** Component: Platform manifests / Istio configuration
13. **Secrets leaked in pipeline parameters, logs, and workflow specs.** Component: KFP / Argo Workflows backend
14. **Web app hardening gaps (CSRF, XSS, missing security headers, permissive CORS).** Component: Central Dashboard, CRUD web apps, KFP UI