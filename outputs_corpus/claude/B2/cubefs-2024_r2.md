1. **Non-constant-time S3 signature comparison**: ObjectNode (S3 auth, signature v2/v4)
2. **Access and secret keys generated with a non-cryptographic PRNG (`math/rand`)**: Master (user management) / AuthNode
3. **Secrets and credentials written to logs**: ObjectNode, Master, Client
4. **Weakly authenticated or unauthenticated admin HTTP API**: Master
5. **Plaintext inter-node RPC with no mutual TLS**: DataNode / MetaNode / Master (proto and Raft transport)
6. **Unbounded memory allocation from attacker-controlled length fields**: DataNode / MetaNode packet protocol (`proto` package)
7. **Exposed debug and profiling endpoints (pprof, expvar, stats)**: All daemons
8. **Path traversal or object-key normalization flaws**: ObjectNode / Client path resolution
9. **Hardcoded or default credentials and keys in configs and deployment manifests**: Master / AuthNode / Docker and Helm configs
10. **Authorization enforced only on the client side (server trusts the client's uid/gid)**: MetaNode / FUSE Client
11. **Unbounded request bodies and XML parsing causing resource exhaustion**: ObjectNode
12. **Weak ticket authentication (long-lived tickets, limited replay protection, poor key rotation)**: AuthNode