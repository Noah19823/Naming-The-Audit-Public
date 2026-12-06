These are my best guesses, drawn from the **Ada Logics (2022)** audit of KubeEdge. I don't know of a 2021 Cure53 audit of KubeEdge, so please verify exact titles against KubeEdge's GitHub security advisories.

1. **Unbounded HTTP body read leading to denial of service.** Affected component: EdgeCore **ServiceBus**
2. **Unbounded read of WebSocket/HTTP requests.** Affected component: CloudCore **Router** module
3. **Unbounded read in stream handling.** Affected component: CloudCore **Stream server** / EdgeCore **EdgeStream**
4. **Unbounded read in Unix domain socket handling.** Affected component: CloudCore **UDS server** (CSI driver path)
5. **Unbounded read of HTTP requests.** Affected component: EdgeCore **Edged**
6. **Unbounded read during connection setup.** Affected component: CloudCore **CloudHub**
7. **Nil-pointer dereference on malformed admission review, crashing the component.** Affected component: CloudCore **AdmissionController** (admission webhook)
8. **Nil-pointer dereference on a malformed message.** Affected component: CloudCore **Router**
9. **Crash on a malformed message.** Affected component: EdgeCore **ServiceBus**
10. **Panic on crafted input in message processing.** Affected component: EdgeCore **MetaManager / EdgeHub**
11. **Missing message size limits in the transport layer.** Affected component: **Viaduct** (WebSocket/QUIC between CloudHub and EdgeHub)
12. **Weak validation in token-based node join and certificate issuance.** Affected component: **keadm** / CloudCore certificate service