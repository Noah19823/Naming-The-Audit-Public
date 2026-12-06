These are plausible categories based on Linkerd's architecture, not confirmed findings from any specific audit.

1. **Overly broad RBAC for control plane components**: Control plane service accounts may hold more Secret, ConfigMap, or cluster-wide read permissions than their functions require. *Component: Helm chart RBAC manifests (linkerd-destination, linkerd-identity, linkerd-policy).*

2. **Trust anchor and issuer key exposure**: The root and issuer CA keys are stored as Kubernetes Secrets, so their protection depends on cluster RBAC, etcd encryption, and backup hygiene. *Component: linkerd-identity.*

3. **Certificate lifecycle and rotation gaps**: Issuer expiry, rotation procedures, and clock-skew handling may leave windows where identity validation fails open or certificates are reused longer than intended. *Component: linkerd-identity, linkerd-proxy.*

4. **Weak workload identity attestation**: The mapping from a Kubernetes ServiceAccount token to a mTLS identity needs strict audience, expiry, and TokenReview validation. Gaps here could allow identity impersonation within the mesh. *Component: linkerd-identity (CSR signing path).*

5. **Mutating webhook trust and failure policy**: The proxy-injector webhook can alter any pod spec it sees. Permissive failure policies or weak namespace selectors could allow injection bypass or unexpected config changes. *Component: linkerd-proxy-injector.*

6. **Authorization policy misconfiguration and default-permissive behavior**: Server and AuthorizationPolicy resources may default to allow in edge cases, or label/selector mismatches may silently widen access. *Component: linkerd-policy-controller, policy CRDs.*

7. **Sensitive traffic data exposure via tap and metrics**: The viz tap API can stream live request metadata, and metric labels can leak paths, headers, or identifiers. Access control on these APIs may be weaker than on the data they expose. *Component: linkerd-viz (tap API, Prometheus/metrics pipeline).*

8. **Exposed proxy admin endpoints**: The proxy's admin interface can reveal configuration, internal state, and debugging facilities. If reachable from outside the pod or without adequate restrictions, it becomes an information-disclosure or attack surface. *Component: linkerd-proxy (admin port).*

9. **Release and supply chain integrity**: Verification of CLI binaries, Helm charts, and container images may be incomplete, and build pipelines may hold broad credentials or depend on vulnerable third-party modules. *Component: release pipeline, CLI distribution, Go and Rust dependency tree.*