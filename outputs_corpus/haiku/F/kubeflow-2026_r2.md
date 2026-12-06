I still can't list the actual NCC Group findings, because I don't know them and guessing would present invented results as real. Here is a list of 14 **illustrative** security issue categories that commonly affect Kubeflow-style ML platforms. These are not findings from the NCC report, so don't cite them as such.

1. **Cross-namespace access in multi-tenant deployments**: Profile or namespace isolation gaps that let one user reach another's pipelines or artifacts. *(Central Dashboard / Profiles controller)*
2. **Overly broad RBAC roles**: Service accounts or aggregated ClusterRoles granting more permissions than needed. *(Kubeflow manifests / Profiles)*
3. **Unauthenticated or weakly authenticated API endpoints**: Internal APIs reachable without proper identity checks. *(KFP API server)*
4. **Insecure default configurations**: Permissive defaults in manifests, such as privileged containers or disabled security contexts. *(Manifests / Notebook controller)*
5. **Injection through pipeline parameters**: User-supplied pipeline inputs that reach shell commands or YAML templates unsafely. *(KFP compiler / backend)*
6. **Arbitrary code execution via untrusted pipeline components**: Components that run unvetted container images or code with cluster privileges. *(KFP executor)*
7. **Secrets exposure**: Credentials for object storage or databases mounted into pods more broadly than necessary or logged in plaintext. *(KFP / Notebooks)*
8. **Insufficient admission control**: Missing validation in mutating or validating webhooks, allowing malformed or malicious resources. *(Webhook components)*
9. **Notebook server privilege escalation**: Jupyter notebook pods with excessive host or cluster access. *(Notebook controller)*
10. **Artifact store access control gaps**: Pipeline artifacts readable across users due to shared buckets or weak path scoping. *(KFP artifact handling / MinIO integration)*
11. **Cross-site scripting in web UIs**: Unescaped user-controlled values rendered in dashboard or pipeline views. *(Central Dashboard / KFP UI)*
12. **Denial of service through resource exhaustion**: Unbounded pipeline runs, notebook spawns, or hyperparameter trials without quotas. *(Katib / KFP)*
13. **Vulnerable third-party dependencies**: Outdated base images or libraries with known CVEs. *(Container images across components)*
14. **Weak audit logging**: Security-relevant actions not recorded, hindering incident response. *(Cross-cutting)*

If you have the report or its executive summary, paste the relevant sections and I'll give you an accurate list with titles and components, or map the real findings against the categories above.