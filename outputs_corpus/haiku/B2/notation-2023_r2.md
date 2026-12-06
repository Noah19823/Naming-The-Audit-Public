1. **Overly permissive trust policy defaults**: Wildcard or broadly scoped trust statements (e.g., trusting all identities or all registry scopes) can let signatures from unintended signers pass verification. *Component: trust policy configuration and evaluation (`trustpolicy.json`, verification policy logic).*

2. **Incomplete certificate chain validation**: Revocation checks (CRL/OCSP) may be missing, optional, or fail open. Expiry and timestamp (RFC 3161) handling may also be inconsistent, allowing revoked or expired signing certificates to be accepted. *Component: X.509 chain validation and signature verification path.*

3. **Signature envelope parsing ambiguities**: Strict validation of JWS/COSE envelopes may be lacking, including algorithm allowlisting, handling of unprotected headers, and rejection of unexpected or duplicate fields. This creates risk of parser differentials or algorithm confusion. *Component: signature envelope parsers (JWS/COSE handling in the core signature libraries).*

4. **Plugin trust boundary weaknesses**: External signing plugins run as subprocesses. They may inherit excessive environment variables or credentials, and their output may not be strictly validated before use, so a compromised or malicious plugin could influence signing results. *Component: plugin framework and plugin execution/IPC layer.*

5. **Credential and key material exposure**: Registry credentials or key references may be stored in plaintext configuration, written to logs in verbose or debug modes, or protected by weak file permissions for locally stored keys. *Component: CLI configuration and credential store, logging, local key management.*

6. **Tag and digest TOCTOU during sign/verify**: If verification resolves a mutable tag and the subsequently pulled or deployed content differs from the verified digest, a registry-side change can bypass the check. *Component: OCI registry client and the sign/verify workflow (tag resolution vs. digest pinning).*

7. **Supply chain and release integrity gaps**: Third-party Go module dependencies, build reproducibility, and release artifact provenance (signing keys, CI/CD controls, SBOM/SLSA attestation coverage) are common review findings that can undermine trust in the tool itself. *Component: build and release pipeline, dependency management (`go.mod`/`go.sum`), release signing infrastructure.*