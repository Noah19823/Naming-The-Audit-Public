Here are 12 findings, numbered 1 to 12. Items 1–8 match the CVEs KubeEdge disclosed after the audit (CVE-2022-31071 to CVE-2022-31080) fairly well. Items 9–12 are less certain. Please verify against the original Ada Logics report (July 2022).

1. **Denial of service via unbounded HTTP request body**: CloudCore Admission Webhook
2. **Crash from malformed message (missing type checks / nil dereference)**: CloudCore UpstreamController
3. **Crash from malformed message on the Unix domain socket**: CloudCore UDS server
4. **Crash from malformed message in CSI driver handling**: CloudCore CSI Driver
5. **Denial of service via very large response body**: CloudCore Router
6. **Denial of service via very large stream message (no size limit)**: CloudStream / EdgeStream
7. **Denial of service via HTTP request with a very large body**: EdgeCore ServiceBus
8. **Crash from malformed message during message processing**: EdgeCore Edged / MetaManager
9. **Unbounded reads of untrusted network input, enabling memory exhaustion**: CloudHub / EdgeHub
10. **Possible path traversal ("zip slip") during archive extraction**: keadm installer
11. **Downloaded artifacts not integrity-verified (no checksum or signature check)**: keadm installer
12. **HTTP clients and servers created without timeouts**: keadm and EdgeCore HTTP utilities