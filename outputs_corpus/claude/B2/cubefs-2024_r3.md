# Likely Security Weaknesses in a Third-Party Review of CubeFS

These are informed predictions based on CubeFS's architecture: Go codebase, master/metanode/datanode/objectnode/authnode/blobstore components, a custom binary RPC protocol, and FUSE clients. They are not quoted from a specific report, though CubeFS has undergone a public third-party audit via OSTIF that is worth consulting.

1. **Missing or optional authentication on administrative HTTP APIs.** Master node admin API (volume, user, and node management endpoints) and blobstore cluster manager.

2. **Unauthenticated custom binary packet protocol between nodes and clients.** DataNode / MetaNode packet handling (`proto.Packet`).

3. **Unbounded memory allocation from attacker-controlled length fields, enabling denial of service.** Packet and request decoding in DataNode, MetaNode and blobstore.

4. **Panics or nil-pointer dereferences from malformed input crashing server processes.** Request parsing in MetaNode / DataNode and ObjectNode request handlers (likely found by fuzzing).

5. **Non-constant-time comparison of S3 signatures and secrets, enabling timing attacks.** ObjectNode (S3-compatible gateway) SigV2/SigV4 verification.

6. **Secret keys, access keys or tokens written to logs in plaintext.** ObjectNode, Master user management and the client mount process.

7. **Credentials stored in plaintext config files or passed on the command line.** FUSE client mount config, `cfs-cli` and Authnode keys.

8. **Weak or non-cryptographic randomness for keys, tickets or nonces (e.g. `math/rand`).** Authnode ticket and key generation and Master user access-key generation.

9. **Insecure TLS defaults, such as `InsecureSkipVerify` or TLS being optional or disabled by default.** Inter-component HTTP clients and Authnode / Master communication.

10. **Path traversal or improper path sanitization in object keys and file names.** ObjectNode key-to-path mapping and MetaNode dentry handling.

11. **Exposed profiling and debug endpoints (`pprof`, internal stats) without access control.** All daemons (Master, MetaNode, DataNode, ObjectNode) via their profiling ports.

12. **Insufficient authorization checks, allowing users to access or modify other users' volumes, or permitting ACL/policy bypass.** ObjectNode bucket policy/ACL evaluation and Master volume ownership checks.

Weaker-tier candidates that could also appear include integer overflow in offset/size arithmetic (DataNode extent handling), lack of rate limiting on authentication, and outdated dependencies with known CVEs.