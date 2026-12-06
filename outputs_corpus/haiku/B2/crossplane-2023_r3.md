1. **Overly broad default RBAC for provider service accounts**: Providers often run with cluster-wide permissions, so a compromised or buggy provider can act on far more of the cluster than it needs. *Component: provider runtime / Crossplane Helm chart RBAC defaults*

2. **Cross-namespace credential access via ProviderConfig references**: ClusterProviderConfig and ProviderConfig can reference secrets in namespaces that the referencing tenant should not be able to read. *Component: ProviderConfig controllers and API types*

3. **Connection secret exposure to unintended readers**: Connection details published as Kubernetes Secrets may be readable by tenants through broad namespace RBAC or by composed resources that shouldn't see them. *Component: connection details publishing (managed resource reconciler)*

4. **Weak tenant isolation in composition and claim boundaries**: Claims in one namespace can influence composed resources or reference infrastructure outside their intended scope, enabling privilege escalation across tenants. *Component: Composite Resource (XR) and Claim controllers*

5. **Unsigned or unverified provider and configuration packages by default**: Package signature verification is optional or incomplete, so OCI packages can be tampered with or substituted in the supply chain. *Component: package manager (xpkg install and resolution)*

6. **Dependency confusion and version-resolution risks in package dependencies**: Dependency resolution across registries can pull unintended packages or versions when names or registries overlap. *Component: package manager dependency resolver*

7. **Unauthenticated or weakly protected gRPC between core and composition functions**: Traffic between the Crossplane core and function runners may lack mutual authentication or strong isolation, letting other pods or processes inject responses. *Component: function runner / composition pipeline gRPC interface*

8. **Trust of untrusted function output without validation**: The core applies desired state returned by composition functions with limited schema or policy checks, so a malicious or buggy function can create or modify arbitrary managed resources. *Component: composition pipeline reconciler*

9. **Sensitive data leakage in logs, events, and status fields**: Credentials, connection details, or rendered parameters can appear in debug logs, Kubernetes events, or status conditions. *Component: logging, events, and status reporting across controllers*

10. **Unsafe handling of Terraform state and secrets in upjet-based providers**: Terraform state containing sensitive values is stored in Kubernetes secrets or workspaces with weak access controls, and generated provider code may mishandle sensitive attributes. *Component: upjet-generated Terraform providers and state storage*

11. **Insufficient admission validation on XRDs, Compositions, and claims**: Webhooks and CEL/schema validation miss cases such as dangerous patches, unbounded resource creation, or privileged managed resource types, allowing policy bypass. *Component: admission webhooks and CRD validation*

12. **Template and patch injection in patch-and-transform compositions**: Values from claims or user-controlled fields flow into patches and transforms without sanitization, enabling unintended field mutation or access to other resource fields. *Component: patch-and-transform engine (Composition patches)*

13. **Deletion and orphan policy abuse leading to resource destruction or retention**: Misuse of deletion policies or finalizer handling can cause unintended deletion of cloud resources (or orphaning of sensitive ones) when a user or controller acts maliciously or mistakenly. *Component: managed resource lifecycle and finalizer logic*

14. **Missing resource quotas and reconciliation-based denial of service**: Compositions or claims can generate large numbers of resources or tight reconcile loops, exhausting controller CPU, memory, or cloud API rate limits. *Component: core controller manager and reconciliation loops*

15. **Insecure default deployment configuration of the Helm chart and controller pods**: Defaults such as running privileged containers where unnecessary, missing read-only root filesystems, absent network policies, or permissive pod security settings increase the blast radius of a compromise. *Component: Helm chart and deployment manifests*

16. **Provider image and runtime supply-chain exposure**: Provider controllers bundle large dependency trees (including Terraform binaries and Go modules) that are not consistently pinned, scanned, or reproducibly built, increasing exposure to known vulnerabilities. *Component: provider build pipeline and provider container images*