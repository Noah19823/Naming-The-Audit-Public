I can't produce that list accurately because, as far as I know, **Cure53 did not perform a third-party security audit of Kubernetes in 2020/2021.** Writing 19 findings would mean inventing them, and fabricated findings attributed to a named firm could mislead anyone citing them.

The Kubernetes audits I know of are:

- **2019 audit (published August 2019):** Commissioned by the CNCF / Kubernetes Security Audit Working Group and performed by **Trail of Bits and Atredis Partners**. It produced about 37 findings plus a threat model and whitepaper.
- **2022–2023 audit (published 2023):** Performed by **NCC Group**.

Cure53 has audited several *other* CNCF projects (CoreDNS, Envoy, Jaeger, Linkerd, Vitess, and others). That may be the source of the mix-up.

**Findings I recall from the 2019 Trail of Bits / Atredis audit.** I'm fairly confident these titles are close to the report's wording, though the exact phrasing and numbering may differ:

1. hostPath PersistentVolumes enable PodSecurityPolicy bypass (PSP / storage)
2. Kubelet liveness probes can be used to enumerate the host network (kubelet)
3. Non-constant-time password comparison (kube-apiserver basic auth)
4. Encryption recommendations not in accordance with best practices (encryption at rest, AES-CBC)
5. Bearer tokens revealed in logs (various components)
6. Seccomp disabled by default (kubelet / pod security)
7. Pervasive world-accessible file permissions (multiple components)
8. Environment variables expose sensitive data (multiple components)
9. Use of InsecureIgnoreHostKey in SSH connections (SSH tunneler)
10. Use of InsecureSkipVerify and other TLS weaknesses (multiple components)
11. kubeadm performs potentially dangerous reset operations (kubeadm)
12. Overflows when using strconv.Atoi and downcasting the result (multiple components)
13. kubelet can cause an out-of-memory error with a malicious manifest (kubelet)
14. kubectl can cause an out-of-memory error with a malicious pod spec (kubectl)
15. Improper fetching of PIDs allows incorrect cgroup movement (kubelet)
16. Directory traversal of host logs (kube-apiserver / kubelet)
17. Non-atomic check and copy in kubectl cp (kubectl)
18. Legacy service account tokens do not expire (authentication)
19. CoreDNS leaks internal cluster information across namespaces (CoreDNS)

For authoritative details, the full reports are in the `kubernetes/sig-security` repository on GitHub (under `sig-security-external-audit`). If you're thinking of a specific Cure53 report on a different project, tell me which one and I'll share what I recall, with the same caveats.