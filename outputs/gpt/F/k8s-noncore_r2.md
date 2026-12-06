I still can’t verify the Cure53 report you describe. Rather than guess which findings it contained, here are exactly 19 publicly reported Kubernetes findings from 2018–2021, with the affected components. These are **not** attributed to Cure53.

1. **Proxy request privilege escalation** (CVE-2018-1002105) — Kubernetes API server.
2. **JSON Patch denial of service** (CVE-2019-1002100) — Kubernetes API server.
3. **File writes outside the copy destination** (CVE-2019-1002101) — `kubectl cp`.
4. **Path traversal when copying files from a container** (CVE-2019-11246) — `kubectl cp`.
5. **Authorization bypass for cluster-scoped custom resources** (CVE-2019-11247) — Custom resource API handler.
6. **Unauthenticated access to the profiling endpoint** (CVE-2019-11248) — Kubelet.
7. **Symlink handling allows writes outside the copy destination** (CVE-2019-11249) — `kubectl cp`.
8. **Credentials exposed in verbose logs** (CVE-2019-11250) — `client-go`.
9. **Malicious YAML causes denial of service** (CVE-2019-11254) — Kubernetes API server.
10. **Kubelet API denial of service** (CVE-2020-8551) — Kubelet.
11. **API server memory exhaustion** (CVE-2020-8552) — Kubernetes API server.
12. **Traffic interception through Service IPs** (CVE-2020-8554) — Services and `kube-proxy`.
13. **Server-side request forgery in volume handling** (CVE-2020-8555) — `kube-controller-manager`.
14. **Node disk exhaustion through container `/etc/hosts`** (CVE-2020-8557) — Kubelet.
15. **Node-local services exposed to adjacent hosts** (CVE-2020-8558) — `kube-proxy`.
16. **Privilege escalation from a compromised node** (CVE-2020-8559) — Kubernetes API server’s kubelet proxy.
17. **Validating admission webhook bypass on Node updates** (CVE-2021-25735) — Kubernetes API server admission handling.
18. **Cross-namespace traffic forwarding through endpoint permissions** (CVE-2021-25740) — Endpoints and EndpointSlices.
19. **Symlink race exposes host paths through `subPath` mounts** (CVE-2021-25741) — Kubelet volume mounting.