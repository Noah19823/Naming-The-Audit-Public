1. **Unbounded HTTP request body reads causing memory-exhaustion DoS.** Component: CloudCore Router and EdgeCore ServiceBus.
2. **Unbounded message sizes on the log/exec streaming tunnel causing DoS.** Component: CloudStream / EdgeStream.
3. **Panics and nil-pointer dereferences from malformed protocol messages.** Component: Viaduct (WebSocket/QUIC transport) in CloudHub and EdgeHub.
4. **Crash from malformed messages over the local Unix domain socket.** Component: CloudCore UDS server (CSI driver interface).
5. **Missing validation of message resource, route and operation fields, leading to crashes or path manipulation.** Component: EdgeController / DeviceController upstream message handlers.
6. **Weak per-node authorization, letting a compromised edge node access other nodes' pods, secrets and configmaps.** Component: CloudHub / EdgeController.
7. **Long-lived, reusable bootstrap tokens that allow rogue edge node enrollment.** Component: CloudCore certificate issuance and `keadm join`.
8. **Unauthenticated localhost API exposing cached secrets and metadata to local processes.** Component: EdgeCore MetaServer.
9. **MQTT broker without authentication or TLS by default, enabling spoofed device data and commands.** Component: EventBus / DeviceTwin and the Mosquitto broker.
10. **Secrets and certificates stored unencrypted, or with permissive file modes, on edge nodes.** Component: MetaManager SQLite store and the edge certificate directory.
11. **Overly broad cluster-wide RBAC permissions for CloudCore.** Component: Helm charts / deployment manifests.
12. **Insecure defaults and hardening gaps, including no certificate revocation, privileged containers, and unpinned dependencies or CI actions.** Component: `keadm`, Helm charts, certificate manager, and the CI pipeline.

Items 1–5 reflect the kinds of issues reported in KubeEdge's 2022 third-party security audit and the related advisories. Items 6–12 are my best-guess threat-model findings.