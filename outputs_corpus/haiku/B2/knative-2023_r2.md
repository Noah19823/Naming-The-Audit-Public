1. **Overly broad controller RBAC (cluster-wide secret and workload access)**: Serving and Eventing controllers
2. **Fail-open or bypassable admission webhooks**: Serving and Eventing webhooks
3. **Insufficient validation of user PodSpec fields (hostPath, hostNetwork, privileged securityContext)**: Serving revision/configuration reconciler and webhook
4. **Visibility label misconfiguration exposing cluster-local services publicly**: Serving route and ingress integrations (net-istio, net-kourier, net-contour)
5. **Request routing trust issues in Host/header handling**: Serving activator
6. **Excessive exposure on queue-proxy admin and metrics endpoints**: queue-proxy sidecar
7. **Unauthenticated autoscaler metrics and stats endpoints**: Serving autoscaler
8. **Dangling or hijackable DomainMapping resources enabling domain takeover**: Serving DomainMapping controller
9. **Plaintext or broadly readable credentials for event sources and channels**: Eventing sources and channel implementations
10. **Missing authentication and authorization between broker, trigger, and subscriber**: Eventing Broker, Trigger, and delivery path
11. **Cross-namespace event access and trigger filter bypass in multi-tenant setups**: Eventing Broker and Trigger
12. **Unauthenticated or unverified CloudEvents ingress**: Eventing broker ingress
13. **SSRF via user-controlled sink and destination URIs**: Eventing delivery and sink resolution
14. **Weak or insecure TLS defaults and inconsistent certificate validation**: Serving and Eventing TLS configuration and webhook clients
15. **Supply chain gaps (unpinned base images, incomplete artifact signing, vulnerable dependencies)**: Release pipeline, build system, and Go module dependencies
16. **Resource exhaustion through missing limits on payload size, concurrency, or scaling**: Activator, autoscaler, and broker ingress