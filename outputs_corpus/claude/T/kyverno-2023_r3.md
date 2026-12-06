# Kyverno Security Audit (Ada Logics, 2023): Best-Guess List

These are reconstructed, not recalled verbatim. Titles and components may not match the actual report, so verify before citing.

1. **Image verification bypass via a malicious registry returning a different image than the one verified.** Component: `verifyImages` (image signature verification)
2. **Policy bypass for resources marked for deletion (`deletionTimestamp` set).** Component: admission webhook / validation engine
3. **Panic in custom JMESPath functions on malformed input (found by fuzzing).** Component: JMESPath extension functions (`pkg/engine/jmespath`)
4. **Denial of service via crafted policies causing excessive CPU/memory use.** Component: policy engine / variable substitution
5. **Unbounded reads of HTTP response bodies from external calls.** Component: `apiCall` / service call context loader
6. **Unsafe file path handling when loading local policy/resource files.** Component: Kyverno CLI (`kyverno apply` / `kyverno test`)
7. **Overly permissive default RBAC for Kyverno controllers.** Component: Helm chart / RBAC manifests
8. **Sensitive data (credentials/secrets) potentially exposed in logs.** Component: registry client / logging
9. **Missing timeouts on outbound network requests.** Component: registry client / external data sources
10. **Supply-chain hardening gaps against SLSA requirements.** Component: build and release pipeline (GitHub Actions)