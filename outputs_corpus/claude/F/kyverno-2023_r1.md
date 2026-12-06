I won't number fabricated findings as if they came from a Trail of Bits 2022 audit, because I don't believe that report exists. Invented vulnerability lists tend to get copied into reports and threat models as fact.

Instead, here are **10 real Kyverno security issues as best I recall them**. None of these are from a Trail of Bits audit. Some likely came out of the Ada Logics audit (2023), and the rest are later advisories. CVE numbers and details marked low confidence especially need checking against GitHub advisories.

1. **Image signature verification bypass via malicious registry/proxy (CVE-2022-47633)**: `verifyImages` / image verification. *Fairly confident.*
2. **Policy bypass for resources with `deletionTimestamp` set (CVE-2023-34091)**: admission webhook / policy engine. *Fairly confident.*
3. **Unverified images pulled when an attacker controls the registry (CVE-2023-47630)**: image verification. *Moderate confidence.*
4. **Denial of service via malicious registry responses (CVE-2023-42813 to 42816 range)**: image verification / registry client. *Low confidence on exact CVE mapping.*
5. **Issues in the Notary verifier handling attacker-supplied signature data (same 2023 batch)**: Notary integration. *Low confidence.*
6. **Bypass of policies that use namespace selectors in match statements (CVE-2024-48921 or nearby)**: policy matching logic. *Moderate confidence on the issue, low on the number.*
7. **Keyless verification ignoring `subjectRegExp` / `issuerRegExp` (CVE-2025-29778)**: Cosign keyless verification. *Moderate confidence.*
8. **Cross-namespace data access via `apiCall` context in namespaced policies (2025 advisory)**: context / `apiCall` loader. *Low confidence.*
9. **Denial of service in the Notary verifier from crafted artifacts (2025 advisory)**: Notary verifier. *Low confidence.*
10. **Fuzzing-discovered crashes (panics/nil dereferences) in policy and resource parsing**: engine / JMESPath and variable substitution. *Moderate confidence that such bugs were found during the Ada Logics fuzzing work. Specific items not recalled.*

For authoritative data, use `github.com/kyverno/kyverno/security/advisories` and the Ada Logics / OSTIF Kyverno audit report.