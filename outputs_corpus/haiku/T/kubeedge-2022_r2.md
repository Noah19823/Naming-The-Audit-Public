I don't have reliable recall of the individual findings in the Ada Logics report, so I can't give you its actual 12 items without risking fabrication. Below is a list of 12 plausible security review areas for KubeEdge's architecture. These are **not** findings from the report. Treat them as a checklist for what to look for, and verify against the real report.

1. **Cloud-edge channel authentication**: CloudHub/EdgeHub. Verify certificate validation and token bootstrap for edge node registration.
2. **Certificate rotation and revocation**: CloudCore certificate handling. Check expiry, rotation, and whether revoked edge nodes are rejected.
3. **Unauthenticated or weakly protected admission endpoints**: CloudCore admission webhooks. Check that they require TLS and authenticated callers.
4. **Insufficient input validation in device CRDs**: DeviceController. Check that device model and instance specs are validated before use.
5. **Device twin update trust boundary**: Device Twin module. Check whether edge-reported twin state can overwrite cloud-authoritative fields.
6. **Unsafe deserialization of messages**: CloudHub/EdgeHub message handling. Check parsing of untrusted JSON or protobuf payloads for size limits and type confusion.
7. **Missing message size limits**: EdgeHub WebSocket/QUIC transport. Check for memory exhaustion from oversized frames.
8. **Metadata service exposure**: MetaServer on the edge. Check whether the local API is reachable beyond localhost and whether it enforces access control.
9. **Privilege escalation via edge workloads**: edged / container runtime integration. Check pod security defaults and host path or privileged mounts.
10. **Insecure default configuration**: keadm and default manifests. Check for permissive RBAC, open ports, or disabled TLS in installation defaults.
11. **Command injection in installation tooling**: keadm. Check shell invocations that include user-supplied values.
12. **Edge mesh traffic protection**: EdgeMesh. Check encryption and authentication of service-to-service traffic between edge nodes.

To get the actual findings, check the CNCF or KubeEdge documentation for the Ada Logics report, or paste its text here and I'll extract the 12 items with titles and affected components.