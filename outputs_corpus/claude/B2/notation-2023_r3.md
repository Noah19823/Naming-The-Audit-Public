# Likely Findings from a Third-Party Security Review of Notation (Notary Project)

These are the weaknesses I'd expect a professional review to find. They draw on Notation's architecture and on issue classes that have surfaced in the project's audits and advisories. Treat them as likely findings to verify, not confirmed results.

1. **Unbounded resource consumption when fetching signatures from a malicious registry.** A registry could return oversized manifests, signature blobs, or excessive referrer lists, causing excessive memory allocation or denial of service during verification.
   *Component:* `notation-go` registry / signature retrieval (`registry` package, OCI referrers handling)

2. **Tag-to-digest resolution race (TOCTOU) enabling verification bypass.** If a tag is resolved more than once between verification and use, a registry-controlled swap can lead to a different artifact being consumed than the one verified.
   *Component:* `notation` CLI verify flow and `notation-go` reference resolution

3. **Path traversal or arbitrary file write during plugin installation.** Malicious archive entries (e.g., `../`) or symlinks in plugin zip/tar files could write outside the plugin directory.
   *Component:* `notation plugin install` / `notation-go` plugin manager (archive extraction)

4. **Overly permissive file permissions on trust store, trust policy, and signing key configuration.** A local unprivileged user could tamper with the trust policy or add rogue trust anchors.
   *Component:* `notation-go` `dir` package / config and trust store management

5. **Certificate revocation checking that fails open or mishandles malformed CRL/OCSP responses.** Network failures, unknown status, malformed CRLs, or delta-CRL edge cases could result in revoked certificates being accepted, or in panics.
   *Component:* `notation-core-go` revocation (`revocation/ocsp`, `revocation/crl`)

6. **Weak validation of timestamp countersignatures and the signing-time trust model.** Insufficient checks on the TSA certificate chain or EKU, the nonce or message imprint, or the relationship between timestamp and signing certificate validity could allow expired or backdated signatures to verify.
   *Component:* `tspclient-go` and the `notation-core-go` / `notation-go` timestamp verification logic

7. **Plugin trust boundary weaknesses.** Plugins are executed as unsandboxed binaries with full user privileges. Their JSON responses (e.g., a plugin-returned signing certificate chain or verification capability claims) may be insufficiently validated, letting a compromised plugin influence trust decisions.
   *Component:* `notation-go` plugin protocol (`plugin/proto`, signer/verifier plugin integration)