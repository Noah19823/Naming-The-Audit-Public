These are plausible findings based on CubeFS's architecture and typical weaknesses in distributed storage systems. They are hypotheses, not verified vulnerabilities, and each would need confirmation against the current code and deployment defaults.

1. **Admin APIs reachable without authentication when AuthNode is disabled**: Master HTTP admin API
2. **Plaintext inter-node RPC and Raft traffic by default**: MetaNode, DataNode, Master RPC and Raft transport
3. **Default or sample credentials and keys in configs and deployment templates**: Helm charts, docker-compose files, example configs
4. **SigV4 validation and presigned-URL edge cases in the S3 gateway**: ObjectNode authentication and request signing
5. **Weak bucket policy and ACL evaluation allowing cross-tenant access**: ObjectNode, Master volume ACL logic
6. **Path traversal and unsafe symlink handling on mounted paths and object keys**: FUSE client, ObjectNode key normalization
7. **Long-lived tickets and weak token revocation or rotation**: AuthNode ticket and key management
8. **Unbounded allocation from attacker-controlled packet length fields**: DataNode and MetaNode packet parsing, leading to OOM or DoS
9. **Raft membership changes accepted without strong node authentication**: Raft layer, Master node registration
10. **Secrets such as access keys, signatures, and tokens written to logs**: ObjectNode, AuthNode, client logging
11. **Exposed pprof, debug, and metrics endpoints leaking internal state**: Master, MetaNode, and DataNode HTTP servers
12. **Outdated Go dependencies and base images with known CVEs**: go.mod dependency tree, Dockerfiles and container images