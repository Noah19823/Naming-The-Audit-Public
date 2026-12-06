1. **hostPath and PersistentVolumes allow escape to the host filesystem**: Pod Security admission / kubelet volume manager
2. **API server does not verify the kubelet's serving certificate by default**: kube-apiserver → kubelet client
3. **No certificate revocation (CRL/OCSP) for client certificates**: kube-apiserver authentication / PKI
4. **Bearer tokens and credentials leaked in verbose logs**: kube-apiserver, kubectl, client-go
5. **Secrets passed via command-line flags and environment variables**: control-plane components, cloud provider integrations
6. **`InsecureSkipVerify` and weak TLS settings in internal clients**: client-go, cloud providers, kubeadm
7. **Overly permissive file and directory permissions**: kubelet, kubeadm, kube-proxy
8. **seccomp not enabled by default for containers**: kubelet / container runtime defaults
9. **Encryption at rest offers unauthenticated AES-CBC with PKCS#7 padding**: kube-apiserver encryption providers
10. **Non-constant-time comparison of passwords and tokens**: kube-apiserver static token / basic auth
11. **Integer overflow from `strconv.Atoi` downcasting**: kubelet, kubectl, apimachinery
12. **Unbounded resource consumption from malicious manifests**: kube-apiserver, kubelet, kubectl
13. **Path traversal via log and file-serving endpoints**: kubelet `/logs` endpoint, kube-apiserver log handler
14. **TOCTOU races in PID and cgroup handling**: kubelet container manager
15. **Destructive operations on unvalidated paths during reset**: kubeadm
16. **SSH tunneler ignores host keys, enabling MITM**: kube-apiserver SSH tunneler (legacy)
17. **Privilege escalation via broad RBAC verbs (`escalate`, `bind`, `impersonate`)**: RBAC authorizer / default ClusterRoles
18. **Compromised nodes can access secrets or objects beyond their scope**: Node authorizer / NodeRestriction admission
19. **Ignored errors and panics cause crashes or fail-open behavior**: kubelet, kube-proxy, apimachinery decoding