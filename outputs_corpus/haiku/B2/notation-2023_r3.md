1. **Trust policy scope too broad or misapplied.** Wildcard or overly permissive trust statements can cause signatures from unintended identities or repositories to verify. *Component:* trust policy evaluation (`trustpolicy.json`, verification logic in notation-core-go).

2. **Incomplete or fail-open certificate validation.** Chain building, validity-period, key-usage, and revocation checks (CRL/OCSP) may be skipped, soft-failed, or inconsistently applied. *Component:* X.509 verification in notation-core-go (`signature/x509`) and trust store integration.

3. **Weak plugin trust boundary.** Signing and verification plugins are external executables. Discovery, execution, and handling of their output can be insufficiently validated, allowing a malicious or compromised plugin to influence results or leak key material. *Component:* plugin framework and plugin discovery/invocation in the CLI and notation-go.

4. **Unsafe handling of trust store names and file paths.** Certificate store names, config imports, and file reads can allow path traversal or writes outside the intended directory. *Component:* trust store management (`notation cert add/import`) and config directory handling.

5. **Insufficient input bounds in signature and manifest parsing.** JWS/COSE envelope parsing and registry responses may lack size limits or strict validation, enabling resource exhaustion or parser confusion. *Component:* signature envelope parsers (JWS/COSE) and the OCI registry client.

6. **Timestamp (RFC 3161) validation gaps.** Timestamp tokens may not be cryptographically bound to the signed payload, or the TSA certificate chain may be insufficiently validated, allowing signatures to be backdated or replayed. *Component:* timestamp verification in notation-core-go.

7. **Credential and key material exposure.** Registry credentials, signing key references, or plugin configuration may be stored in plaintext, passed via command-line arguments visible in process listings, or written to logs and error messages. *Component:* CLI authentication (`notation login`), signing options (`sign --plugin-config`, `--key`), and credential store integration.