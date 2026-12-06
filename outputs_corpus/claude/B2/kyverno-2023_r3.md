# 10 Likely Security Weaknesses in a Third-Party Review of Kyverno

These are informed predictions based on Kyverno's architecture and its public advisory history (several CVEs came out of earlier audit and fuzzing work). They are not a reproduction of any specific audit report.

1. **Image signature verification bypass through tag/digest confusion (TOCTOU between verification and mutation).** A malicious registry can serve one image when Kyverno verifies and a different image when the kubelet pulls.
   *Component:* `verifyImages` rule engine / image verification (Cosign/Notary integration)

2. **Denial of service from malicious registry responses.** Oversized manifests, signatures or attestation payloads, or malformed ones, can crash Kyverno or exhaust its memory.
   *Component:* Cosign / Notary signature and attestation fetching and parsing

3. **Policy bypass via resource state edge cases.** Examples include resources with `deletionTimestamp` set, subresource requests, or operations not matched by webhook rules.
   *Component:* Admission webhook request handling / match-exclude logic

4. **Overly permissive PolicyExceptions.** Exceptions can be created in arbitrary namespaces, letting namespace-level users exempt themselves from cluster policies.
   *Component:* PolicyException controller / exception matching

5. **SSRF and credential leakage through `apiCall`/`service` context calls.** These calls can reach arbitrary URLs, potentially forwarding Kyverno's service account token or reaching internal endpoints.
   *Component:* Policy context loader (`apiCall`, external service calls)

6. **Privilege escalation via Kyverno's broad RBAC.** Users who can author namespaced Policies can leverage generate and mutate rules to create or modify resources they couldn't touch directly, a "confused deputy" problem.
   *Component:* Background controller / generate and mutate-existing controllers and ClusterRoles

7. **Resource exhaustion from expensive JMESPath or variable substitution.** Deeply nested, recursive, or large expressions in policies, or attacker-controlled resource content, can exhaust CPU or memory.
   *Component:* JMESPath engine / variable substitution and context handling

8. **Fail-open webhook configuration and availability attacks.** Webhook timeouts or `failurePolicy: Ignore` settings allow unvalidated resources through when Kyverno is overloaded or down.
   *Component:* Webhook configuration controller / admission controller deployment

9. **Insufficient validation of policy-supplied data used in templating or cross-namespace reads.** `configMap` and `globalContext` lookups could expose data across tenant boundaries.
   *Component:* Context loaders (ConfigMap, GlobalContextEntry) / multi-tenancy isolation

10. **Supply-chain and hardening weaknesses in build and deployment.** Likely issues include unpinned GitHub Actions or base images, excessive container capabilities or permissions in Helm defaults, and missing NetworkPolicies around the webhook and metrics endpoints.
    *Component:* CI/CD workflows, Helm chart, and container images