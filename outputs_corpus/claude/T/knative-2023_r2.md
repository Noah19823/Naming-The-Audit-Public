These are best guesses, not verified findings from the actual report. Please check them against the published Ada Logics/Knative report before relying on them.

1. **Unbounded read of HTTP response body in probing (memory exhaustion)**: Serving (activator / queue-proxy)
2. **Missing request body size limits (memory exhaustion)**: Eventing (broker ingress)
3. **HTTP servers lacking read/header timeouts (Slowloris DoS)**: Serving & Eventing
4. **TLS certificate verification disabled in client paths**: Serving / Eventing
5. **Integer overflow when converting parsed annotation values**: Serving (autoscaler config)
6. **Insufficient validation of user-supplied annotations**: Serving (validation webhook)
7. **Nil-pointer dereference leading to component crash**: Serving / Eventing reconcilers
8. **Data race on shared state across goroutines**: Serving (autoscaler / activator)
9. **Use of non-cryptographic random number generator**: Eventing / Serving
10. **Path traversal ("zip slip") when extracting templates**: Knative Functions (`func` CLI)
11. **Registry credentials handled insecurely on disk**: Knative Functions (`func` CLI)
12. **Overly permissive file/directory permissions**: Knative Functions (`func` CLI)
13. **Sensitive data written to logs**: Eventing / Serving
14. **Non-constant-time comparison of secrets/tokens**: Eventing (auth)
15. **Overly broad RBAC permissions for controller service accounts**: Serving / Eventing manifests
16. **Outdated or unmaintained dependencies**: Multiple repositories