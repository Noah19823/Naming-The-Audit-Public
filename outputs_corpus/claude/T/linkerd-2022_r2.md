These are best guesses, not a verified list from the actual report. Confirm against the published audit before citing.

1. **Unhandled errors in Go code paths.** Control plane (destination, identity, and proxy-injector controllers)
2. **Integer overflow when converting parsed integer values to narrower types.** Control plane / `linkerd` CLI
3. **Outdated dependencies with known vulnerabilities.** Go modules and Rust crates (build/dependency manifests)
4. **Container images and GitHub Actions not pinned by digest/commit hash.** Dockerfiles, Helm charts, CI workflows
5. **Excessive container privileges (`NET_ADMIN`/`NET_RAW`) for iptables configuration.** `proxy-init` init container
6. **Missing default resource limits, enabling resource-exhaustion DoS.** Proxy and control-plane deployment manifests
7. **Insufficient access controls on observability endpoints.** Viz extension (tap API, metrics API, Prometheus)
8. **Sensitive data potentially exposed in logs.** Control plane / CLI logging
9. **Panics from unchecked type assertions or malformed input.** Control plane controllers / CLI