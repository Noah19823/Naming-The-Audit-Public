These are likely review areas based on Kyverno's architecture, not verified vulnerabilities. Each should be confirmed against the current code and release.

1. **Overly broad controller RBAC.** The admission and background controller ServiceAccounts often hold cluster-wide write permissions to support mutate and generate rules. *Component: Helm chart RBAC templates, admission and background controllers.*

2. **Privilege escalation through generate and mutate rules.** Policy authors may be able to create or modify resources with the controller's privileges, exceeding their own RBAC. *Component: generate controller, mutate engine.*

3. **Server-side request forgery via policy-defined API calls.** Context entries that call external or in-cluster endpoints can reach internal services or metadata endpoints from the controller pod. *Component: context loader (apiCall and imageRegistry context entries).*

4. **Image verification weaknesses.** Possible issues include tag-to-digest time-of-check/time-of-use gaps, mutable tag handling, and incomplete attestation or signature validation. *Component: verifyImages rule engine, registry and Sigstore client integration.*

5. **Fail-open admission behavior.** Webhook configurations using `failurePolicy: Ignore`, or outages that leave resources unvalidated, can silently bypass enforcement. *Component: webhook configuration management, webhook controller.*

6. **Webhook TLS and certificate management gaps.** Self-signed certificate handling, rotation timing, and exposure of the admission endpoint within the cluster network are common review targets. *Component: webhook server, certificate management controller.*

7. **Policy match and exclude logic gaps.** Resource kinds, subresources, ephemeral containers, or CRDs may not be matched consistently, which allows policy bypass. *Component: match and exclude evaluation, policy engine core.*

8. **Weak authorization on PolicyException.** Anyone permitted to create exceptions may be able to bypass policies, and the default RBAC for this resource may be too permissive. *Component: PolicyException CRD, exception handling logic.*

9. **Resource exhaustion and denial of service.** Expensive JMESPath or CEL expressions, large background scans, and webhook timeouts can degrade or stall the cluster's admission path. *Component: background scan controller, CEL and JMESPath evaluators, webhook handler.*

10. **Sensitive data exposure in reports and logs.** Policy reports, violation messages, or debug logs may leak secret contents or other sensitive resource data, and templated messages may allow injection. *Component: reports controller, logging and event emission, message templating.*