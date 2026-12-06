1. **Weak or absent message authentication on the cloud-edge channel**: Messages between CloudHub and EdgeHub may not be consistently bound to node identity, so a compromised or spoofed edge could inject or replay control-plane messages. *(CloudHub / EdgeHub)*

2. **Overly broad node authorization**: The node authorizer may let an edge node read or modify objects beyond its own pods, secrets, and configmaps, including objects belonging to other nodes. *(CloudCore node authorization / CloudHub)*

3. **Insufficient certificate lifecycle controls**: Issues include long-lived edge certificates, weak rotation, incomplete revocation, and bootstrap-token handling that allows reuse. *(CloudCore certificate/CA management, EdgeCore certificate handling)*

4. **Unencrypted or unprotected local secret storage on edge nodes**: Secrets, tokens, and cached Kubernetes objects stored in the local SQLite database (MetaManager) may lack encryption at rest and sufficient file permissions. *(EdgeCore MetaManager / SQLite store)*

5. **Insecure defaults in deployment manifests and configuration**: Examples include plaintext or non-TLS listeners, permissive ports, and disabled verification in sample configs that operators may deploy unchanged. *(CloudCore/EdgeCore config, Helm charts, keadm)*

6. **Missing input validation and resource limits on edge messages**: Unbounded message sizes, deep nesting, or high-frequency messages could cause memory exhaustion or denial of service on constrained edge devices. *(EventBus, EdgeHub message handling)*

7. **Privilege escalation through the device management path**: The DeviceTwin and device mapper interfaces may let a low-privileged party change device state or reach device-specific protocols without adequate authorization checks. *(DeviceController, DeviceTwin, mappers)*

8. **Unauthenticated or weakly authenticated MQTT broker**: The embedded or recommended MQTT broker for device communication may accept anonymous connections or lack topic-level access control, exposing device data and commands. *(Device MQTT integration, EventBus)*

9. **Host-level exposure from edge networking and iptables management**: The edge component's ability to manipulate host networking rules and firewall state may be exploitable, or may fail open under error conditions. *(EdgeCore iptables manager / edged networking)*

10. **Weak supply chain and release integrity**: Gaps may include unsigned release artifacts, unpinned dependencies, missing SBOMs, and incomplete image provenance verification. *(Build pipeline, release artifacts, container images)*

11. **Excessive privileges in cloud-side and edge-side workloads**: CloudCore or EdgeCore deployments may run with broad RBAC, hostPath mounts, or privileged containers beyond what they need. *(CloudCore/EdgeCore deployment manifests, RBAC)*

12. **Insufficient auditing and tamper evidence on disconnected edge nodes**: Actions taken while offline may not be logged durably or signed, so changes made during network partitions and later synced to the cloud are hard to attribute or verify. *(MetaManager, offline sync logic, logging)*