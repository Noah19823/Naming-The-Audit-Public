These are best guesses and may not match the report's actual findings. Verify them against the official PDF in `kubernetes/sig-security` under `sig-security-external-audit/security-audit-2021-2022`.

1. **API server does not verify kubelet serving certificates when proxying exec/logs/port-forward.** Component: kube-apiserver / kubelet
2. **AES-CBC encryption-at-rest provider is cryptographically weak.** Component: kube-apiserver (encryption at rest)
3. **`nodes/proxy` permission bypasses authorization and audit logging.** Component: kubelet / RBAC
4. **Kubelet anonymous authentication enabled by default.** Component: kubelet
5. **Secrets and tokens leaked to logs at high verbosity.** Component: multiple (apiserver, kubelet, controllers)
6. **Symlink/TOCTOU race in volume subPath handling.** Component: kubelet
7. **Seccomp `RuntimeDefault` not applied to workloads by default.** Component: kubelet / container runtime
8. **Admission webhooks with `failurePolicy: Ignore` allow policy bypass.** Component: kube-apiserver (admission)
9. **Mutating and validating webhook ordering allows post-validation changes.** Component: kube-apiserver (admission)
10. **NodeRestriction gaps let a compromised node modify out-of-scope objects.** Component: kube-apiserver (NodeRestriction plugin)
11. **etcd traffic not authenticated or encrypted unless explicitly configured.** Component: etcd
12. **Unbounded request body decoding enables denial of service.** Component: kube-apiserver
13. **No rate limiting on authentication attempts.** Component: kube-apiserver
14. **kube-proxy exposes NodePort services on localhost via `route_localnet`.** Component: kube-proxy
15. **Cloud credentials exposed or logged.** Component: cloud-controller-manager
16. **Use of legacy cryptographic primitives such as SHA-1.** Component: multiple
17. **Long-lived legacy service account tokens remain valid.** Component: kube-controller-manager / kube-apiserver
18. **Race condition in pod admission and status updates.** Component: kubelet
19. **Scheduler trusts node-reported labels and status, enabling workload steering.** Component: kube-scheduler