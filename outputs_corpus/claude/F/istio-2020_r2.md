I can't give 18 Quarkslab findings, because I'm not aware that such a report exists. Any list attributed to it would be fabricated, and invented findings in a security context could mislead audits, threat models, or reports.

Here are **18 real Istio/Envoy-related security issues from 2019**, from public advisories, not audit findings. Items 16–18 are lower confidence: they belong to the same August 2019 HTTP/2 DoS family, but I'm unsure whether Envoy/Istio were affected by each. Verify against istio.io/latest/news/security and Envoy's GitHub security advisories.

1. **CVE-2019-9900:** HTTP/1 codec accepts embedded NUL characters, enabling routing/policy bypass (Envoy data plane)
2. **CVE-2019-9901:** Missing path normalization allows authorization bypass (Envoy / Istio RBAC)
3. **CVE-2019-12243:** Authentication/authorization policy handling flaw (Pilot / authn policy)
4. **CVE-2019-12995:** Malformed JWT crashes the proxy (Istio JWT authn filter)
5. **CVE-2019-14993:** Regex in route config enables DoS (Envoy / Pilot-generated config)
6. **CVE-2019-9512:** HTTP/2 Ping Flood (Envoy HTTP/2)
7. **CVE-2019-9513:** HTTP/2 Resource Loop (Envoy HTTP/2)
8. **CVE-2019-9514:** HTTP/2 Reset Flood (Envoy HTTP/2)
9. **CVE-2019-9515:** HTTP/2 Settings Flood (Envoy HTTP/2)
10. **CVE-2019-9518:** HTTP/2 Empty Frames Flood (Envoy HTTP/2)
11. **CVE-2019-15226:** Excessive CPU use from header processing, causing DoS (Envoy)
12. **CVE-2019-18817:** Infinite loop with `continue_on_listener_filters_timeout` (Envoy listener)
13. **CVE-2019-18801:** Heap overflow when upgrading HTTP/1.1 to HTTP/2 with large headers (Envoy)
14. **CVE-2019-18802:** Header whitespace handling enabling smuggling or policy bypass (Envoy HTTP/1 codec)
15. **CVE-2019-18838:** Crash from malformed requests in certain filters (Envoy)
16. **CVE-2019-9511:** HTTP/2 Data Dribble (HTTP/2 implementations; Envoy applicability uncertain)
17. **CVE-2019-9516:** HTTP/2 0-Length Headers Leak (HTTP/2 implementations; Envoy applicability uncertain)
18. **CVE-2019-9517:** HTTP/2 Internal Data Buffering (HTTP/2 implementations; Envoy applicability uncertain)

For actual third-party audit findings, the **NCC Group (2020)** and **Ada Logics (2022–2023)** Istio audit reports are public. I'm happy to help you work through either one.