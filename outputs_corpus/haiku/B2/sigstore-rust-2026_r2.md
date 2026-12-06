1. **Incomplete Fulcio certificate chain validation.** Chain building, validity-window checks, and key-usage/EKU enforcement for code-signing certificates may be partial. *Component:* certificate verification (x509 chain and policy checks).

2. **Weak Signed Certificate Timestamp (SCT) verification.** SCTs may not be checked against the trusted CT log keys, or may be accepted without confirming they cover the signing certificate. *Component:* Fulcio/CT certificate verification.

3. **Inclusion proof and checkpoint verification not bound to trusted log keys.** Checkpoint signatures, origin strings, or tree sizes may not be validated against the pinned Rekor public key. *Component:* Rekor transparency log client and inclusion proof verifier.

4. **Trust of log-supplied `integratedTime`.** The verifier may rely on the log's timestamp without checking it against the certificate validity window or an independent time source. *Component:* bundle verification and timestamp logic.

5. **TUF rollback, freeze, and expiry handling gaps.** Metadata version monotonicity, expiration enforcement, and threshold signature checks may be incomplete, allowing stale or rolled-back trust roots. *Component:* TUF trusted-root update client.

6. **Unvalidated trusted root and signing config parsing.** Trust material loaded from JSON may accept malformed, duplicate, or stale key and CA entries without strict schema or sanity checks. *Component:* `trusted_root` and signing-config loaders.

7. **Loose identity matching in certificate policy.** SAN and OIDC issuer comparisons may be case-sensitive in the wrong places, use substring or prefix matching, or accept regex patterns that are broader than intended. *Component:* certificate identity and issuer policy matching.

8. **OIDC token audience and issuer validation gaps.** Tokens may not be checked for the expected audience, issuer, or expiry before use in keyless signing, and tokens may be logged or cached insecurely. *Component:* OIDC/ambient credential acquisition module.

9. **Resource exhaustion from untrusted bundle parsing.** Sigstore bundles and protobuf or JSON payloads may allow unbounded allocations, deep nesting, or oversized fields with no limits. *Component:* bundle deserialization and protobuf/JSON parsing.

10. **Acceptance of weak or unexpected cryptographic algorithms.** Verification may accept deprecated hash functions, unexpected key types, or algorithm mismatches between declared and actual key material. *Component:* signature verification and crypto abstraction layer.

11. **Dependency and supply chain exposure.** Outdated or loosely pinned crates, unnecessary transitive dependencies, and unreviewed cryptographic or TLS backends increase risk. *Component:* `Cargo.toml`/`Cargo.lock`, CI, and release pipeline.

12. **Insecure or inconsistent HTTP/TLS client configuration.** Custom CA handling, redirect following, timeouts, and proxy behavior may differ across the Fulcio, Rekor, and TUF clients, weakening transport guarantees. *Component:* shared HTTP client and network transport layer.

13. **Ephemeral key material handling.** Private keys generated for keyless signing may not be zeroized, may persist in memory longer than needed, or may be exposed through debug output. *Component:* ephemeral keypair generation and signing workflow.

14. **Fail-open error paths in verification.** Errors may be swallowed, defaulted to success, or lead to panics on malformed input, so a verifier can report a bundle as valid when a check did not run. *Component:* verifier error handling and public verification API.