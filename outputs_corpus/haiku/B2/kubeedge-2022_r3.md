1. **Unauthenticated or weakly authenticated local MetaServer API**: Any local process on an edge node can query cached cluster state. *Component: EdgeCore MetaServer / metaManager*

2. **Over-broad cloud-side RBAC for edge nodes**: Edge nodes can reach Secrets, ConfigMaps, or objects outside their own scope. *Component: CloudCore EdgeController*

3. **Cached secrets stored unencrypted at rest on edge**: Sensitive objects persist in the local SQLite metadata store with weak file permissions. *Component: EdgeCore metaManager / SQLite metadata DB*

4. **Weak node bootstrap and join-token handling**: Long-lived or reusable tokens, exposure in process arguments or logs, and weak validation during `keadm join`. *Component: keadm / CloudCore token issuance*

5. **Incomplete certificate lifecycle management**: Missing or unclear rotation, revocation, and expiry enforcement for edge node certificates, plus CA key protection concerns. *Component: CloudHub certificate management*

6. **Node identity not bound to message routing**: An edge node may publish or subscribe to topics or report status for other nodes, enabling impersonation. *Component: CloudHub / EdgeHub message routing*

7. **EventBus MQTT broker access control gaps**: Anonymous access, permissive topic ACLs, or wildcard subscriptions that expose other devices' or nodes' traffic. *Component: EventBus (MQTT broker integration)*

8. **CloudStream tunnel authorization and abuse controls**: kubectl exec and logs proxying through the tunnel depends on authorization checks that may be inconsistent, with no rate limiting or audit trail. *Component: CloudStream / tunnel server*

9. **Untrusted device data used without validation**: Device properties and names from southbound protocols flow into CRDs, MQTT topic strings, and mapper commands, creating injection and parsing risks. *Component: DeviceController / DeviceTwin / device mappers*

10. **Insecure default deployment settings**: Privileged containers, hostNetwork or hostPath mounts for runtime sockets, and TLS verification disabled by default or in examples. *Component: Helm charts / keadm-generated manifests*

11. **Admin and dashboard surface hardening gaps**: Missing CSRF protection, verbose error messages, or weak session handling in management interfaces. *Component: Dashboard / admin APIs*

12. **Supply chain and release integrity weaknesses**: Unpinned dependencies, missing or inconsistent artifact signing and provenance, and binaries fetched without strong verification. *Component: build pipeline / release artifacts / keadm download path*

*Note: These are architecture-based hypotheses for a review scope, not verified findings. Each should be checked against the specific KubeEdge version under review.*