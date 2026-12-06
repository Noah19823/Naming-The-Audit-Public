I still can’t verify the Cure53 report or its findings. Below are 19 **plausible audit topics**, not findings I can attribute to Cure53.

1. Anonymous access controls — Kubernetes API server (`kube-apiserver`)
2. User impersonation permissions — API server authorization
3. Role and binding privilege escalation — RBAC authorizer
4. Admission webhook failure handling — Admission webhook dispatcher
5. Pod security policy enforcement — PodSecurityPolicy admission controller
6. Service account token lifetime — Service account token issuer
7. Node credential scope — Node authorizer
8. Node object modification restrictions — NodeRestriction admission plugin
9. Kubelet endpoint authentication — Kubelet HTTPS server
10. Container exec and attach authorization — API server and kubelet
11. Certificate signing request approval — Certificate signing controllers
12. Secret encryption at rest — API server storage layer
13. Credentials in audit logs — API server audit backend
14. Host filesystem access from pods — Kubelet volume manager
15. Container isolation settings — Kubelet runtime integration
16. Controller credential scope — Controller manager (`kube-controller-manager`)
17. Scheduler endpoint access controls — Scheduler (`kube-scheduler`)
18. API aggregation trust configuration — API aggregation layer
19. Control-plane datastore access controls — etcd