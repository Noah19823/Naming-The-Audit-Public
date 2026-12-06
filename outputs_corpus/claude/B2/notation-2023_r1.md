# 7 Likely Security Weaknesses in Notation (notaryproject)

These are informed predictions based on Notation's architecture, the classes of issues that past audits and advisories have targeted, and common supply-chain-tool pitfalls. They are not a reproduction of any specific report. Verify against the published audit reports and GitHub Security Advisories for `notaryproject/notation` and `notation-go`.

1. **Unbounded resource consumption when fetching and parsing signatures (DoS)**
   *Component:* `notation-go` registry and signature retrieval (Referrers API listing, signature manifest/blob download). A malicious or compromised registry could return huge blobs, an excessive number of signatures, or endless paginated referrer listings, causing memory exhaustion or loops during verification.

2. **Excessive memory allocation or crashes when parsing malformed signature envelopes and certificates**
   *Component:* `notation-core-go` JWS/COSE envelope parsing and x509 chain handling. Crafted envelopes, oversized headers, or malformed chains could trigger panics or heavy allocations.

3. **Incomplete or fail-open revocation and timestamp validation**
   *Component:* `notation-go` verifier, including revocation checks (OCSP/CRL) and RFC 3161 timestamp countersignature validation. Likely issues include soft-fail behavior on network errors, malformed CRLs causing crashes, and insufficient validation of the TSA chain or signing-time semantics.

4. **TOCTOU between verification and use (tag vs. digest)**
   *Component:* `notation` CLI `sign`/`verify` reference resolution. Tags are mutable, so an artifact resolved by tag at verification time may differ from what is later pulled or deployed unless digests are strictly enforced end to end.

5. **Insecure file and directory permissions for keys, trust store, and config**
   *Component:* `notation` CLI and `notation-go/dir` local configuration (signing keys, `trustpolicy.json`, trust store certs, `signingkeys.json`). Overly permissive creation modes or missing permission checks could allow local tampering with trust anchors or key theft.

6. **Plugin execution trust and path handling**
   *Component:* `notation-go/plugin` (plugin discovery, invocation, and JSON stdin/stdout protocol). Risks include executing binaries from writable plugin directories, insufficient validation of plugin names (path traversal), unsigned plugin installs from URLs, and over-trusting plugin responses such as plugin-supplied signatures or verification results.

7. **Overly permissive or error-prone trust policy semantics**
   *Component:* `notation-go/verifier/trustpolicy` evaluation. Wildcard registry scopes, wildcard trusted identities, `skip`/`audit` verification levels silently allowing unverified artifacts, and ambiguous identity matching on X.509 subject fields could result in unintended acceptance of signatures.