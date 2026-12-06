1. **Long-lived or weakly protected trust anchor and issuer keys.** The identity controller's CA private keys are stored in Kubernetes Secrets, and rotation, expiry handling, and cert-manager integration may be fragile. *Component:* identity controller, trust anchor and issuer secrets.

2. **Overly broad RBAC in control plane and extension manifests.** ClusterRoles may grant cluster-wide secret read or pod mutation rights beyond what each component needs. *Component:* Helm chart RBAC templates for the control plane and viz extension.

3. **Fail-open or bypassable sidecar injection.** The mutating admission webhook's failure policy, namespace and annotation opt-out logic, and the privileged `proxy-init` container (NET_ADMIN) create an attack surface where pods can be mutated unexpectedly or skip the mesh. *Component:* proxy-injector webhook, proxy-init.

4. **Sensitive traffic metadata exposed through tap.** Live tap streams can reveal request paths, headers, and identities to anyone with tap permissions, and those permissions may be granted too widely. *Component:* tap API server, viz extension.

5. **Identity-based authorization relying on spoofable or misconfigured identity inputs.** Policies that trust mTLS identities derived from ServiceAccounts depend on tight token and namespace controls outside Linkerd, and fallback behavior when the policy controller is unavailable may be permissive. *Component:* policy controller, proxy policy client.

6. **Data-plane parsing and resource-exhaustion weaknesses.** The Rust proxy's HTTP/1, HTTP/2, and gRPC handling may be vulnerable to malformed-input attacks, header inconsistencies between proxy and application, and memory or connection exhaustion. *Component:* linkerd-proxy inbound and outbound HTTP stack.

7. **Weak supply-chain integrity for distributed artifacts.** Installation paths such as script-based CLI installs, unpinned images or charts, and incomplete provenance or signature verification for release artifacts create tampering risk. *Component:* CLI installer, release pipeline, container image and Helm chart publication.

These are hypotheses about where a review would likely focus, not confirmed vulnerabilities. Verify each against the current code and release before acting on it.