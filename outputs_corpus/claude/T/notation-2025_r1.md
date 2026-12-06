I can't give you an accurate list of the 11 findings from that report. I don't have reliable recall of the specific findings, titles, or severity ratings from a 2025 Quarkslab audit of Notation, and I'm not certain of the report's details. If I produced 11 titled items with components, they would be invented, and fabricated vulnerability findings attributed to a named auditor could mislead your threat modeling, get cited in other documents, or misrepresent both Quarkslab and the Notary Project maintainers.

**Where to find the actual findings**

- **Notary Project GitHub:** The `notaryproject/notaryproject` repo has historically kept security audit reports under a `security/reports/audit` path, and the `notation`, `notation-go`, and `notation-core-go` repos publish GitHub Security Advisories (GHSAs) for fixed issues.
- **OSTIF (ostif.org):** OSTIF often coordinates and publishes CNCF project audits, including ones done by Quarkslab.
- **Quarkslab blog:** Quarkslab usually publishes a summary post alongside public audit reports.
- **CNCF blog:** CNCF typically announces completed project audits.

**Components such an audit would likely cover** (not actual findings)

If it helps you read or scope the report, Notation audits typically examine:

1. Trust policy evaluation (`notation-go/verifier/trustpolicy`)
2. Trust store and certificate loading (`notation-go/verifier/truststore`)
3. X.509 certificate chain validation (`notation-core-go/x509`)
4. Revocation checking via OCSP/CRL (`notation-core-go/revocation`)
5. Timestamp/RFC 3161 countersignature verification (`tspclient-go`)
6. JWS and COSE signature envelope parsing (`notation-core-go/signature`)
7. Plugin discovery and execution (`notation-go/plugin`)
8. Registry interaction and referrers handling (`notation-go/registry`)
9. CLI file and path handling, e.g., config and key paths (`notation` CLI)
10. Credential and key storage handling (`notation-go/config`)
11. Dependency and supply-chain hygiene (go.mod dependencies, build/release process)

If you paste the report or its findings table, I can help you summarize, triage, or map each finding to the affected component and any corresponding GHSA/CVE.