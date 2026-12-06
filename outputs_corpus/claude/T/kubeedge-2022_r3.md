# KubeEdge Security Audit (Ada Logics, 2022): Best-Recollection Findings

These are reconstructed from memory. Titles, numbering, and CVE mappings may not match the published report exactly, so verify against the report and the kubeedge/kubeedge GitHub security advisories.

1. **Unbounded HTTP request body read enables DoS.** Component: CloudCore Router (likely CVE-2022-31078)
2. **Unbounded read in stream connection handling enables DoS.** Component: CloudCore/EdgeCore Stream server (cloudstream/edgestream) (likely CVE-2022-31079)
3. **Unbounded HTTP response body read enables DoS.** Component: EdgeCore ServiceBus (likely CVE-2022-31080)
4. **Malformed HTTP request can crash the ServiceBus server.** Component: EdgeCore ServiceBus (possibly CVE-2022-31073)
5. **Malformed message can crash CloudCore through an unchecked type assertion.** Component: CloudCore CloudHub (possibly CVE-2022-31074)
6. **Unbounded read of request body in the admission webhook enables DoS.** Component: CloudCore Admission Webhook (possibly CVE-2022-31075)
7. **Malformed message to the Unix domain socket server causes a crash.** Component: CloudCore UDS server (likely CVE-2022-31076)
8. **Nil-pointer dereference or unchecked type assertion in request handling causes a crash.** Component: CloudCore CSI Driver (likely CVE-2022-31077)
9. **Malformed message from the cloud causes a panic on the edge.** Component: EdgeCore EdgeHub / MetaManager
10. **Index-out-of-range panic when parsing message resource strings.** Component: Beehive message model (shared library)
11. **No upper bound on WebSocket/QUIC message size, enabling resource exhaustion.** Component: Viaduct transport library
12. **Insufficient fuzzing and robustness testing; fuzzers and OSS-Fuzz integration recommended.** Component: Project-wide test infrastructure

The fixes were released in KubeEdge v1.9.x, v1.10.x, and v1.11.x patch releases (approximately v1.9.4, v1.10.2, and v1.11.1).