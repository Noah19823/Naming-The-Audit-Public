I don't know the actual findings in that report, so I can't list them without guessing. Presenting guesses as audit results could mislead you. Instead, here are 16 **illustrative** security issue categories that commonly affect Kubernetes-based serverless projects like Knative. They are not claimed to be from the Ada Logics report.

1. **Overly permissive RBAC roles** - Knative Serving controller/cluster roles
2. **Webhook admission bypass risks** - Knative Serving admission webhooks
3. **Insufficient input validation in Service specs** - Serving API webhook
4. **Unbounded resource consumption (DoS)** - Autoscaler and activator
5. **Request smuggling or header handling issues** - Queue-proxy
6. **Insecure defaults for TLS configuration** - Net-certmanager / ingress integration
7. **Secrets exposure via logs or events** - Knative controllers
8. **Missing request size limits** - Activator
9. **Unsafe handling of user-supplied URLs** - Eventing sources
10. **Insufficient event delivery authentication** - Eventing broker/trigger
11. **Race conditions in reconciliation logic** - Serving reconcilers
12. **Dependency vulnerabilities in vendored libraries** - Go module dependencies
13. **Container images running as root** - Default component manifests
14. **Missing network policies by default** - Install manifests
15. **Insecure default ingress configuration** - net-istio / net-kourier
16. **Weak verification of container image signatures** - Supply chain / artifact handling

If you can share the report or its findings table, I can replace these with the actual items, give short titles and components, and sort them by severity.