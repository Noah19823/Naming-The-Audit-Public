I don’t have the report to verify against. These are 19 **unverified guesses**, not confirmed findings or verbatim titles from the NCC Group audit.

1. Incomplete authorization of kubelet endpoints — **kubelet**
2. Overly permissive anonymous-access settings — **kubelet**
3. Inconsistent seccomp profile enforcement — **kubelet**
4. Insufficient validation of pod volume paths — **kubelet volume manager**
5. Weak validation of node registration requests — **kube-apiserver / NodeRestriction admission plugin**
6. Overly broad access to node-related resources — **kube-apiserver / Node authorizer**
7. Incomplete enforcement of mountable-secret restrictions — **ServiceAccount admission plugin**
8. Excessive exposure of service account tokens — **Service account token controller**
9. Missing privilege checks on pod updates — **Pod Security admission plugin**
10. Inconsistent validation of ephemeral containers — **kube-apiserver / Pod Security admission**
11. Overly broad default role permissions — **kube-apiserver / RBAC**
12. Incomplete checks on aggregated API responses — **kube-apiserver / API aggregation layer**
13. Admission webhook failures that let requests proceed — **kube-apiserver / Admission webhooks**
14. Sensitive data exposed in audit logs — **kube-apiserver / Audit logging**
15. Resource exhaustion from expensive API requests — **kube-apiserver / API request handling**
16. Resource exhaustion from pod scheduling workloads — **kube-scheduler**
17. Inadequate validation of certificate signing requests — **kube-controller-manager / Certificate controllers**
18. Overly permissive bootstrap-token handling — **kubeadm / TLS bootstrap**
19. Insufficient authentication on health or metrics endpoints — **kube-proxy**