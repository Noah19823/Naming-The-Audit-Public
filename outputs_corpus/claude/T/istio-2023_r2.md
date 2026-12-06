# Istio 2022–2023 Security Audit (Ada Logics): Best-Guess Findings

The report was published in early 2023. Item 1 (CVE-2022-39278) is the finding I'm most confident of. Items 2–11 are educated guesses based on typical findings in Go codebase audits and may not match the report's actual titles or numbering. Please verify against the official report on istio.io.

1. **Denial of service via crafted request crashing the control plane (CVE-2022-39278)**: istiod (pilot)
2. **Path traversal when extracting Wasm module tar archives**: pilot-agent Wasm fetcher (`pkg/wasm`)
3. **Debug endpoints expose sensitive configuration without sufficient access control**: istiod debug interface
4. **TLS verification can be skipped when fetching remote JWKS**: istiod JWT/JWKS resolver
5. **HTTP servers missing read/header timeouts, enabling Slowloris-style DoS**: istiod and pilot-agent status server
6. **Nil-pointer dereferences and panics found by fuzzing in config parsing**: config validation (`pkg/config`)
7. **Files and directories created with overly permissive permissions**: istio-cni installer and pilot-agent
8. **Symlink following during file copy/write operations**: istio-cni install
9. **Unbounded memory consumption when reading untrusted input**: istiod and pilot-agent (HTTP bodies, Wasm downloads)
10. **Weak or legacy TLS versions/ciphers permitted**: TLS configuration helpers (gateway and istiod)
11. **Use of deprecated or unmaintained dependencies**: project-wide dependency management