# Likely Security Weaknesses in a Third-Party Review of Notation

Notation is the Notary Project CLI and libraries: `notation`, `notation-go` and `notation-core-go`.

1. **Unbounded memory allocation when fetching or parsing signature envelopes and manifests (DoS)**
   Component: `notation-go` registry/verifier and `notation-core-go` JWS/COSE envelope parsing.

2. **Rollback/freeze attack: stale or revoked-but-valid signatures still accepted because there is no freshness or anti-rollback guarantee**
   Component: `notation-go` verifier / trust model.

3. **Malicious or compromised registry can return signatures or descriptors that cause the wrong artifact digest to be verified**
   Component: `notation-go` registry client and signature-to-subject binding.

4. **Path traversal through plugin names or key/cert names when resolving filesystem paths**
   Component: `notation-go` plugin manager and `dir` package (trust store, config paths).

5. **Plugin binaries executed without integrity checks or with weak ownership/permission checks on the plugin directory**
   Component: `notation-go` plugin subsystem (external signing/verification plugins).

6. **Insufficient or incomplete certificate revocation checking, with soft-fail behaviour on OCSP/CRL errors**
   Component: `notation-core-go` x509/revocation package.

7. **Certificate chain validation gaps, such as missing Key Usage/EKU enforcement, weak algorithms, or expiry handled incorrectly relative to the unauthenticated signing-time claim**
   Component: `notation-core-go` signature/x509 validation.

8. **Overly permissive or ambiguous trust policy semantics (wildcard scopes, `skip` level, policy precedence), leading to silent verification bypass through misconfiguration**
   Component: `notation-go` trust policy evaluation.

9. **Sensitive key and certificate files written with overly broad permissions, plus TOCTOU races on config and trust store files**
   Component: `notation` CLI (`cert generate-test`, `key` commands) and `notation-go` `dir`/config.

10. **Insecure transport fallback (plain HTTP or skipped TLS verification) for registries, including the localhost heuristics**
    Component: `notation` CLI registry options and the oras-go based remote client.

11. **Credential or token leakage through debug/verbose logging or error messages, and unsafe use of credential helpers**
    Component: `notation` CLI logging and the auth/credential store integration.

**Caveat:** Notation was audited (by Ada Logics, 2023) and had GHSA advisories in some of these areas, notably the DoS via large signature/manifest data and the registry-driven verification bypass. Many of these issues are fixed in current releases. Check the Notary Project security advisories and the audit report for exact findings and status.