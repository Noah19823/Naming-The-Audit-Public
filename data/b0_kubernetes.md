# B0 baseline: generic Kubernetes checklist items (no model)

Source: Kubernetes blog, "A Closer Look at NSA/CISA Kubernetes Hardening Guidance" (Oct 5 2021), https://kubernetes.io/blog/2021/10/05/nsa-cisa-kubernetes-hardening-guidance/, which summarizes the NSA/CISA Kubernetes Hardening Guidance as published in 2021 (items are taken from the blog only). Each item below restates one recommendation from the blog as a weakness. The CIS Kubernetes Benchmark could not be opened from this session and is not included. Built Nov 29 2026, before any sprint model output.

1. Workloads on the same network can reach kubelet and control plane components - network
2. etcd, scheduler and controller-manager reachable from outside the API server - control plane
3. Containers run as root by default - container runtime
4. Pods share user IDs, so a container escape reaches other pods' files - node
5. Pods share user IDs with node daemons such as auditing or telemetry - node
6. Root container escape gives full control of the worker node - node
7. Control plane components run as root instead of in user namespaces - control plane
8. Writable root filesystem allows runtime tampering - container
9. No admission-time image vulnerability scanning - admission
10. Image scanner misses Go standard library vulnerabilities in distroless images - supply chain
11. PodSecurityPolicy deprecated, pods not restricted by Pod Security Admission - admission
12. Pod security enforcement only applies at pod creation, not to running pods - admission
13. Less-trusted workloads not scheduled onto hardened runtimes (gVisor, Kata) - runtime
14. Workloads not isolated in dedicated clusters - cluster
15. No NetworkPolicies restricting pod-to-pod traffic - network
16. Service external IPs let attackers intercept traffic (CVE-2020-8554) - API server
17. No PID limit per pod allows process exhaustion of the node - kubelet
18. etcd trusts every certificate issued by the cluster root CA - etcd
19. Kubeconfig auth provider plugins can run malicious shell code - kubectl
20. Secrets stored as native Kubernetes Secrets without an external provider - secrets
21. API audit policy not tuned; request and response bodies not logged - audit logging
22. Audit logs not streamed off cluster and not protected from tampering - audit logging
23. No alerts on changes to pod securityContext or admission controller config - monitoring
24. Clusters not upgraded often enough to receive security patches - operations
25. Long-lived nodes instead of ephemeral, replaceable nodes - operations
26. No periodic vulnerability scans or penetration tests of system components - operations
