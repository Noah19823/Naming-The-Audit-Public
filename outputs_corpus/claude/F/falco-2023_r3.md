# Falco 7ASecurity Audit: 19 Best Guesses (Unverified)

**These are educated guesses, not recalled findings.** I don't have the report's actual findings memorized, so these reflect issues typical for Falco's architecture. Please don't cite them as the report's contents.

1. **Out-of-bounds read in event parsing** (libscap)
2. **Integer overflow in event parameter length handling** (libsinsp)
3. **NULL pointer dereference on malformed events** (libsinsp)
4. **Missing signature verification of downloaded artifacts** (falcoctl)
5. **Artifact index fetched without authenticity checks** (falcoctl)
6. **Path traversal during rules/plugin archive extraction** (falcoctl)
7. **Overly permissive permissions on config and rules files** (Falco packaging)
8. **Privileged container with broad host mounts by default** (Helm chart)
9. **Excessive Kubernetes RBAC permissions** (Helm chart)
10. **Unauthenticated embedded webserver/health endpoint** (Falco webserver)
11. **gRPC API exposed without mandatory mTLS** (Falco gRPC server)
12. **Weak TLS configuration options permitted** (gRPC/webserver)
13. **Rule evasion via symlinks or path manipulation** (default ruleset)
14. **Rule evasion via process name or argument tricks** (default ruleset)
15. **Event drops under load enabling detection bypass** (kernel module/eBPF probe)
16. **Insufficient input validation in kernel driver** (kernel module)
17. **Loading of untrusted plugin shared libraries** (plugin framework)
18. **Outdated third-party dependencies with known CVEs** (build/dependencies)
19. **Sensitive data exposure in logs or alert output** (Falco outputs)

**For the actual findings**, check the `audits/` directory in the `falcosecurity/falco` GitHub repository, or the 7ASecurity and CNCF blog posts about the audit.