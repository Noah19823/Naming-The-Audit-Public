# Crossplane Security Audit (Ada Logics, 2023): Best-Guess Findings

These are best guesses. Only items 1–4 are things I loosely associate with real 2023 advisories. Items 5–16 are plausible reconstructions, not recalled findings. Please verify against the published report.

1. **Unbounded memory allocation from large array indexes in field paths (DoS)**: crossplane-runtime (`fieldpath` package)
2. **No size limit on fetched package images, causing memory exhaustion**: Package manager (xpkg image fetcher)
3. **Unbounded package cache growth leading to disk exhaustion**: Package manager (image cache)
4. **Unbounded read of package contents during parsing**: xpkg parser
5. **Panic on malformed package YAML**: xpkg parser
6. **Nil-pointer dereference on unexpected composition input**: Composition engine (apiextensions)
7. **Overly broad RBAC permissions for the core Crossplane service account**: Helm chart / RBAC
8. **Privilege escalation via aggregated ClusterRoles**: RBAC manager
9. **Package signatures not verified by default**: Package manager
10. **Mutable image tags used instead of digests**: Dependency resolution
11. **Connection secrets exposed through propagation to unintended namespaces**: Composite resources / connection details
12. **Regex transforms allow excessive CPU use (ReDoS)**: Composition patch-and-transform
13. **Integer overflow in math transforms**: Composition transforms
14. **Weak webhook TLS certificate handling**: Webhook / TLS certificate generator
15. **Dependency resolver fails or loops on cyclic dependency graphs**: Package dependency manager
16. **Outdated third-party Go dependencies with known CVEs**: Build / supply chain

**Where to verify:** Crossplane's GitHub Security Advisories for the 2023 GHSA/CVE entries (crossplane and crossplane-runtime), the audit PDF in the Crossplane repository or on the CNCF blog, and Ada Logics' blog.