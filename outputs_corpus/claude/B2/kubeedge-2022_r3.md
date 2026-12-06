1. **Unbounded HTTP request body reads causing memory-exhaustion DoS**: CloudCore Router / EdgeCore ServiceBus
2. **Unbounded reads in the tunnel/stream server enabling memory exhaustion**: CloudStream / EdgeStream
3. **Nil pointer dereference on malformed messages crashing the process**: CloudHub / UpstreamController
4. **Missing message type and size validation causing panics**: Viaduct (WebSocket/QUIC transport library)
5. **Insufficient node-scoped authorization, letting a compromised edge node access other nodes' pods, secrets and configmaps**: CloudHub / MetaManager / node authorizer
6. **Overly broad or long-lived bootstrap tokens with weak rotation and revocation**: CloudCore certificate/token service (keadm join flow)
7. **Weakly authenticated local endpoint exposing the Kubernetes API to any local process**: EdgeCore MetaServer
8. **Secrets cached in plaintext in the local SQLite store**: EdgeCore MetaManager (edge database)
9. **Unbounded reads and missing input validation in the CSI proxy path**: CloudCore CSI Driver
10. **Insecure MQTT defaults (anonymous access, no TLS) enabling device message spoofing**: EventBus / MQTT broker / Mappers
11. **Path traversal and symlink risks when downloading or extracting binaries and certificates**: keadm installer / NodeUpgradeJob
12. **Excessive RBAC privileges and privileged host access in default deployments**: CloudCore Helm chart / EdgeCore deployment manifests