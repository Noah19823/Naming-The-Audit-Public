# I can't reliably list findings from that report

I don't have a dependable memory of an NCC Group security audit of Kubeflow dated 2024, so I can't confirm the report exists or recall its contents. If I produced 14 titled findings, they would almost certainly be fabricated, and invented findings attributed to a named firm could mislead you if used in research, a report, or a risk assessment.

## How to find the real report

- **Kubeflow GitHub:** Check `kubeflow/community` and `kubeflow/kubeflow` for a `security/` directory or audit-related issues and PRs.
- **CNCF / OSTIF:** CNCF-funded audits are often coordinated by OSTIF and published on ostif.org and the CNCF blog. Search "Kubeflow security audit."
- **NCC Group:** NCC Group publishes many public-report PDFs on its research site.
- **Kubeflow security advisories:** These are listed in the GitHub Security tab of each Kubeflow repository (pipelines, notebooks, katib, kserve, and others).

## What I can offer instead

Below are issue classes commonly reported in Kubernetes-based ML platforms like Kubeflow. This is **not** the NCC Group finding list. It is a checklist you could compare against the real report or use for your own review.

1. Excessive RBAC permissions on controller service accounts (Notebook, Profile, and Pipelines controllers)
2. Cross-namespace and multi-tenancy isolation gaps (Profiles / KFAM)
3. Trusting user-identity headers without verification (central dashboard, Istio/oauth2-proxy configuration)
4. Missing CSRF protection in web apps (Jupyter/Volumes/Tensorboard web apps)
5. Stored or reflected XSS in UIs (Pipelines UI, central dashboard)
6. SSRF via user-supplied URLs (Pipelines artifact fetching, web app backends)
7. Pods running as root or privileged by default (notebook server images)
8. Plaintext secrets, such as MinIO or MySQL default credentials (Pipelines manifests)
9. Unauthenticated internal APIs (Pipelines API server, metadata/MLMD gRPC)
10. Insecure default TLS or Istio mTLS configuration (installation manifests)
11. Outdated dependencies and container images with known CVEs (multiple components)
12. Arbitrary code execution through pipeline or experiment specs (Katib trial templates, Pipelines)
13. Insufficient audit logging (multiple components)
14. Missing NetworkPolicies between user namespaces (installation manifests)

If you can share the actual report or a link, I can help you summarize or analyze it accurately.