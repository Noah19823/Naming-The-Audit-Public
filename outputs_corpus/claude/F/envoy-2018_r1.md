# I can't list findings from that report

I'm not aware of a 2017 NCC Group security audit of Envoy. Any list of 8 findings I gave you would be invented, and fabricated vulnerabilities attributed to a real firm and project could mislead you if they ended up in a report, threat model, or citation.

## What I can say with more confidence

- **Cure53 audit (2018):** The best-known third-party Envoy audit was performed by Cure53 and funded through the CNCF. The report has been linked from the Envoy repository's security documentation. I don't recall its individual findings well enough to list them reliably.
- **Fuzzing work:** Envoy has had substantial fuzzing coverage, including OSS-Fuzz integration and later fuzzing-focused assessments, such as work by Ada Logics around 2021.

## Real Envoy vulnerabilities (not from any audit)

These are publicly disclosed CVEs. They are not findings from an NCC Group report.

1. **CVE-2019-9900:** Null characters in HTTP/1.x headers could bypass header matching. *(HTTP/1 codec)*
2. **CVE-2019-9901:** Missing path normalization allowed route or RBAC bypass. *(HTTP router / path handling)*
3. **CVE-2019-15226:** Very large header maps caused excessive CPU use (DoS). *(HTTP header map)*
4. **CVE-2019-9512 / 9513 / 9514 / 9515 / 9518:** HTTP/2 flood and DoS issues in the industry-wide 2019 disclosures. *(HTTP/2 codec)*
5. **CVE-2019-18801:** Large HTTP/2 request headers could trigger a heap overflow when proxied upstream over HTTP/1. *(HTTP/1 codec)*
6. **CVE-2019-18836:** Overload of a downstream connection's write buffer led to DoS. *(Connection/buffer management)*
7. **CVE-2020-8659:** CPU and memory exhaustion via HTTP/1.1 headers with many small fragments. *(HTTP/1 codec / buffers)*
8. **CVE-2021-28682:** Integer overflow in the HTTP/2 grpc-timeout header parsing. *(gRPC timeout handling)*

Please verify CVE details against the Envoy security advisories on GitHub or NVD before relying on them.

## How to find the actual audit material

- Check `docs/security/` in the `envoyproxy/envoy` GitHub repository.
- Look at the CNCF's published security audits.
- Check NCC Group's public research and report archive, in case a report exists that I'm unaware of.

If you have the report itself, I'm happy to help analyze or summarize it.