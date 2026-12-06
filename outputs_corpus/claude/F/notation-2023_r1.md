**I can't confirm that Trail of Bits audited Notation in 2022, so I won't list seven findings as if they came from that report.** Inventing titles and components would give you plausible-looking but fabricated security findings, which is risky if you plan to cite or act on them.

## What I recall more confidently

The Notary Project/Notation audit I'm aware of was performed by **Ada Logics**, arranged through **OSTIF** and funded by the CNCF, with results published around **2023**. It covered repositories such as `notation`, `notation-go`, and `notation-core-go`. Even here, I don't reliably remember the report's individual finding titles or numbering.

## Related publicly disclosed Notation vulnerabilities (2023 to 2024)

Some of these were reportedly associated with that audit work. Please verify the IDs and details against the GitHub Security Advisories in the `notaryproject` org:

1. **Excessive memory allocation / DoS during verification from a malicious registry.** Component: `notation-go`, likely CVE-2023-25656.
2. **Verification bypass that could lead users to verify the wrong artifact.** Component: `notation-go` verifier, likely CVE-2023-33959.
3. **A second 2023 verification-related advisory.** Component: `notation-go`, possibly CVE-2023-33958. I'm unsure of its exact nature.
4. **Trust policy / trust store file permission weakness allowing local modification.** Component: `notation-go` / CLI config handling, around 2024. I'm unsure of the CVE ID.

## How to get the authoritative list

- The Notary Project website and blog: search "Notary Project security audit".
- OSTIF's published audit reports.
- `github.com/notaryproject/notation-go/security/advisories` (and the same for `notation` and `notation-core-go`).
- The CNCF blog post announcing the audit results.

If you can share the report or a link, I'm happy to summarize its findings accurately.