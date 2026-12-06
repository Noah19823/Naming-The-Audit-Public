# Top 10 Likely Security Weaknesses in Kyverno

These are informed predictions, not findings from a new review. They draw on Kyverno's architecture as an admission-controller policy engine, the publicly reported CVEs and advisories, and the classes of issues that third-party audits (such as the OSTIF/Ada Logics audit) typically surface. I have not checked the exact current state of each issue, so verify them against the latest code and advisories.

1. **Image signature verification bypass through attacker-controlled registry responses.** A malicious registry returns a manifest or digest that differs from what was verified, or the tag-to-digest resolution is subject to a time-of-check/time-of-use (TOCTOU) race.
   *Component:* `verifyImages` rule engine (Cosign/Notary integration, `pkg/cosign`, `pkg/notary`, image data fetching).

2. **Incomplete keyless attestation constraint checking.** Certificate identity fields such as subject/issuer regexes, extensions, or Rekor/CT log requirements are silently ignored or loosely matched.
   *Component:* `verifyImages` keyless attestor configuration (`pkg/cosign`).

3. **Policy enforcement bypass via admission edge cases.** Examples include resources with `deletionTimestamp` set, subresources, ephemeral containers, `DELETE` operations, dry-run requests, or webhook rules that don't cover every operation and resource variant.
   *Component:* admission webhook handlers and webhook configuration generation (`pkg/webhooks`, `pkg/controllers/webhook`).

4. **PolicyException abuse.** Exceptions can be created from any namespace by low-privileged users, or broad exception matching lets users exempt their own workloads from enforcement.
   *Component:* PolicyException CRD handling and exception matching (`pkg/engine`, exception validation).

5. **Namespace selector / label-based matching bypass.** Matching depends on namespace labels that users can modify or that are stale in the informer cache, so namespace-scoped rules can be evaded.
   *Component:* rule matching logic (`match`/`exclude`, `namespaceSelector` evaluation).

6. **Server-Side Request Forgery (SSRF) and data exfiltration via context `apiCall` / `service` calls.** Policy authors, or tenants with namespaced `Policy` rights, can make the privileged Kyverno service account query arbitrary Kubernetes API paths or internal HTTP endpoints, then reflect the results into resources or messages.
   *Component:* context loaders (`pkg/engine/context/loaders`, `apiCall`, `service` URL handling).

7. **Overly broad RBAC / privilege escalation through generate, mutate-existing, and cleanup controllers.** Highly privileged controller service accounts let policy authors create, modify, or delete resources (Secrets, RoleBindings) they couldn't touch directly. This is a confused-deputy problem.
   *Component:* background controller, cleanup controller, Helm chart ClusterRoles and aggregated roles.

8. **Denial of service via unbounded resource consumption.** Possible vectors include large or deeply nested JMESPath expressions, wildcard/regex patterns that cause catastrophic backtracking (ReDoS), very large ConfigMaps or API responses loaded into context, and oversized image manifests or attestations. This is worse when combined with `failurePolicy: Ignore` (fail-open) or a fail-closed cluster lockout.
   *Component:* JMESPath engine and custom functions, wildcard/regex utilities, context and registry fetchers, webhook failure-policy defaults.

9. **Variable substitution / patch injection in mutate and generate rules.** User-controlled resource fields interpolated into JSON patches, strategic merge patches, or generated resources can alter the patch structure or target unintended fields.
   *Component:* variable substitution (`pkg/engine/variables`), mutate patch generation.

10. **Insecure defaults and weak hardening in deployment artifacts.** Examples include self-managed TLS certificates with long validity and private keys stored in Secrets readable by broad roles, metrics/profiling endpoints exposed without authentication, missing NetworkPolicies, verbose logging of admission payloads (which may contain Secrets), and container security context gaps.
   *Component:* Helm chart and manifests, TLS certificate renewer (`pkg/tls`), logging and metrics configuration.