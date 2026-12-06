1. **Default static credentials for the bundled artifact store** (MinIO in standalone KFP manifests): well-known default keys can expose pipeline artifacts. *Component: Kubeflow Pipelines / MinIO*

2. **Weak or shared artifact-store isolation across tenants**: a single object store with broad access lets one profile read another's artifacts and models. *Component: Pipelines artifact storage, Profiles*

3. **Missing or inconsistent authorization on KFP API endpoints**: some API paths validate identity but not namespace-scoped permissions, enabling cross-tenant reads or writes of runs, experiments, and pipelines. *Component: Pipelines API server*

4. **Arbitrary code execution by design in user-supplied workloads without tenant-level hardening**: pipeline steps, notebooks, and Katib trials run user-defined containers and commands with few default restrictions (privilege, host mounts, service account token use). *Component: Pipelines (Argo executor), Notebooks, Katib*

5. **Overly permissive pod specs accepted by the Notebook controller and web app**: users can set arbitrary volumes, host paths, security contexts, or images through the UI or YAML, bypassing intended guardrails. *Component: Notebook Controller, Jupyter Web App*

6. **Broad aggregated ClusterRoles and privilege escalation paths**: `kubeflow-admin`/`edit` roles and Profile ownership can be abused to grant wider permissions than intended, including modifying RoleBindings or secrets within namespaces. *Component: Profiles Controller, RBAC manifests*

7. **Trust of identity headers behind the auth proxy**: backend services rely on user identity headers injected by AuthService/oauth2-proxy, and misconfigured routing or direct in-cluster access can allow header spoofing. *Component: Central Dashboard, AuthService, Istio ingress*

8. **Missing NetworkPolicies and permissive service-to-service traffic**: default-allow east-west traffic lets compromised workloads reach metadata, pipeline, and model-serving services in other namespaces; Istio mTLS may be in permissive mode. *Component: Cluster networking, Istio configuration*

9. **Insecure defaults in authentication (Dex/OIDC)**: static or default user credentials, weak session/cookie settings, and unvalidated redirect URIs increase account takeover risk. *Component: Dex, Central Dashboard, OIDC integration*

10. **Cross-site scripting and open redirect in the Central Dashboard and web apps**: unsanitized rendering of pipeline names, run metadata, or URL parameters allows script injection in authenticated sessions. *Component: Central Dashboard, Jupyter Web App, Pipelines UI*

11. **Unsafe model serving inputs and custom containers in KServe**: user-provided serving images and transformer/explainer components run with broad permissions, and inference endpoints may lack authentication or rate limits. *Component: KServe*

12. **Sensitive data leakage through pipeline parameters and logs**: secrets passed as parameters, environment variables, or artifacts are stored in plaintext in MLMD, the database, or the UI, and appear in run logs. *Component: Pipelines, Metadata store (MLMD), logging*

13. **Unpinned images, runtime dependency installation, and weak supply-chain controls**: components use `latest` tags or `pip install` at runtime without hash pinning, and release artifacts lack consistent signing or provenance verification. *Component: Build/release pipeline, component images, manifests*

14. **Outdated or vulnerable third-party dependencies**: bundled versions of Go modules, Python packages, JavaScript libraries, Argo, Istio, and MinIO may carry known CVEs with no automated patching path in the distribution. *Component: Multiple (Pipelines, Dashboard, Argo, Istio, MinIO)*