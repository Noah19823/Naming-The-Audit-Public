1. **Overly broad RBAC for control-plane service accounts**: Helm-generated ClusterRoles for the destination, identity, and proxy-injector controllers may grant more verbs or resources than they need, which enlarges the blast radius of a compromised controller. *(Control plane: Helm RBAC templates)*

2. **Trust anchor and issuer key exposure**: The root and issuer credentials are stored as Kubernetes Secrets, so anyone with Secret read access in the control-plane namespace can mint workload identities. Rotation and expiry handling are also likely weak points. *(Identity controller; linkerd-identity-issuer Secret)*

3. **Mutating webhook bypass and injection tampering**: Namespace and pod opt-out annotations, or a permissive `failurePolicy`, can let workloads skip the proxy entirely. The webhook endpoint's authentication and integrity also need review. *(Proxy-injector; MutatingWebhookConfiguration)*

4. **Authorization policy defaults and misconfiguration risk**: Default-allow behavior on some ports, or gaps between Server and ServerAuthorization resources, can leave services reachable by unauthenticated or unintended clients. *(Policy controller; Server, ServerAuthorization, AuthorizationPolicy CRDs)*

5. **Peer identity validation gaps in the proxy**: The review would check whether the data-plane TLS handshake validates peer identity consistently across all code paths, including certificate lifetime, clock-skew tolerance, and the binding between identity and ServiceAccount. *(linkerd2-proxy: TLS and identity module)*

6. **mTLS bypass via skipped or opaque ports**: Ports configured to skip the proxy, or protocols classified as opaque, carry traffic without mTLS. Misconfiguration or protocol-detection confusion can silently downgrade encryption. *(linkerd2-proxy: protocol detection; skip-port and skip-IP configuration)*

7. **Sensitive data exposure through metrics, debug, and tap interfaces**: The proxy admin endpoint and the tap API can reveal request metadata, headers, or payload-level information. Tap RBAC scoping and admin-port network exposure are common findings. *(linkerd2-proxy admin server; Viz tap API)*

8. **Viz dashboard and bundled Grafana hardening**: The web dashboard may lack authentication in default installs, and bundled components can ship with weak defaults, missing CSRF or origin checks, or permissive host-header handling. *(Viz extension: web UI, Grafana)*

9. **Supply chain and release integrity**: Review would examine artifact signing and provenance for CLI binaries and container images, verification guidance for Helm charts, install-script trust (curl-to-shell patterns), SBOM completeness, and vulnerable transitive dependencies in the Go and Rust codebases. *(Release pipeline; CLI installer; Helm charts; dependencies)*