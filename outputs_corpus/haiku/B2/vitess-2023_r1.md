1. **Default or weak authentication in example and quickstart configs**: Static auth files and unauthenticated gRPC/HTTP endpoints carried into production. *Component: vtctld, vtgate, vtadmin, example deployment configs*

2. **Insufficient TLS enforcement on internal gRPC channels**: Plaintext fallback or optional mutual TLS between vtgate, vttablet, and vtctld, allowing interception or impersonation inside the cluster. *Component: gRPC transport, vttablet, vtgate, vtctld*

3. **Overly permissive table ACLs and query-level authorization gaps**: Table ACL rules can be bypassed through unusual SQL syntax, comments, or routing paths that skip the check. *Component: tableacl, vtgate planner, vttablet query engine*

4. **SQL injection via query rewriting and parser edge cases**: Mismatches between the Vitess SQL parser and MySQL's grammar can let crafted input alter query semantics after sanitization or rewriting. *Component: sqlparser, vtgate planner, query rewriting*

5. **Unsafe handling of user-supplied VSchema and DDL**: Accepting unvalidated VSchema or DDL can expose sharding metadata or enable destructive schema operations without adequate authorization. *Component: vtctld, VSchema management, Online DDL (vreplication-based schema changes)*

6. **Insufficient authorization on administrative operations**: Destructive vtctl commands (e.g., reparenting, deleting tablets, dropping keyspaces) lack fine-grained RBAC or audit trails. *Component: vtctld, vtctlclient, vtadmin*

7. **Secrets exposure in configuration and logs**: Database credentials, backup storage keys, and topology store credentials may appear in command-line flags, environment variables, debug endpoints, or logs. *Component: vttablet, vtgate, backup/restore subsystem, logging*

8. **Unauthenticated or overexposed debug and status endpoints**: Diagnostic HTTP handlers (pprof, debug vars, health pages, topology dumps) reveal sensitive internals or allow resource exhaustion when reachable. *Component: vttablet, vtgate, vtctld HTTP servers*

9. **Denial-of-service via unbounded resource consumption**: Missing or weak limits on query result size, connection counts, or request payload size enable memory exhaustion or pool starvation from a single client. *Component: vtgate, vttablet connection pool, gRPC server configuration*

10. **Weak isolation and trust boundaries in the topology service**: The topology store (etcd, ZooKeeper, Consul) is trusted implicitly, and access controls or encryption on it are often left to operators, so compromise of topo grants full cluster control. *Component: topo implementations, topology access layer*

11. **Insecure backup and restore pipeline**: Backups may be unencrypted at rest, stored with overly broad bucket permissions, or restored without integrity verification, enabling data disclosure or tampering. *Component: backup/restore (xtrabackup integration, S3/GCS/Azure backup engines)*

12. **Supply chain and deployment hardening gaps**: Container images, Helm charts, and Kubernetes operator manifests may run as root, lack pod security contexts or network policies, and pin dependencies loosely. *Component: Docker images, vitess-operator, Helm charts, CI/CD pipeline*