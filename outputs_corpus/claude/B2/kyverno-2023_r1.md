# Top 10 Likely Security Weaknesses in a Kyverno Security Review

1. **Image verification bypass through registry-supplied digests or manifests.** If the registry is malicious or compromised, it can return a signed digest for verification and then serve a different image. A CVE of this type has been reported in Kyverno.
   *Component:* `verifyImages` engine / registry client (`pkg/registryclient`, `pkg/cosign`, `pkg/notary`)

2. **Keyless attestor constraints silently ignored.** Fields such as `subjectRegExp` and `issuerRegExp` may not be enforced, so any valid Fulcio or Sigstore identity passes.
   *Component:* Cosign keyless verifier (`pkg/cosign`)

3. **SSRF and service-account token leakage through `apiCall` / `service` context entries.** Policy authors can make the privileged Kyverno controller call arbitrary URLs and may leak its credentials.
   *Component:* Context loaders / external data (`pkg/engine/apicall`)

4. **Privilege escalation through generate and mutate-existing rules.** Users who can create namespaced `Policy` objects or `UpdateRequests` can have Kyverno's highly privileged background controller create, modify or delete resources they cannot touch directly, including cluster-scoped or cross-namespace resources.
   *Component:* Background controller (generate / mutate-existing, `pkg/background`)

5. **Admission policy bypass through edge-case requests.** Examples include resources with a `deletionTimestamp` set, certain subresources, `DELETE` or `CONNECT` operations, or `namespaceSelector` and `match`/`exclude` logic that is evaluated inconsistently.
   *Component:* Admission webhook handlers and match logic (`pkg/webhooks`, `pkg/engine/utils/match`)

6. **Fail-open by default.** The default `failurePolicy: Ignore`, webhook timeouts and the auto-generated webhook configuration mean that crashing or overloading Kyverno, or tampering with its webhook configs, disables enforcement.
   *Component:* Webhook configuration controller (`pkg/controllers/webhook`)

7. **Denial of service through unbounded evaluation.** Expensive JMESPath expressions, CEL expressions, wildcard or regex patterns, large `foreach` loops, deep recursion, or huge or malicious registry responses can exhaust admission-controller CPU and memory.
   *Component:* Policy engine (`pkg/engine/jmespath`, `pkg/engine/variables`, `foreach` handling)

8. **Overly broad RBAC for Kyverno controllers.** Aggregated ClusterRoles give wide write access, including access to Secrets and to cluster-scoped resources. Compromising any controller pod therefore compromises the cluster, and the blast radius is not separated between controllers.
   *Component:* Helm chart / RBAC manifests (`charts/kyverno`, `config/`)

9. **Sensitive data exposure in logs, events, policy reports and error messages.** Resource contents, Secret data pulled into context variables, or registry credentials can be echoed into logs and `PolicyReports` that are readable by lower-privileged users.
   *Component:* Logging, event generation and reports controller (`pkg/event`, `pkg/controllers/report`)

10. **Weak TLS and certificate management for webhooks and internal endpoints.** Likely problems include self-signed CA handling, long-lived certificates stored in Secrets without tight access control, missing minimum TLS version or cipher hardening, and unauthenticated metrics or profiling endpoints.
    *Component:* TLS / cert renewer (`pkg/tls`), metrics and pprof servers

Several of these items match the classes of issues behind Kyverno's published advisories (image verification, `apiCall`, generate-rule privilege, and `deletionTimestamp` or namespace-selector bypasses). A real review would confirm each finding against the current release.