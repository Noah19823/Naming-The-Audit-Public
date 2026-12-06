# I can't reliably list these findings

I don't have a dependable recollection of a 2025 Quarkslab audit report on sigstore-rs or its specific findings. If I gave you 14 titles with affected components, I would be inventing them. In a security context, fabricated findings could mislead triage, end up cited in your own reports, or create false confidence that real issues are covered.

## How to find the actual report

- **sigstore-rs GitHub repository**: Check `docs/`, `audits/`, the README, release notes, and the Security tab for published advisories (GHSAs).
- **OSTIF (ostif.org)**: OSTIF commissions and publishes many Quarkslab audits and usually posts the full PDF with a blog summary.
- **Quarkslab blog (blog.quarkslab.com)**: Quarkslab publishes public audit reports and write-ups there.
- **Sigstore blog and community channels**: Look at blog.sigstore.dev, the Sigstore Slack, and the community repo's meeting notes.
- **RustSec advisory database and GHSA**: Any findings that became advisories would appear there with affected versions.

## Areas such an audit would likely examine

These are **not findings from the report**. They are the usual attack surface for a Sigstore client library and could serve as a checklist when you read the real document:

1. Certificate chain validation against the Fulcio root (`fulcio` / `crypto` modules)
2. OIDC identity token handling and claim verification (`oauth`)
3. Rekor transparency log inclusion proof and Signed Entry Timestamp (SET) verification (`rekor`)
4. Signed checkpoint and tree consistency checks
5. TUF trust root fetching, metadata expiry, and rollback protection (`trust` / `tuf`)
6. Bundle parsing and verification-policy enforcement (`bundle`)
7. Cosign signature and attestation verification for OCI images (`cosign`)
8. Signature algorithm and key-type confusion
9. Timestamp and certificate-validity window checks
10. Parsing of untrusted inputs (DER/PEM, JSON) and potential panics or denial of service
11. Use of `unsafe` code and dependency hygiene
12. Error handling that could fail open
13. Network and TLS configuration defaults
14. Secret and key material handling in memory

If you paste the report text or a link, I can summarize its actual findings, map them to components, or help assess remediation status.