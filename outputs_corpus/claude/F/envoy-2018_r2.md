I can't recall an NCC Group audit of Envoy from 2017, so I have no real findings to remember. Any titles I attached to that report would be invented, and fabricated audit findings can end up cited in threat models or compliance documents as if they were real.

Here are 8 items that are **not findings from any NCC Group report**. They are the kinds of issues a 2017-era audit of Envoy would plausibly have examined, based on Envoy's architecture and on vulnerabilities later found in it. Treat them as a checklist of areas, not a recollection.

1. **Header value injection / embedded NUL handling** (HTTP/1.1 codec)
2. **Path normalization inconsistencies enabling route bypass** (HTTP connection manager / router)
3. **HTTP/2 resource exhaustion (frame floods, stream resets)** (HTTP/2 codec, nghttp2 integration)
4. **Unbounded regex evaluation causing DoS** (route and header matching)
5. **Excessive memory/CPU from large or numerous headers** (header map implementation)
6. **Insecure default TLS settings or weak certificate validation options** (TLS transport socket / SSL context)
7. **Admin interface exposed without authentication** (admin endpoint)
8. **Missing or inadequate limits on buffering and connections** (buffer management / listener and connection limits)

For actual audit findings, see the **Cure53 audit (2018)** and the **Ada Logics fuzzing audit (2021)**, both available through the CNCF security audit archive and the `envoyproxy/envoy` repository. If you can share the report you're thinking of, I can summarize its real findings.