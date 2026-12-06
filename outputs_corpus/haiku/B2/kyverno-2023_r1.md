1. **Fail-open admission webhook configuration.** Webhook `failurePolicy` defaults and generated `ValidatingWebhookConfiguration`/`MutatingWebhookConfiguration` objects can let requests pass unchecked when Kyverno is unavailable or times out. *Component:* webhook controller and webhook config generation (`pkg/controllers/webhook`).

2. **Over-privileged controller RBAC.** The admission and background controllers likely hold broad cluster-wide permissions to read, mutate, and generate resources, which widens the blast radius of any compromise. *Component:* Helm chart ClusterRoles and aggregated roles for the background and admission controllers.

3. **Confused-deputy risk in generate and mutate-existing rules.** The background controller acts with its own privileges on behalf of lower-privileged policy authors or request submitters, which can enable privilege escalation or cross-namespace resource creation. *Component:* background controller, generate and mutateExisting rule handling (`pkg/background`).

4. **SSRF and unrestricted outbound calls via `apiCall` context.** Policy-defined API calls can reach internal endpoints, cloud metadata services, or the Kubernetes API with more access than intended, and URL and header templating may not be sufficiently constrained. *Component:* context loader and `apiCall` implementation (`pkg/engine/context`).

5. **Image verification trust-policy bypass.** Weak or ambiguous matching of keyless identities (issuer/subject regex or wildcards), attestation predicate checks, and handling of trust roots or TUF material could let unsigned or wrongly signed images pass. *Component:* `verifyImages` rule and Sigstore/Cosign integration (`pkg/cosign`, `pkg/imageverifier`).

6. **Registry credential leakage across namespaces.** Cached or shared registry credentials and `imagePullSecrets` resolution may be usable by policies or tenants that should not have access to them, and secrets could appear in logs or events. *Component:* registry client and credential cache (`pkg/registryclient`).

7. **Weak authorization on PolicyException.** Exceptions that exempt resources from enforcement may be creatable or scopeable by users without adequate authorization or namespace restriction, allowing silent policy bypass. *Component:* PolicyException CRD, controller, and admission checks (`pkg/policy` exception handling).

8. **Mass deletion through broad CleanupPolicy selectors.** Overly permissive match or label selectors, or a misconfigured schedule, could delete far more resources than intended. *Component:* cleanup controller and CleanupPolicy CRD.

9. **Sensitive data exposure in PolicyReports and logs.** Reports and debug or verbose logs can embed full resource contents, including Secret-derived values or tokens, and be readable by users granted only report-read access. *Component:* report controller and logging (`pkg/controllers/report`).

10. **Resource exhaustion through policy evaluation (ReDoS and expensive expressions).** Pathological regular expressions, costly JMESPath or CEL expressions, or large context loads can stall admission requests, cause webhook timeouts, and, under fail-open settings, bypass enforcement. *Component:* engine expression evaluation and webhook timeout handling (`pkg/engine`, `pkg/webhooks`).