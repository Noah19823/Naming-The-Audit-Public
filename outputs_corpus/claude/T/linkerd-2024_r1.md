These are **guesses, not recollections**. I don't have reliable memory of this report's actual findings, so treat every item as unverified until you check it against the published report.

1. **Control-plane containers lack full hardening (e.g., missing seccomp/read-only root filesystem)**
   *Component:* Control-plane Helm charts / install manifests

2. **Overly permissive Kubernetes RBAC for control-plane service accounts**
   *Component:* `linkerd-destination` / `linkerd-identity`

3. **Insufficient input validation in the proxy-injection admission webhook**
   *Component:* `linkerd-proxy-injector`

4. **Unauthenticated access to dashboard or tap functionality**
   *Component:* `linkerd-viz` (dashboard, tap API)

5. **Information exposure via proxy admin/metrics endpoints or logs**
   *Component:* `linkerd2-proxy` admin server

6. **Outdated or vulnerable third-party dependencies**
   *Component:* Go (`linkerd2`) and Rust (`linkerd2-proxy`) dependency trees / CI pipeline

7. **Potential denial of service through resource exhaustion on malformed or excessive traffic**
   *Component:* `linkerd2-proxy` (HTTP/2 / protocol detection)

Please don't cite these as the audit's findings. To get the real list, check 7asecurity.com, ostif.org, the Linkerd blog, or the `linkerd/linkerd2` GitHub repository.