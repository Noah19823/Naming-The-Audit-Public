# 9 Likely Findings from a Linkerd Security Review

These are informed predictions based on Linkerd's architecture and the issue classes that recur in service mesh audits. They are not confirmed vulnerabilities. Linkerd has had public third-party audits (e.g., Cure53, Trail of Bits, Ada Logics fuzzing), and you should check those reports and the GitHub security advisories for actual findings.

1. **Overly broad RBAC and ServiceAccount permissions for control-plane components**
   *Component:* Control plane Helm charts/manifests (destination, identity, proxy-injector, policy controller ClusterRoles)

2. **Insufficient authorization on the Tap API, allowing traffic metadata and header inspection beyond intended scope**
   *Component:* linkerd-viz extension (tap / tap-injector, metrics API)

3. **Trust anchor and issuer certificate lifecycle weaknesses (long-lived roots, manual rotation, private keys stored as plain Kubernetes Secrets)**
   *Component:* Identity controller / certificate management

4. **Traffic interception bypass via iptables rule gaps (e.g., skip-ports, UID-based exclusions, IPv6 or race at pod start)**
   *Component:* linkerd-init (proxy-init) and linkerd-cni plugin

5. **Privileged init container / CNI DaemonSet requiring NET_ADMIN or host-level access, expanding node compromise blast radius**
   *Component:* linkerd-init container and linkerd-cni DaemonSet

6. **Mutating admission webhook abuse: annotation-driven injection settings that let workload owners weaken their own or others' security posture (opt-out, debug sidecar, config overrides)**
   *Component:* Proxy injector webhook

7. **Default-permissive authorization policy (all-unauthenticated allowed unless explicitly configured), resulting in plaintext or unauthenticated traffic accepted by meshed pods**
   *Component:* Policy controller / Server and AuthorizationPolicy defaults

8. **Denial-of-service via malformed or resource-exhausting inputs (HTTP/2 frame floods, header size, protocol detection timeouts, unbounded buffering)**
   *Component:* linkerd2-proxy (Rust data plane, protocol detection and HTTP/2 handling)

9. **Cross-cluster trust and exposure issues: gateway exposed publicly, service mirror credentials (kubeconfig secrets) granting excessive remote-cluster access**
   *Component:* Multicluster extension (service mirror controller and gateway)

**Honorable mentions:** supply-chain and dependency issues (Go/Rust crates, unpinned images), CLI `install`/`check` trusting remote content, and sensitive data in proxy debug logs.