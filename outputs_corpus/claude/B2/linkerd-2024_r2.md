# Predicted Findings from a Third-Party Security Review of Linkerd

These are informed predictions based on Linkerd's architecture: a Rust data-plane proxy, a Go/Rust control plane, Kubernetes webhooks, and extensions. They are not quotes from a specific audit report.

1. **Missing timeouts on HTTP/gRPC servers, allowing Slowloris-style denial of service**
   - Component: Go control-plane services (destination, identity, proxy-injector webhook, viz/tap API servers). Admin and webhook servers may lack timeouts such as `ReadHeaderTimeout`.

2. **Unauthenticated access to the viz dashboard and Tap, exposing live request metadata**
   - Component: linkerd-viz extension (web dashboard, tap, metrics-api). It relies on port-forwarding or external auth, is open to DNS-rebinding or host-header issues, and Tap can reveal headers and paths.

3. **Overly broad Kubernetes RBAC for control-plane and extension service accounts**
   - Component: Helm charts / install manifests. Cluster-wide read access to Secrets, Pods, and Endpoints, plus mutating-webhook rights, gives a compromised component a large blast radius.

4. **Traffic-interception bypass via iptables rules and privileged init container**
   - Component: linkerd-init (proxy-init) and linkerd-cni.
     - The init container needs NET_ADMIN/NET_RAW.
     - Processes running as the proxy UID, or using skip-ports, can bypass the proxy entirely.
     - Missing or misordered rules (e.g., IPv6) can leak plaintext traffic.

5. **Long-lived trust anchor and issuer key stored as a Kubernetes Secret, with weak rotation**
   - Component: identity controller / PKI.
     - Issuer private key sits in a Secret.
     - Trust-anchor validity is long by default, with no automated rotation or revocation.
     - Identity issuance depends on ServiceAccount token validation, including audience and binding checks.

6. **Permissive defaults: default-allow authorization and opportunistic mTLS with plaintext fallback**
   - Component: policy controller and linkerd2-proxy. Unmeshed or unauthenticated clients are allowed by default, so mTLS is not enforced unless operators configure Server/AuthorizationPolicy resources.

7. **Workload-controlled annotations can alter or disable proxy security configuration**
   - Component: proxy-injector mutating webhook. Pod or namespace annotations (inject disabled, skip ports, proxy image/version overrides, debug sidecar) are trusted without admission-level restriction, letting tenants weaken mesh guarantees.