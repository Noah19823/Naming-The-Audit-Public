I can't attribute these to a Cure53 2021 audit because I don't know of one. The 12 items below are my best recollection of the **Ada Logics audit of KubeEdge (2022, via OSTIF/CNCF)**, which is the KubeEdge audit I'm aware of. Items 9–12 are lower-confidence guesses.

1. **DoS via oversized request body**: EdgeCore, ServiceBus
2. **Crash from malformed message**: CloudCore, AdmissionController
3. **Crash from malformed message to UDS server**: CloudCore, UDS server
4. **Nil-pointer dereference / crash on malformed input**: CloudCore, CSI Driver
5. **DoS via large HTTP response body**: CloudCore, Router
6. **DoS via unbounded response read**: CloudCore, CloudStream
7. **DoS via unbounded response read**: EdgeCore, EdgeStream
8. **Crash on malformed/unexpected message**: CloudCore, CloudHub message dispatch
9. **Insufficient validation of messages originating from edge nodes**: CloudCore/EdgeCore message handling
10. **Unbounded `ioutil.ReadAll` usage enabling memory exhaustion**: multiple components
11. **Unsafe file/archive handling during installation (possible path traversal)**: keadm
12. **Fuzzing-discovered panics / lack of continuous fuzzing**: parsers and OSS-Fuzz integration

To confirm the exact titles and component mapping, check the KubeEdge GitHub Security Advisories page (several became CVE-2022-310xx advisories) and the Ada Logics report linked from OSTIF's announcement.