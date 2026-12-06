# 12 Likely Security Weaknesses in CubeFS

1. **Missing or weak authentication and authorization on admin HTTP APIs.** Volume, user and cluster management endpoints can be reached by anyone with network access. *Component: Master*

2. **Timing-unsafe comparison of S3 request signatures.** A non-constant-time string comparison of computed and supplied signatures enables timing side-channel attacks. *Component: ObjectNode (S3 gateway)*

3. **Timing-unsafe user password and token comparison.** *Component: Master (user management), AuthNode*

4. **Insecure randomness (`math/rand`) used to generate access keys, secret keys or tickets.** *Component: Master, AuthNode*

5. **Credentials and secret keys written to logs in plaintext.** This covers AK/SK, passwords and auth tokens in request and debug logs. *Component: Master, ObjectNode, Client, CLI*

6. **Unbounded request body reads leading to memory exhaustion (DoS).** `io.ReadAll` is called on untrusted input without size limits. *Component: Master, ObjectNode, Blobstore Access/Proxy*

7. **Unauthenticated, unencrypted inter-node RPC.** The custom packet protocol has no TLS and no mutual authentication, so a network attacker can read, inject or replay traffic. *Component: DataNode, MetaNode, Client*

8. **Path traversal through unsanitized object keys, file names or disk paths.** Sequences like `../` can escape volume or disk roots. *Component: ObjectNode, DataNode/BlobNode disk handling*

9. **Weak password storage.** Passwords are unsalted or hashed with MD5/SHA-1, and secrets are stored in plaintext in Raft and RocksDB metadata. *Component: Master user store, AuthNode keystore*

10. **Panics and nil-pointer dereferences on malformed packets or requests.** A single crafted message can crash a node. *Component: DataNode/MetaNode packet parsing, Blobstore services*

11. **Missing bounds and integer-overflow checks on extent offset, size and CRC fields.** These can cause out-of-range reads or writes and data corruption. *Component: DataNode, Blobstore BlobNode*

12. **Insecure deployment defaults.** Examples include default or hard-coded credentials in sample configs, privileged FUSE/CSI pods, `hostNetwork`, and exposed profiling (`pprof`) endpoints. *Component: Helm/CSI deployment, Console, all daemons' debug ports*

**Note:** Several of these categories match issues that were publicly disclosed after a 2023 OSTIF-sponsored audit of CubeFS. The items above are drawn from those findings plus a general threat model. Verify specific CVE and advisory details against the official CubeFS GitHub security advisories.