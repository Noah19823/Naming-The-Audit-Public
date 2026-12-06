1. **Unauthenticated or weakly authenticated administrative endpoints.** The vtctld and VTAdmin APIs and web UIs may rely on deployment-dependent auth, and misconfiguration can expose cluster-wide control. *Component: vtctld, VTAdmin (API and web UI).*

2. **Default-permissive gRPC/RPC authorization between components.** Internal service-to-service calls may trust callers based on network position or static credentials rather than enforcing per-method authorization. *Component: gRPC services across vtgate, vttablet, vtctld, topo.*

3. **Insecure or optional TLS on internal and client connections.** TLS is often opt-in, with plaintext fallbacks, weak cipher configuration, or no certificate verification options enforced by default. *Component: vtgate MySQL protocol listener, vttablet gRPC, inter-component connections.*

4. **Static and file-based credential handling.** Static auth files, plaintext passwords in config or flags, and credentials exposed via process arguments or logs are common review findings. *Component: vtgate/vttablet auth plugins (static auth, LDAP and similar), command-line configuration.*

5. **Secrets stored in or readable from the topology service.** Backup storage credentials, connection settings, or workflow metadata may be readable by anyone with topo access, and topo access controls may be weak. *Component: topo (etcd, ZooKeeper, Consul) integration.*

6. **Table ACL and query-authorization bypass through SQL parsing edge cases.** Authorization enforced on parsed statements can diverge from how MySQL interprets the same input (comments, unusual syntax, rewrites), so differential parsing is a key area to test. *Component: sqlparser, tableacl, query planner/rewriter in vtgate.*

7. **Unbounded resource consumption (denial of service).** Missing or permissive limits on result set size, query fan-out, concurrent connections, message sizes, and scatter queries let a single client degrade the cluster. *Component: vtgate query planner and executor, gRPC server configuration, connection handling.*

8. **Sensitive data exposure in logs, query streams, and debug endpoints.** Query logs, streamlog, error messages, and `/debug` or pprof endpoints can leak bound parameter values, PII, or internal topology details. *Component: streamlog, query logging, debug HTTP handlers across vttablet, vtgate, vtctld.*

9. **Unsafe handling of user-supplied DDL and online schema changes.** Online DDL and schema workflows that execute externally supplied statements or helper tools may lack sufficient validation, privilege separation, or audit trails. *Component: schema management, onlineddl, vtctld schema APIs.*

10. **Backup and restore integrity and confidentiality gaps.** Backups may be unencrypted at rest, lack integrity verification, or be restorable by callers with insufficient privilege, and cloud storage credentials may be overly broad. *Component: vtbackup, backup engines (S3, GCS, Azure, file), restore workflows.*

11. **Insecure defaults in Kubernetes deployment artifacts.** The operator and sample manifests may ship with privileged containers, broad RBAC roles, missing network policies, or unpinned images, which often matter more than application code in practice. *Component: vitess-operator, Helm charts and example Kubernetes manifests.*

12. **Supply chain and dependency exposure.** Vulnerable transitive Go and JavaScript dependencies, weak artifact signing or provenance for container images, and build pipelines with broad secrets access are typical findings. *Component: build and release pipeline, Go modules, VTAdmin frontend npm dependencies, container images.*