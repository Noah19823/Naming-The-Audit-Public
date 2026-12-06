# 12 Likely Security Weaknesses in a Third-Party Review of Vitess

These are informed predictions based on Vitess's architecture and the kinds of findings typical for distributed Go database middleware. Some overlap with publicly disclosed issues, such as the 2023 OSTIF/Ada Logics audit and related CVEs.

1. **Unauthenticated debug and status HTTP endpoints** (`/debug/pprof`, `/debug/vars`, `/debug/env`, query logs). They expose internals and allow profiling-based DoS.
   *Component:* vtgate, vttablet, vtctld (shared `servenv` HTTP server)

2. **gRPC between components defaults to plaintext with no mutual authentication.** A network-adjacent attacker can issue tablet manager RPCs.
   *Component:* `servenv` gRPC layer, tabletmanager / vtctld ↔ vttablet

3. **Insufficient RBAC enforcement on mutating actions**, so read-scoped users can trigger shard or keyspace operations.
   *Component:* VTAdmin (API and RBAC module)

4. **Insufficient input validation of keyspace, shard, and tablet names**, allowing `/` or `..` characters that corrupt topo paths and create undeletable or traversing entries.
   *Component:* vtctld / vtctldclient / VTAdmin → topo server paths

5. **Path traversal ("zip-slip") when restoring backups** from manifest-supplied file names.
   *Component:* Backup/restore engines (builtinbackupengine, xtrabackupengine, file backup storage)

6. **Static authentication credentials stored and compared in plaintext**, including possible non-constant-time comparison.
   *Component:* vtgate MySQL server auth (`mysql_auth_server_static`), `go/mysql` auth plugins

7. **Unbounded memory allocation or panics in the MySQL wire-protocol parser** from malformed packets or length-encoded integers, enabling pre-auth DoS.
   *Component:* `go/mysql` (packet reading, conn handling, binlog event parsing)

8. **Parser panics, stack exhaustion, or excessive resource use on crafted SQL**, such as deep nesting or huge literals. These are typically surfaced by fuzzing.
   *Component:* `go/vt/sqlparser` and vtgate planner/evalengine

9. **Weak or missing authorization of table- and query-level ACLs** (simple ACL fallback, permissive defaults when no ACL config is present).
   *Component:* vttablet table ACL (`tableacl`) and vtgate caller ID propagation (spoofable effective caller ID)

10. **Topology server trusted implicitly.** Weak or no auth/TLS to etcd/Consul/ZooKeeper means anyone with topo write access can redirect traffic or reparent.
    *Component:* Topo server plugins (`go/vt/topo/etcd2topo`, `consultopo`, `zk2topo`)

11. **Sensitive data leakage in logs and error messages**, including bind variables, full queries, credentials in connection strings, and stack traces returned to clients.
    *Component:* vtgate/vttablet query logging, `streamlog`, error propagation

12. **Unauthenticated or CSRF-prone state-changing HTTP handlers**, such as forced reparent, throttler controls, and VTOrc recovery API.
    *Component:* VTOrc HTTP API, tablet throttler endpoints, vtctld web handlers

**Supply-chain note:** Reviews also commonly flag outdated dependencies, and in VTAdmin's web UI, missing CSP and security headers.