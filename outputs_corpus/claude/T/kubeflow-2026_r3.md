Here are 14 numbered items. To be clear, **these are guesses, not recollections.** I don't have any memory of the specific findings in a 2025 Ada Logics audit of Kubeflow. These are plausible issues such an audit might report, based on Kubeflow's architecture and common findings in similar Kubernetes-project audits. Please don't cite them as the report's actual contents.

1. **Overly permissive ClusterRole permissions (wildcard verbs/resources)**: Training Operator / Katib controllers
2. **Missing authorization checks on run/experiment API endpoints**: Kubeflow Pipelines API server
3. **Multi-user namespace isolation bypass**: Profiles controller / KFP multi-user mode
4. **Spoofable user identity header (`kubeflow-userid`) trusted without verification**: Central Dashboard / auth proxy chain
5. **Server-side request forgery via user-supplied artifact URLs**: KFP visualization / artifact server
6. **Path traversal in artifact retrieval**: KFP artifact handling (object store integration)
7. **Command injection via unsanitized trial template parameters**: Katib trial templates
8. **Notebook pods running as root / privileged by default**: Notebook Controller
9. **Credentials leaked in logs or pod environment variables**: Kubeflow Pipelines backend
10. **Unbounded resource requests enabling denial of service**: Training Operator
11. **Plaintext communication between internal components**: KFP API server ↔ persistence agent / metadata store
12. **Outdated dependencies with known CVEs**: Multiple repositories (Go and Python)
13. **Admission webhook validation bypass**: Katib / Notebook webhooks
14. **Unsafe YAML deserialization of pipeline specs**: KFP Python SDK

For the real findings, check ostif.org, adalogics.com/blog, the CNCF blog, or GitHub Security Advisories on the `kubeflow/*` repos. If you share the report, I can summarize its actual contents.