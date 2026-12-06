1. **Over-broad provider RBAC.** Providers and Crossplane's RBAC manager often receive wide ClusterRole permissions, sometimes near cluster-admin, to manage arbitrary cloud resources. *Component: RBAC manager, provider ClusterRoles.*

2. **Confused-deputy privilege escalation through Compositions.** A user who can create a Composite Resource (XR) can cause Crossplane to create managed resources they could not create directly. *Component: Composition/XR reconciler.*

3. **Cross-namespace and cross-tenant reference abuse.** Selectors and references may resolve resources or ProviderConfigs outside the requester's trust boundary. *Component: managed resource reference resolution.*

4. **Long-lived cloud credentials stored as Secrets.** Provider credentials are typically static keys in Kubernetes Secrets, so anyone with Secret read access in the namespace can obtain cloud access. *Component: ProviderConfig and provider credential handling.*

5. **Over-exposed connection secrets.** Connection details published to Secrets can include sensitive outputs (passwords, endpoints, tokens) with access controls broader than intended. *Component: connection secret publishing.*

6. **Package signature verification not enforced by default.** Providers, Configurations, and Functions can be installed without enforced cryptographic verification of their OCI artifacts. *Component: xpkg package manager.*

7. **Mutable tags and weak dependency pinning.** Packages referenced by mutable tags, or resolved without digest pinning, allow substitution and dependency-confusion attacks. *Component: package manager, dependency resolver.*

8. **Weak isolation of composition function runners.** Functions run as containers with insufficient restrictions (capabilities, network egress, filesystem access), so a malicious or compromised function has broad reach. *Component: function runner.*

9. **Optional or weak TLS on the function gRPC interface.** Communication between Crossplane and functions may not enforce mutual TLS, allowing spoofing or interception on the cluster network. *Component: function gRPC interface.*

10. **Template and expression injection in composition functions.** Untrusted XR spec fields rendered through Go templates, patches, or expression languages can inject unintended fields or logic into composed resources. *Component: function-go-templating, patch-and-transform.*

11. **Insufficient XRD schema validation.** Missing constraints in OpenAPI schemas let users set dangerous values (public exposure, privileged options, disabled encryption) that are not rejected. *Component: CompositeResourceDefinition (XRD) schemas.*

12. **Admission webhook gaps.** Webhooks with `failurePolicy: Ignore`, incomplete rule coverage, or reliance on the API server path can be bypassed or silently skipped. *Component: Crossplane admission webhooks.*

13. **Sensitive data leakage in logs, events, and status.** Controllers may write credentials, rendered secrets, or sensitive parameters into logs, Kubernetes events, or status fields readable by lower-privileged users. *Component: controller logging, events, status reporting.*

14. **Unbounded reconciliation enabling tenant denial of service.** A user who can create many XRs or managed resources can exhaust controller CPU, memory, or cloud API rate limits, affecting other tenants. *Component: controller-manager work queues, rate limiting.*

15. **Hardening gaps in the default Helm deployment.** Default manifests may omit restrictive securityContext settings (non-root, read-only root filesystem, dropped capabilities), network policies, and resource limits. *Component: Helm chart, deployment manifests.*

16. **Destructive or unsafe default deletion behavior.** Default deletion and management policies can delete or orphan cloud resources unexpectedly when XRs or claims are modified or removed, causing integrity and availability loss. *Component: managed resource reconciler, management policies.*