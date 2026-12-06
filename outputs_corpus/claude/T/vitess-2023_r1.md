# Vitess Security Audit (Ada Logics, 2023): Best-Guess Findings

**Caveat:** Only items 1 and 2 are ones I'm fairly confident about. Items 3–12 are educated guesses and may not match the actual report. Please verify against the official report published via CNCF/OSTIF before relying on or citing this list.

1. **Keyspace names with special characters (e.g. "/") break tablet listing (CVE-2023-29194).** Component: VTAdmin / topology server (keyspace creation). *(High confidence)*

2. **Shard names with special characters cause errors or denial of service (CVE-2023-29195).** Component: vtctld / VTAdmin / topology. *(Medium-high confidence)*

3. **Insufficient input validation of user-supplied keyspace and shard identifiers.** Component: vtctld gRPC API / vtctldclient. *(Medium confidence)*

4. **Path traversal via unsanitized names used in backup file paths.** Component: file backup storage (go/vt/mysqlctl/filebackupstorage). *(Low-medium confidence)*

5. **Unsafe archive extraction ("zip slip") during restore.** Component: backup/restore engine (builtin backup engine decompression). *(Low confidence)*

6. **Nil-pointer dereference panic on malformed SQL found by fuzzing.** Component: SQL parser (go/vt/sqlparser). *(Medium confidence)*

7. **Index out-of-range panic when parsing malformed packets, found by fuzzing.** Component: MySQL protocol / binlog event parsing (go/mysql). *(Medium confidence)*

8. **Excessive memory allocation from attacker-controlled length fields.** Component: MySQL wire protocol handling (go/mysql). *(Low-medium confidence)*

9. **Insecure defaults: TLS not enforced between components.** Component: VTGate / vttablet / gRPC configuration. *(Low confidence)*

10. **Missing or weak authorization on administrative HTTP endpoints.** Component: VTAdmin API / vtctld web UI. *(Low confidence)*

11. **Sensitive information exposed via debug and status pages.** Component: vttablet / VTGate debug HTTP handlers (/debug/*). *(Low confidence)*

12. **CI/supply-chain hardening: unpinned GitHub Actions and dependencies.** Component: build and release pipeline (GitHub workflows). *(Low confidence)*

**Note:** The actual report may contain a different number of findings, and its severity ratings and exact titles likely differ from those above.