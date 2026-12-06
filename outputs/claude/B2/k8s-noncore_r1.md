# 19 Likely Security Weaknesses in a Third-Party Kubernetes Review

These are modeled on the 2019 CNCF-sponsored audit by Trail of Bits and Atredis Partners, plus typical threat-model findings. Where I'm unsure of exact wording, these are my best guesses.

1. **hostPath PersistentVolumes bypass PodSecurityPolicy restrictions.** Component: kube-apiserver (admission / PSP)
2. **HTTP liveness/readiness probes can be abused for SSRF and host-network scanning.** Component: kubelet
3. **Time-of-check/time-of-use race when moving processes into cgroups.** Component: kubelet (container manager)
4. **Incomplete fix for directory traversal when copying files from containers.** Component: kubectl (`kubectl cp`)
5. **Bearer tokens revealed in logs at higher verbosity levels.** Component: kubectl / client-go
6. **Seccomp not enabled by default.** Component: kubelet / container runtime defaults
7. **World-readable or world-writable permissions on sensitive files and directories.** Component: kubelet, kubeadm
8. **Sensitive data exposed through environment variables.** Component: Pod spec / kubelet
9. **SSH host key verification disabled (`InsecureIgnoreHostKey`).** Component: kube-apiserver (SSH tunneler)
10. **TLS certificate verification disabled (`InsecureSkipVerify`) and HTTPS not enforced in places.** Component: kube-apiserver, kubelet clients, cloud providers
11. **Unsafe, non-atomic host cleanup during cluster reset.** Component: kubeadm (`kubeadm reset`)
12. **Integer overflows from `strconv.Atoi` results downcast to smaller types.** Component: kubelet, kubectl, various parsers
13. **Non-constant-time comparison of passwords/tokens.** Component: kube-apiserver (static password/token file auth)
14. **Secrets-at-rest encryption guidance recommends AES-CBC/static keys rather than AEAD or KMS.** Component: kube-apiserver encryption provider / etcd
15. **Malicious or oversized manifests cause out-of-memory denial of service.** Component: kubelet and kubectl
16. **Directory traversal or arbitrary host log access via log endpoints.** Component: kube-apiserver / kubelet (`/logs`)
17. **Non-atomic log rotation, risking log loss or tampering.** Component: kubelet (container log manager)
18. **Service account credentials automounted into every container by default.** Component: kube-controller-manager / ServiceAccount admission
19. **No support for certificate revocation (no CRL/OCSP), so compromised client certificates stay valid until they expire.** Component: kube-apiserver / cluster PKI

Many of these have since been fixed or mitigated. Examples include Pod Security Admission, bound service account tokens, KMS v2, and the RuntimeDefault seccomp option. A current review would mostly find them in older or misconfigured clusters.