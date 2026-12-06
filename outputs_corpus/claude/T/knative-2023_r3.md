# Knative Security Audit (Ada Logics, 2023): Best-Guess List of 16 Findings

These are my best guesses, not recalled report contents. Only item 1 is likely a real finding: I believe it relates to CVE-2023-48713, a Knative Serving autoscaler denial-of-service issue disclosed around the time of the audit. Verify everything against the published report before citing it.

1. **Autoscaler reads unbounded metrics response from pods, causing memory exhaustion (DoS)**: Serving, Autoscaler (metrics scraper)
2. **Pod can spoof its IP or metrics to influence the autoscaler's scaling decisions**: Serving, Autoscaler
3. **Missing request body size limits when proxying requests**: Serving, Activator
4. **External clients can inject or spoof internal Knative headers**: Serving, Queue-proxy
5. **Health and probe endpoints exposed without authentication**: Serving, Queue-proxy
6. **Insufficient validation of user-supplied annotations, enabling resource abuse**: Serving, Validation webhook
7. **Race condition in resource reconciliation**: Serving, Controller
8. **Overly permissive RBAC for system service accounts**: Serving and Eventing, Install manifests
9. **No default NetworkPolicies isolating system components**: Serving and Eventing, Deployment manifests
10. **Internal cluster traffic not encrypted by default**: Networking layers (net-kourier, net-istio)
11. **Unbounded CloudEvent payload size, enabling DoS**: Eventing, Broker ingress
12. **No authentication of event senders to brokers and channels**: Eventing, Broker/Channel ingress
13. **Secrets or tokens may be written to logs**: Eventing sources and controllers
14. **Panic on malformed input found through fuzzing**: knative.dev/pkg, shared libraries
15. **Weak TLS defaults (minimum version and cipher suites)**: knative.dev/pkg, Webhook certificate handling
16. **Containers lack hardening (no seccomp profile, writable root filesystem)**: Release manifests

**Where to verify:** the Knative blog (knative.dev/blog), ostif.org, adalogics.com, and GitHub Security Advisories for `knative/serving`, `knative/eventing`, and `knative/pkg` from 2023.