**Caveat:** These are best guesses, not verified contents of the NCC Group report. Some items reflect hardening topics Istio publicly addressed around the time of the 2020 assessment, but titles, wording, and component mappings may not match the actual findings. Verify against the published report before citing.

1. **Authorization policy bypass via path normalization inconsistencies**: Envoy / AuthorizationPolicy
2. **Host header matching bypass (case sensitivity, port suffix)**: AuthorizationPolicy
3. **Unauthenticated control-plane debug endpoints**: istiod (port 15014)
4. **Plaintext xDS port exposed without authentication**: istiod (port 15010)
5. **Traffic interception bypass by workloads running as UID 1337**: istio-proxy / iptables
6. **Init container requires elevated NET_ADMIN/NET_RAW capabilities**: istio-init
7. **Permissive mTLS default allows plaintext connections**: PeerAuthentication
8. **TLS origination does not verify server certificates by default**: DestinationRule
9. **Egress restrictions bypassable without network-level controls**: Sidecar / Egress Gateway
10. **Gateway service accounts can read secrets cluster-wide**: Ingress Gateway / SDS
11. **Overly broad Kubernetes RBAC for control-plane components**: istiod
12. **Gateway accepts arbitrary SNI/Host combinations, enabling misrouting**: Ingress Gateway
13. **Envoy admin interface accessible from within the pod**: istio-proxy (port 15000)
14. **Sensitive tokens or headers exposed in logs and debug output**: istiod / Envoy
15. **Requests without a JWT are accepted unless explicitly denied**: RequestAuthentication
16. **Sidecar injection can be disabled by workload annotation**: Sidecar injector webhook
17. **Container images lack hardening (writable root FS, no seccomp profile)**: istio-proxy / istiod images
18. **Outdated or vulnerable third-party dependencies**: Build / supply chain

To confirm, look for Istio's blog post announcing the 2020 security assessment results and the linked NCC Group PDF.