I can't verify that Include Security performed a 2018 audit of Falco, and I don't have reliable recall of any findings from such a report. Any specific titles I gave you would likely be invented, which is risky in security work because invented findings tend to get cited, copied into tickets, or treated as real CVE-like issues.

**What I'm fairly confident about**

- Falco has undergone third-party security audits as part of its CNCF journey, and the reports are published in the `falcosecurity/falco` GitHub repository, historically under an `audits/` directory.
- I'm not confident about the auditing firm or exact date for the earliest audit, and I can't link Include Security to Falco in 2018 with any certainty.

**Five areas an audit of Falco would plausibly examine (not actual findings)**

1. **Rules/YAML parsing robustness.** Malformed or malicious rules files causing crashes or unexpected behavior. *Component: rules engine / rule loader.*
2. **Kernel module / eBPF probe memory safety.** Bounds checking when capturing syscall arguments. *Component: sysdig kernel module / eBPF driver (libscap).*
3. **Event parsing and denial of service.** Crafted syscall activity causing event drops or resource exhaustion that blinds detection. *Component: libsinsp / event processing pipeline.*
4. **Output channel injection.** Unsanitized event fields flowing into program outputs, files, or HTTP outputs. *Component: outputs subsystem.*
5. **Privilege and deployment hardening.** Running fully privileged with excessive container capabilities or host mounts. *Component: Kubernetes/DaemonSet deployment manifests and Helm chart.*

**To get the real findings**

- Check the `falcosecurity/falco` repo for the `audits/` folder or links in `SECURITY.md`.
- Search the CNCF blog and the Falco blog for "security audit."
- Check Include Security's public reports page to confirm whether they audited Falco.

If you can share the report or a link, I can summarize and analyze the actual findings.