1. **Overly broad CRD write access enables traffic hijacking.** Anyone who can create or modify `VirtualService`, `DestinationRule`, or `ServiceEntry` can redirect or intercept traffic. *Component: Istio CRDs and Kubernetes RBAC guidance.*

2. **EnvoyFilter allows arbitrary proxy configuration injection.** `EnvoyFilter` lets users insert raw Envoy config, including Lua or filters that bypass intended policy, with weak validation. *Component: EnvoyFilter API / istiod config translation.*

3. **Default-permissive or fail-open authorization semantics.** Misconfigured or partially applied `AuthorizationPolicy` resources can silently allow traffic, and the ALLOW/DENY/CUSTOM evaluation order is easy to get wrong. *Component: AuthorizationPolicy / Envoy RBAC filter.*

4. **PeerAuthentication permissive mode left enabled.** mTLS "PERMISSIVE" mode accepts plaintext, and namespace or mesh-wide defaults are often not enforced, so workloads can accept unauthenticated connections. *Component: PeerAuthentication / sidecar and ztunnel TLS handling.*

5. **Weak identity binding in workload certificates.** SPIFFE ID and certificate validation (trust domain, namespace, and service account checks) can be bypassed or mismatched in edge cases, particularly across multiple trust domains. *Component: istiod CA / SDS / SPIFFE identity validation.*

6. **Istiod CA private key and root CA handling.** Plugged-in CA keys, intermediate certificate storage, and rotation procedures create high-value secrets that are exposed to anyone with Secret read access in the istio-system namespace. *Component: istiod built-in CA / cacerts secret.*

7. **Multi-cluster remote secrets grant broad control-plane access.** Remote cluster kubeconfig secrets used for service discovery give the primary cluster extensive read access to remote API servers, so compromise of one cluster can cascade to others. *Component: multi-cluster discovery / remote secrets.*

8. **Sidecar injection webhook as a privileged mutation point.** The mutating admission webhook can alter any pod spec, and misconfigured `failurePolicy`, namespace selectors, or unprotected injection templates allow pod tampering or bypass of injection. *Component: sidecar injector webhook.*

9. **Traffic interception bypass via elevated privileges.** Init containers requiring `NET_ADMIN`/root for iptables setup, and the UID 1337 exclusion rules, can be abused by workloads to evade interception or escalate privileges. *Component: istio-init / istio-cni / iptables redirection.*

10. **Unauthenticated or weakly protected debug and admin endpoints.** istiod debug interfaces, Envoy admin ports (such as 15000), and metrics or config dump endpoints can expose configuration, certificates, or secrets when reachable from within the pod network. *Component: pilot-agent / Envoy admin interface / istiod debug server.*

11. **Gateway and ingress TLS and secret misconfiguration.** Gateway `credentialName` references, TLS minimum-version and cipher defaults, and cross-namespace secret access rules can expose private keys or accept weak TLS. *Component: Istio Gateway / SDS / ingress gateway.*