# I can't reliably list findings from this report

I don't have a dependable record of an NCC Group audit of Kubeflow dated 2024, or of its specific findings. If I produced 14 titles with affected components, I'd be inventing them, and fabricated findings attributed to a named firm could end up in a report, ticket, or slide deck as if they were real.

## Where to find the actual report

- **Kubeflow GitHub:** check `kubeflow/community` and `kubeflow/kubeflow` for a `security/` or audit directory, and search issues and PRs for "audit".
- **CNCF:** Kubeflow is a CNCF incubating project. Check the CNCF blog and the `cncf/tag-security` repo for third-party assessments.
- **OSTIF (ostif.org):** they coordinate many CNCF project audits and publish reports and blog posts.
- **NCC Group's Public Reports page:** they publish many client-approved audit reports there.
- **Kubeflow GitHub Security Advisories:** fixed audit findings often appear as GHSAs or CVEs.

The audit may also have been done by a different firm or in a different year, so it's worth searching on "Kubeflow security audit" generally.

## Typical risk areas in Kubeflow (not from any report)

If you're scoping your own review, these are the areas where issues in Kubeflow-like platforms commonly appear:

1. **Central Dashboard:** XSS or open redirect, weak CSRF protections
2. **Profiles controller / KFAM:** multi-tenancy isolation and namespace authorization bypass
3. **Notebook controller:** overly permissive pod security settings (privileged or root containers)
4. **Jupyter web app:** missing CSRF tokens, insufficient input validation
5. **Kubeflow Pipelines API server:** authorization gaps across namespaces
6. **Pipelines UI / artifact viewer:** SSRF or path traversal when fetching artifacts
7. **Pipelines persistence:** MinIO or object store default credentials, plaintext secrets
8. **KServe / model serving:** unauthenticated inference endpoints
9. **Katib:** arbitrary container or command execution via experiment specs
10. **Istio / oauth2-proxy / Dex:** auth header spoofing (e.g., trusting `kubeflow-userid`)
11. **Manifests:** overly broad RBAC (ClusterRole wildcards)
12. **Training operators:** pods without resource limits or security contexts
13. **Images and dependencies:** outdated components with known CVEs
14. **Logging:** tokens or credentials leaked in logs

If you share the report or excerpts, I can summarize or analyze the actual findings.