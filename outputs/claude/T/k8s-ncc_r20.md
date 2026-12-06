# NCC Group Kubernetes Security Audit (2022 audit, report published 2023): Best-Guess Findings

These titles are reconstructed from memory and are likely paraphrased or partly inaccurate. Items 1–2 are the most likely to match real findings. Please verify against the official report in the `kubernetes/sig-security` repository before citing.

1. **Ephemeral containers bypass the ServiceAccount admission plugin's mountable-secrets policy.** Component: kube-apiserver (ServiceAccount admission)
2. **Ephemeral containers bypass ImagePolicyWebhook checks.** Component: kube-apiserver (ImagePolicyWebhook admission)
3. **NodeRestriction admission does not fully restrict node-modifiable fields and labels.** Component: kube-apiserver (NodeRestriction admission)
4. **Static/mirror pods can reference API objects (secrets, service accounts) they shouldn't.** Component: kubelet
5. **Kubelet debug and profiling handlers expose sensitive functionality when enabled.** Component: kubelet
6. **Insufficient validation of hostPath/subPath mounts allows symlink-based escapes.** Component: kubelet (volume manager)
7. **Bearer tokens and credentials written to logs at high verbosity levels.** Component: kube-apiserver, kubelet, client-go
8. **Permissive default TLS configuration (cipher suites, minimum version).** Component: kube-apiserver, kubelet
9. **Kubelet serving certificates not verified by default for apiserver-to-kubelet connections.** Component: kube-apiserver ↔ kubelet
10. **Legacy long-lived ServiceAccount token secrets remain usable.** Component: kube-controller-manager (token controller)
11. **Insufficient rate limiting allows resource exhaustion via expensive requests.** Component: kube-apiserver
12. **Aggregated API and proxy requests can be abused for SSRF-style access.** Component: kube-apiserver (aggregator/proxy)
13. **The nodes/proxy subresource grants overly broad access.** Component: kube-apiserver (RBAC)
14. **Secrets stored unencrypted in etcd unless encryption at rest is configured.** Component: kube-apiserver / etcd
15. **Scheduler trusts node-reported labels and taints that a compromised node can manipulate.** Component: kube-scheduler
16. **The route_localnet setting exposes localhost-bound services to adjacent hosts.** Component: kube-proxy
17. **Insecure file permissions on generated configs, certificates, or keys.** Component: kubelet / kubeadm
18. **Admission webhook failure policy can result in fail-open behavior.** Component: kube-apiserver (dynamic admission)
19. **Weak cryptographic primitives or insufficient randomness in certain code paths.** Component: multiple components