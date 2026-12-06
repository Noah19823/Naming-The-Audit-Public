I still can't recall the actual findings, so I won't present guesses as report entries. Below are 16 security-relevant areas of Knative that an audit would typically examine. These are not confirmed findings from the Cure53 report.

1. **Webhook admission validation**: Knative Serving and Eventing admission/validating webhooks (`knative/serving`, `knative/eventing`)
2. **RBAC scope of controllers**: ClusterRoles and bindings granted to Knative controllers (`knative/serving` and `knative/eventing` config)
3. **Activator request handling**: Request routing and header handling in the activator (`knative/serving` activator)
4. **Autoscaler metrics endpoints**: Exposure and authentication of autoscaler metrics and stats (`knative/serving` autoscaler)
5. **Ingress route configuration**: Host and path matching in Kourier, Istio, and Contour integrations (`knative/net-*` repositories)
6. **TLS and certificate management**: Certificate provisioning and rotation via cert-manager integration (`knative/net-certmanager`)
7. **Domain mapping validation**: Ownership checks for custom domains (`knative/serving` DomainMapping)
8. **Secret handling in Eventing**: Storage and access of credentials for event sources and channels (`knative/eventing`)
9. **Broker and trigger filtering**: Event filter logic and possible cross-namespace event delivery (`knative/eventing` broker/trigger)
10. **Channel and subscription isolation**: Multi-tenancy boundaries between namespaces (`knative/eventing` channels)
11. **CloudEvents parsing**: Input validation and size limits in event ingestion (`knative/eventing` ingress/CloudEvents SDK)
12. **Container runtime defaults**: Pod security context and privilege settings applied to user workloads (`knative/serving` revision templates)
13. **Queue-proxy sidecar**: Proxy behavior, header forwarding, and resource limits (`knative/serving` queue-proxy)
14. **Dependency and supply chain**: Vendored Go modules and container base image provenance (repository-wide)
15. **Release artifact signing**: Verification of published images and manifests (`knative/release`)
16. **Default network policies**: Traffic isolation between Knative services and cluster components (`knative/serving` and `knative/eventing` install manifests)

For the real findings, check the audit report itself, which Knative or CNCF may host, and the GitHub security advisories and issues on the `knative` organization.