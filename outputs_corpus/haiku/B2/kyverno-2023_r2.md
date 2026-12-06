1. **Privilege escalation via generate and mutate-existing rules**: Background controller service account. Rules that create or modify resources run with controller-level permissions, so a user who can author or influence a policy may be able to create resources they could not create directly.

2. **Cluster-wide RBAC over-permissioning**: Helm chart and RBAC manifests. The controllers are granted broad wildcard or cluster-scoped verbs (especially on secrets and RBAC objects) so they can serve arbitrary policies, which violates least privilege.

3. **Policy-driven API calls (context `apiCall`) enabling SSRF or data exposure**: Policy engine context loader. Policies can make outbound HTTP requests or query the Kubernetes API using the controller's credentials, which may reach internal endpoints or leak data into policy decisions and reports.

4. **Insufficient validation of JMESPath and variable expressions**: Engine JMESPath/variable substitution. Untrusted policy or resource fields can be injected into expressions, leading to resource exhaustion, unintended evaluation, or bypass of conditions.

5. **Admission webhook fail-open and bypass conditions**: Validating and mutating webhook configurations. Default or configurable `failurePolicy`, namespace/object selectors, and exclusion lists (including exceptions) can let requests skip enforcement during outages or through misconfiguration.

6. **Image verification bypass via digest, tag, or registry handling**: `verifyImages` rules and registry client. Mutable tags, TOCTOU between verification and admission, attestation mismatches, and weak handling of multi-arch or redirected images can allow unverified images to run.

7. **Policy exception abuse and weak exception scoping**: `PolicyException` resources and their admission checks. Exceptions that are broadly scoped or can be created by low-privileged users can silently disable protections.

8. **Webhook and internal TLS certificate management weaknesses**: Certificate controller and webhook CA bundle handling. Self-signed certificate rotation, long-lived secrets, and incomplete CA bundle updates can enable man-in-the-middle or stale-trust issues between the API server and controllers.

9. **Sensitive data exposure in policy reports and logs**: PolicyReport/ClusterPolicyReport generation and controller logging. Reports and debug logs can contain full resource specs, which may include secrets, tokens, or personal data, readable by any principal with report access.

10. **Denial of service via expensive policy evaluation**: Admission controller and background scanning. Complex rules, large resource listings, unbounded background scans, and webhook timeouts can exhaust controller CPU and memory or stall cluster admission, especially on large clusters.