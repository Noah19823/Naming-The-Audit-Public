# 7 Likely Security Weaknesses in a Linkerd Review

These are informed predictions based on Linkerd's architecture and common service-mesh weaknesses, not a list of confirmed vulnerabilities.

1. **Over-privileged control-plane RBAC.** Cluster-wide ClusterRoles grant broad read and watch access to pods, endpoints, secrets and webhooks. Compromising one control-plane pod could expose much of the cluster.
   *Component:* Control plane (destination, identity, proxy-injector, policy controller), Helm charts and RBAC manifests

2. **Permissive default authorization policy.** The default inbound policy (`all-unauthenticated`) lets any meshed or unmeshed client reach workloads unless operators explicitly restrict it. This leads to accidental exposure and lateral movement.
   *Component:* Policy controller and linkerd2-proxy inbound authorization

3. **Mesh opt-out and injection bypass.** Workload owners can use annotations (`linkerd.io/inject: disabled`, skip-inbound/outbound ports) to bypass mTLS and policy. The webhook's `failurePolicy` can also allow pods to start without being injected.
   *Component:* proxy-injector (mutating admission webhook)

4. **Privileged traffic-interception setup and iptables bypass.** The init container needs `NET_ADMIN`/`NET_RAW`. Its redirect rules exempt the proxy's UID and any skip-listed ports, so a process running as that UID, or traffic on excluded ports, escapes the mesh.
   *Component:* linkerd-init (proxy-init) and linkerd-cni plugin

5. **Weak trust-root key management.** Trust anchor and issuer certificates are long-lived, rotation is manual or error-prone, and the issuer private key sits in a plain Kubernetes Secret. Anyone who can read that Secret can mint workload identities.
   *Component:* Identity service and certificate/trust-anchor handling

6. **Unauthenticated proxy admin endpoint.** The admin port (4191) is reachable within the pod network. It exposes metrics with service topology and request metadata, plus diagnostic and shutdown endpoints, and could be abused for reconnaissance or DoS.
   *Component:* linkerd2-proxy admin server

7. **Sensitive data exposure through observability tooling.** The dashboard has no built-in authentication, and Tap streams live request metadata (paths, headers). Grafana and Prometheus integrations may also be exposed. Together these enable information disclosure, and potentially DNS rebinding or CSRF-style attacks against the dashboard.
   *Component:* linkerd-viz extension (web dashboard, tap, metrics API)

**Honorable mentions:** multicluster service-mirror credentials with broad remote-cluster access, outdated or vulnerable dependencies, and resource-exhaustion DoS in proxy protocol handling.