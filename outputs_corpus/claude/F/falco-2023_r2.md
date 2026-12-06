# Falco Audit (7ASecurity, 2022): 19 Best Guesses

**These are guesses, not recollections.** I don't remember the report's actual findings, so these are plausible finding types for Falco. Some may resemble real findings by coincidence, and many probably don't. Don't cite them as the report's contents.

1. **Rule bypass via symlinks/hardlinks to sensitive files.** Default ruleset (falco_rules.yaml)
2. **Rule bypass by copying or renaming monitored binaries.** Default ruleset
3. **TOCTOU race in syscall argument capture.** Kernel module / eBPF probe
4. **Event drops under syscall flooding enabling evasion.** libscap ring buffer
5. **Out-of-bounds read when parsing event parameters.** libsinsp
6. **Missing length checks in parameter decoding.** libscap
7. **Denial of service via crafted container metadata.** libsinsp container engine
8. **Driver downloaded without integrity verification.** falco-driver-loader
9. **Driver/artifact download over HTTP or without pinning.** falco-driver-loader
10. **Unsigned or unverified plugin/rules artifacts.** falcoctl
11. **Arbitrary shared library loading via plugin config.** Plugin framework
12. **Missing authentication on gRPC output by default.** gRPC server
13. **Weak TLS configuration or sample certificates.** gRPC / embedded webserver
14. **Unauthenticated health/webserver endpoint exposure.** Embedded webserver
15. **Output/log injection via unsanitized event fields.** Output formatting
16. **Overly privileged default deployment.** Helm chart
17. **Containers running as root without hardening.** Falco Docker images
18. **Outdated third-party dependencies with known CVEs.** Build dependencies (e.g., OpenSSL, curl, gRPC)
19. **CI/CD supply-chain weaknesses (unpinned GitHub Actions, no signing/SBOM).** Release pipeline

To get the real list, check the `audits/` folder in `falcosecurity/falco`, falco.org/CNCF blog posts, or 7ASecurity's published reports page.