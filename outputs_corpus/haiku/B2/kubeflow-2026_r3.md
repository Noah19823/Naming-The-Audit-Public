1. **Overly broad RBAC for profile owners and contributors**: Profiles/multi-tenancy controller. Namespace admin roles can often create or modify resources beyond their tenant boundary, and some ClusterRoles are wider than needed.

2. **Shared artifact-store credentials across tenants**: Pipelines and MinIO/S3 artifact storage. Shared access keys or secrets let one namespace read or write another tenant's pipeline artifacts.

3. **Weak authentication on internal APIs**: KFP API server, Metadata (MLMD) gRPC services. Internal endpoints may accept requests without strong identity checks, relying on network position alone.

4. **Insufficient isolation of user-supplied pipeline code**: KFP pipeline components and Katib trials. Arbitrary container images run with default or broad service account tokens and permissive pod security settings.

5. **Automatic service account token mounting**: Notebook servers and user workload pods. Tokens are mounted by default, giving every notebook API access it does not need.

6. **Privileged or overly permissive notebook pods**: Notebook controller and Jupyter web app. Options such as root execution, hostPath mounts, or added Linux capabilities enable container escape or host access.

7. **Unvalidated spawner configuration**: Jupyter web app. User-supplied form fields are passed into pod specs with insufficient validation, allowing injection of volumes, env vars, or security context overrides.

8. **Dashboard XSS and framing exposure**: Central Dashboard. Embedding tenant-provided UIs via iframes and weak CSP or frame-ancestors settings enable cross-site scripting and clickjacking against authenticated sessions.

9. **Misconfigured authentication proxy and ext-authz**: Istio AuthService/oauth2-proxy and the ingress gateway. Path-matching gaps, unauthenticated routes, or fail-open behavior let requests reach backends without authentication.

10. **Trust in forgeable identity headers**: `kubeflow-userid` and similar headers. If any path reaches backends without going through the auth proxy (direct pod access, misrouted service), a client can impersonate another user.

11. **Permissive service mesh mTLS**: Istio PeerAuthentication and AuthorizationPolicy. Permissive mode or missing authorization policies allow plaintext and unauthorized service-to-service traffic inside the cluster.

12. **Missing or default-allow network policies**: Namespace and profile manifests. Without deny-by-default policies, tenants can reach each other's services, databases, and model endpoints.

13. **Plaintext or poorly protected secrets**: Kustomize manifests, ConfigMaps, and environment variables. Database passwords, MinIO keys, and OIDC client secrets are stored in insecure locations and may be committed to version control.

14. **Unpinned images and weak supply-chain controls**: Container images and deployment manifests. Floating tags, outdated base images with known CVEs, and missing signature or provenance verification increase the risk of compromised components.