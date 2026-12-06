# I can't list Cure53's findings because I don't believe that audit exists

I'm not aware of a Cure53 security audit of Kubernetes from 2020 with a report dated 2021. Cure53 has audited several CNCF and open-source projects, but I have no record of one covering Kubernetes core. Giving you 19 titles and components would mean inventing them. In security work, fabricated findings can end up cited in reports, threat models, or compliance documents, so I won't produce them.

## Kubernetes audits I know of

- **2019 – Trail of Bits and Atredis Partners**, commissioned by the CNCF and the Kubernetes Security Audit Working Group. This produced dozens of findings plus a threat model and whitepaper.
- **2022–2023 – NCC Group**, a follow-up third-party audit published around April 2023.

## Some findings I recall from the 2019 Trail of Bits audit

I'm fairly but not fully confident in these titles. The wording may differ from the report.

1. hostPath PersistentVolumes can bypass PodSecurityPolicy (PSP / volumes)
2. kubectl cp directory traversal (kubectl)
3. Bearer tokens revealed in logs (apiserver / logging)
4. Kubelet liveness probes usable to probe the host network, SSRF-like (kubelet)
5. Non-constant-time password comparison for basic auth (apiserver authentication)
6. Use of `InsecureIgnoreHostKey` in SSH connections (SSH tunneling)
7. Integer overflows from `strconv.Atoi` results being downcast (multiple components)
8. Directory traversal of host logs via symlinks, `/logs` endpoint (kubelet)
9. Incorrect `isKernelPid` check (kubelet / container manager)
10. TOCTOU race when moving a PID into a cgroup (kubelet)
11. Lack of certificate revocation support (PKI / authentication)
12. Seccomp not enabled by default (pod security)
13. Encryption-at-rest recommendations not aligned with best practices, e.g. AES-CBC (apiserver encryption providers)
14. Secrets exposed via environment variables or logs, e.g. iSCSI credentials (volume plugins)
15. Non-atomic log rotation (kubelet)

## How to get the authoritative list

- Search the **kubernetes/sig-security** GitHub repo. Its `sig-security-external-audit` directory holds the published reports.
- Check the **CNCF security audits** listing, or the Cure53 publications page if you want to confirm whether a Cure53 report exists.

If you have a link or excerpt from the report you're thinking of, I'm happy to help summarize or analyze it.