# Five Likely Security Weaknesses in a Falco Review

1. **Detection blind spots from dropped kernel events.** An attacker floods syscalls to overflow the per-CPU ring buffers, so malicious activity happens while Falco is dropping events.
   *Affected component:* kernel drivers (kmod, legacy eBPF, modern eBPF) and the libscap ring-buffer consumer.

2. **Syscall evasion and TOCTOU races on syscall arguments.** Attackers can bypass rules by using uninstrumented or poorly covered syscall paths (e.g., io_uring, alternative syscalls) or by changing user-memory arguments after capture.
   *Affected component:* driver syscall instrumentation and tracepoints, plus default rule coverage.

3. **Memory-safety bugs in event and metadata parsing.** Fuzzing would likely surface out-of-bounds reads, integer overflows, or unbounded allocations when parsing crafted event parameters, /proc data, container-runtime responses, or plugin-supplied events.
   *Affected component:* libsinsp/libscap parsers, the container/K8s metadata enrichment, and the plugin API boundary.

4. **Insecure defaults on network-exposed interfaces.** Services may run without authentication or mutual TLS, bind to all interfaces, or allow unbounded client connections that enable DoS and alert leakage.
   *Affected component:* the gRPC output/API server, the embedded web server (health and metrics endpoints), and http_output/program_output configuration.

5. **Weak integrity protection for rules, plugins, and artifacts.** Artifacts may be fetched without enforced signature verification, rule and config files may be writable by tampering parties, and plugins are loaded as arbitrary shared libraries. Any of these lets an attacker silently disable detections or gain code execution in a privileged process.
   *Affected component:* falcoctl artifact management, rules/config loading, and the plugin loader.