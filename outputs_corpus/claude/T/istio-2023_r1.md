# Istio Security Audit (Ada Logics, published January 2023): 11 Best-Guess Findings

Only item 1 is a reasonably confident recollection. Items 2–11 are guesses at plausible findings, not verified ones. Check the original report before relying on any of them.

1. **Denial of service in Istiod via crafted requests (CVE-2022-39278)**. Component: Istiod (control plane)
2. **Path traversal when extracting/writing archive files**. Component: istioctl (bug-report)
3. **Symlinks followed when reading/writing files**. Component: pilot-agent / istioctl
4. **Insufficient validation of remote URLs before fetching**. Component: Wasm module fetcher (pilot-agent)
5. **TLS certificate verification disabled (InsecureSkipVerify) in a client path**. Component: pilot-agent / Wasm image fetcher
6. **Unbounded memory consumption when parsing untrusted input**. Component: Istiod XDS / config handling
7. **Use of a deprecated or unmaintained dependency (gogo/protobuf)**. Component: build / dependencies
8. **Overly permissive file permissions on generated certificates/files**. Component: pilot-agent / CA certificate handling
9. **Missing timeouts on HTTP clients/servers**. Component: Istiod / pilot-agent
10. **Path normalization inconsistencies affecting authorization policy matching**. Component: AuthorizationPolicy / Envoy config generation
11. **Panics found through fuzzing (nil dereference / index out of range)**. Component: config validation and parsing packages