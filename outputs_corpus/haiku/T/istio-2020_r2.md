I can't give you 18 findings from the NCC Group report without inventing them, and presenting invented titles as the audit's actual findings could mislead you. I don't have a reliable record of that report's contents.

Here are 18 general security areas that a review of Istio would plausibly examine. These are not the NCC Group findings:

1. Control plane authentication between Pilot and sidecars
2. Certificate issuance and rotation in Citadel
3. Private key storage and handling for workload identities
4. Authorization policy enforcement in the Envoy data plane
5. Bypass of authorization via request path or header normalization
6. Mutual TLS enforcement and permissive-mode defaults
7. Sidecar injection webhook security and admission control
8. Validation of user-supplied configuration in Galley
9. RBAC scoping for Istio custom resources
10. Privilege requirements of the istio-init and proxy containers
11. Exposure of debug and admin endpoints (for example, Envoy admin interface)
12. Denial of service via resource-exhausting configuration or traffic
13. Multi-cluster trust and cross-cluster identity federation
14. Secure defaults and misconfiguration risk in installation profiles
15. Logging of sensitive data such as tokens or credentials
16. Supply chain integrity of images and dependencies
17. Gateway ingress TLS configuration and certificate handling
18. Upgrade and backward-compatibility effects on security settings

For the actual findings, the report is on istio.io. If you paste its findings table or the text here, I can summarize it, group the findings by component, or compare them with the list above.