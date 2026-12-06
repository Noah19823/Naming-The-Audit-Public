# Likely Security Weaknesses in a Linkerd Third-Party Review

These are predictions based on Linkerd's architecture and on the issue classes that typically appear in service-mesh audits. They are not a record of actual audit findings.

1. **Unauthenticated access to dashboard and tap data**
   *Component:* linkerd-viz extension (web dashboard, tap API, Prometheus)

2. **Overly broad RBAC permissions for control-plane service accounts** (e.g., cluster-wide read of Secrets and pods, or the ability to mutate workloads)
   *Component:* Control-plane Helm charts and RBAC (destination, proxy-injector, policy controller)

3. **Weak trust-anchor and issuer key lifecycle** (long-lived root certificate, issuer key stored as a plain Kubernetes Secret, no automated rotation)
   *Component:* Identity controller and the installation/certificate-management workflow

4. **Insufficient binding between ServiceAccount tokens and issued identities**, which could allow workload identity spoofing (audience checks, token reuse, CSR name validation)
   *Component:* Identity controller (certificate signing service)

5. **Permissive default inbound policy that accepts unauthenticated or plaintext traffic** (`all-unauthenticated` default, gaps for ports not covered by policy)
   *Component:* Policy controller and the proxy's inbound authorization

6. **Mesh bypass via traffic-interception gaps** (skip-ports, opaque-port misconfiguration, UID-based iptables exclusions, a privileged init container with NET_ADMIN)
   *Component:* linkerd-init / linkerd-cni (iptables redirection)

7. **Trust in client-supplied routing and override headers at the mesh edge**, enabling request misrouting or SSRF-like behavior (e.g., `l5d-dst-override` passed through from ingress)
   *Component:* linkerd2-proxy outbound routing / ingress integration

8. **Exposed multicluster gateway and over-privileged remote-cluster credentials** (kubeconfig secrets with broad read access, internet-facing gateway endpoints)
   *Component:* Multicluster extension (service-mirror controller, gateway)

9. **Resource exhaustion and denial of service** through unbounded watches or connections, or HTTP/2 and protocol-detection abuse (slow clients, stream floods, large headers)
   *Component:* linkerd2-proxy (protocol detection, HTTP/2 handling) and destination controller watchers