1. **Over-privileged provider service accounts**: Provider pods often run with broad cloud and cluster permissions, so compromising one provider exposes every resource it manages. *Component: Provider controllers and their Deployments/RBAC.*

2. **Long-lived cloud credentials in ProviderConfig secrets**: Static credentials are stored as Kubernetes Secrets with weak rotation guidance and broad read access. *Component: ProviderConfig and credential secret handling.*

3. **Privilege escalation through Compositions**: Users who can create Composite Resources can cause Crossplane's service account to create resources or RBAC objects they could not create directly. *Component: Composition reconciler and XR/Claim engine.*

4. **Excessive permissions in aggregated ClusterRoles**: The `crossplane:aggregate-to-*` roles and the RBAC manager's automatic grants can give tenants more access than intended. *Component: RBAC manager and aggregated ClusterRoles.*

5. **Weak verification of Provider and Configuration package signatures**: Package authenticity and provenance checks are optional or incomplete, enabling supply-chain substitution. *Component: Package manager (xpkg/OCI package resolution).*

6. **Mutable package references**: Packages referenced by tag rather than digest can change silently between installs. *Component: Package manager and Provider/Configuration specs.*

7. **Insecure or unauthenticated gRPC transport for Composition Functions**: Function communication may lack mutual TLS or authentication, allowing interception or impersonation. *Component: Function runner and gRPC client/server layer.*

8. **Excessive trust in function pipeline outputs**: Crossplane applies desired state returned by functions without strong validation, so a compromised or buggy function can alter arbitrary managed resources. *Component: Composition function pipeline.*

9. **Template injection in templating functions**: User-supplied values in Go templates or patch expressions can inject unintended fields or logic into rendered resources. *Component: function-go-templates and patch-and-transform logic.*

10. **Broad readability of connection detail secrets**: Connection secrets published for consumers may be readable by more principals than the consuming workload requires. *Component: Connection details publisher and secret store integration.*

11. **Cross-namespace and claim-binding confusion**: Weak checks on Claim-to-XR binding or namespace references can let one tenant bind to or affect another tenant's composite resources. *Component: Claim controller and XR binding logic.*

12. **Destructive deletion or orphaned cloud resources**: Deletion policies, finalizer handling, and management-policy defaults can cause unintended deletion of production infrastructure or leave billable resources behind. *Component: Managed resource reconciler and deletion/finalizer logic.*

13. **Admission webhook fail-open or bypass paths**: Webhooks that fail open, or that can be skipped through alternate API paths, may let invalid or privileged resources through. *Component: Admission webhooks for XRDs, Compositions, and Providers.*

14. **Weak multi-tenancy isolation**: Cluster-scoped XRDs, Compositions, and shared provider instances make it hard to isolate teams from one another's cloud accounts and resources. *Component: Tenancy model across XRDs, Compositions, and ProviderConfig.*

15. **Sensitive data exposure in logs, events, and status**: Controllers may write credentials, connection details, or sensitive parameters into logs, Kubernetes events, or status fields. *Component: Controller logging, event recording, and status updates.*

16. **Resource exhaustion and denial of service**: Unbounded reconciliation loops, large numbers of managed resources, or heavy function pipelines can starve the controller manager or provider pods. *Component: Controller manager, reconcile queues, and provider workers.*