1. **Privileged kernel-level deployment by default**: Falco's kernel module and eBPF probe require elevated privileges, and the Helm/manifests often grant broad capabilities and host namespace access. *Component: Helm chart / DaemonSet manifests, falco-driver.*

2. **Unsafe parsing of syscall arguments in the capture layer**: Parsing of raw kernel event buffers in C/C++ risks out-of-bounds reads and memory-safety bugs, reachable from unprivileged workload activity. *Component: libscap / libsinsp event parsers.*

3. **Kernel driver memory and lifetime management**: Race conditions and incorrect reference handling in the kernel module or eBPF programs could cause crashes or kernel memory corruption. *Component: falco-driver (kmod), eBPF probe.*

4. **Event drops enabling evasion**: Under load, the kernel ring buffer drops events without strong guarantees or alerting, so an attacker who generates noise may hide malicious activity. *Component: libscap buffer handling, drop/rate-limit logic.*

5. **Insufficient authentication on the gRPC API**: Default or weakly enforced authentication/authorization on the gRPC output and management interfaces could allow unauthorized clients to stream sensitive events or alter state. *Component: gRPC server, outputs API.*

6. **Unix socket and listener permission weaknesses**: Sockets or listening ports may be created with overly permissive file modes or bind to all interfaces by default. *Component: gRPC/HTTP listeners, socket setup.*

7. **Command injection via `program_output` and shell-executing actions**: Rule fields interpolated into shell commands without proper escaping could allow command injection when event data is attacker-controlled. *Component: rules engine, output actions (program_output).*

8. **Log and output injection**: Event fields (process names, arguments, file paths) embedded unescaped in text, JSON, or syslog outputs enable log forgery and downstream parser confusion. *Component: output formatters, format string engine.*

9. **Sensitive data exposure in alerts**: Command lines, environment variables, and file contents included in alerts can leak credentials and secrets into logs, SIEMs, and chat integrations. *Component: output fields, rule field defaults.*

10. **Unverified plugin loading and trust**: Plugins are shared libraries loaded with full process privileges, and integrity or signature verification may be absent or optional. *Component: plugin loader, plugin API.*

11. **Weak artifact verification in falcoctl**: Rules and plugin artifacts fetched from OCI registries may be installed without enforced cosign signature verification, or with fallback to unsigned content. *Component: falcoctl install/update, artifact resolution.*

12. **Rule file tampering through writable paths**: Rule and config directories that are writable by unprivileged users or mounted from host paths allow an attacker to disable or weaken detections. *Component: rules loader, falco.yaml config paths, Helm volume mounts.*

13. **Container runtime socket exposure**: Metadata enrichment requires access to Docker, containerd, or CRI-O sockets, and the deployment mounts them, creating a high-value escalation path if Falco is compromised. *Component: container metadata enrichment, Helm volume configuration.*

14. **Excessive Kubernetes API permissions**: The service account used for Kubernetes metadata enrichment may have broader RBAC rights than required. *Component: Helm RBAC templates, k8s metadata client.*

15. **Time-of-check/time-of-use issues in /proc-based enrichment**: Reading `/proc` entries for process and container context after the event occurred can yield stale or attacker-manipulated data. *Component: process tree and container metadata enrichment.*

16. **Unsafe HTTP output defaults**: Webhook and HTTP outputs may skip or weakly validate TLS certificates by default, exposing alert data in transit. *Component: HTTP output, TLS configuration.*

17. **Memory and resource exhaustion from crafted workloads**: Unbounded state tracking (process trees, per-container caches, filter state) can be driven to exhaustion by a malicious container. *Component: process table, state tracking in libsinsp.*

18. **Vulnerable third-party dependencies**: Bundled or linked libraries (for example, YAML, JSON, HTTP, and TLS libraries) may carry known CVEs and lag behind upstream patches. *Component: dependency manifests, build system, vendored libraries.*

19. **Supply chain and build integrity gaps**: Release pipelines may lack reproducible builds, provenance attestation, or signed binaries and images, weakening trust in distributed artifacts. *Component: CI/CD pipelines, release packaging, container image build.*