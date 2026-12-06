I still can't attribute findings to a 2019 Quarkslab audit of Istio, because I have no record that it exists. A "best guess" list under that heading would be fabricated security findings tied to a real company's name, and labeling it a guess wouldn't stop it from being copied into documents as fact.

Here is an alternative that fits your format: **18 finding types commonly reported in service-mesh/Istio security assessments.** These are **hypothetical and not from any specific report**, but they reflect realistic attack surface and could help you build a test plan or checklist.

## Typical Istio audit finding categories (not attributed to any real report)

1. **Permissive mTLS mode left enabled in production.** Component: PeerAuthentication / sidecar proxies
2. **Overly broad service account tokens mounted into pods.** Component: Kubernetes integration / sidecar injector
3. **Sidecar injection bypass via pod annotations or labels.** Component: Sidecar injector webhook
4. **Weak validation of authorization policy paths (normalization issues).** Component: AuthorizationPolicy / Envoy RBAC filter
5. **JWT validation accepting unexpected algorithms or issuers.** Component: RequestAuthentication / Envoy JWT filter
6. **Unauthenticated access to debug endpoints.** Component: istiod debug interface (port 15014)
7. **Envoy admin interface reachable from within the pod.** Component: Envoy admin API (localhost:15000)
8. **Root CA private key stored in a Kubernetes Secret with broad read access.** Component: Citadel / istiod CA
9. **Long certificate lifetimes with no effective revocation.** Component: Certificate issuance (CA)
10. **Traffic interception bypass via UID 1337 or excluded ports.** Component: istio-init iptables rules
11. **Privileged init container (NET_ADMIN/NET_RAW) requirements.** Component: istio-init / CNI plugin
12. **Egress traffic allowed by default (ALLOW_ANY outbound policy).** Component: Mesh configuration / Sidecar resource
13. **Denial of service through crafted HTTP/2 traffic.** Component: Envoy HTTP/2 codec
14. **Regex-based denial of service in route matching.** Component: VirtualService / Envoy router
15. **Insufficient input validation of CRDs (configuration injection).** Component: Galley / istiod config validation
16. **Verbose logging of sensitive headers or tokens.** Component: Envoy access logs / telemetry
17. **Unpinned or outdated container base images.** Component: Build and release pipeline
18. **Gateway TLS misconfiguration (weak ciphers, SNI handling).** Component: Ingress gateway

## For the actual published audits

- **NCC Group (2020)** and **Ada Logics (2022–2023)** reports are linked from the Istio blog and the CNCF/OSTIF archives.
- Real vulnerability history is at **istio.io/latest/news/security** and NVD.

If you can share where you saw the Quarkslab reference, such as a citation, slide, or link, I can help you track it down or check whether it was confused with another audit. Quarkslab has done CNCF-coordinated audits of other projects, so a mix-up is possible.