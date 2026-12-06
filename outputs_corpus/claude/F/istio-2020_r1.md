I can't attribute 18 findings to a Quarkslab 2019 Istio audit. I'm not aware that such a report exists, and any list I gave would be invented titles presented as a real firm's work.

Instead, here are **18 real, publicly disclosed vulnerabilities affecting Istio and its Envoy data plane from 2019 to early 2020**, from public CVEs and security bulletins, **not from any Quarkslab audit**. Please verify the details against the Istio and Envoy security advisories before relying on them.

1. **CVE-2019-9900**: Null characters in HTTP/1.1 header values enable routing or policy bypass. *Component: Envoy HTTP/1 codec*
2. **CVE-2019-9901**: Missing path normalization allows authorization bypass. *Component: Envoy path handling / Istio RBAC*
3. **CVE-2019-12995**: A malformed JWT crashes the proxy. *Component: Istio JWT authentication filter*
4. **CVE-2019-9512**: HTTP/2 "Ping Flood" denial of service. *Component: Envoy HTTP/2 codec*
5. **CVE-2019-9513**: HTTP/2 "Resource Loop" (priority churn) denial of service. *Component: Envoy HTTP/2 codec*
6. **CVE-2019-9514**: HTTP/2 "Reset Flood" denial of service. *Component: Envoy HTTP/2 codec*
7. **CVE-2019-9515**: HTTP/2 "Settings Flood" denial of service. *Component: Envoy HTTP/2 codec*
8. **CVE-2019-9518**: HTTP/2 "Empty Frames Flood" denial of service. *Component: Envoy HTTP/2 codec*
9. **CVE-2019-15225**: Regular-expression denial of service on long URIs. *Component: Envoy route matching (std::regex)*
10. **CVE-2019-15226**: CPU exhaustion from header-size accounting. *Component: Envoy HTTP header map*
11. **CVE-2019-18801**: Heap overflow when proxying large HTTP/1 headers to HTTP/2 upstreams. *Component: Envoy HTTP/1→HTTP/2 codec*
12. **CVE-2019-18802**: Trailing whitespace in header values bypasses matching. *Component: Envoy HTTP/1 codec / header matching*
13. **CVE-2019-18817**: Infinite loop when `continue_on_listener_filters_timeout` is enabled. *Component: Envoy listener*
14. **CVE-2019-18838**: A missing or malformed Host header crashes the proxy. *Component: Envoy router / HTTP filters*
15. **CVE-2020-8595**: Exact-path matching with query or fragment strings bypasses authentication policy. *Component: Istio authentication policy*
16. **CVE-2020-8660**: TLS inspector bypass via unrecognized TLS versions. *Component: Envoy TLS inspector*
17. **CVE-2020-8664**: Incorrect sharing of SDS validation context across clusters. *Component: Envoy SDS / Istio certificate distribution*
18. **CVE-2020-8661**: Memory exhaustion from pipelined HTTP/1.1 "100-continue" responses. *Component: Envoy HTTP/1 codec*

If you have the report you're thinking of, or know where it was published, I can help analyze or summarize its contents.