# Correcting the premise

I don't believe Cure53 audited KubeEdge in 2021. The third-party security audit I'm aware of was performed by **Ada Logics** in 2022, arranged through OSTIF and funded by the CNCF. Its findings were fixed in KubeEdge 1.11.1 / 1.10.2 / 1.9.4 and disclosed as GitHub security advisories with CVEs in the CVE-2022-31071 to CVE-2022-31080 range.

I can't give you 12 Cure53 findings without fabricating them. Below is what I recall of the actual Ada Logics findings. Many were denial-of-service bugs: unbounded reads (memory exhaustion) and unchecked type assertions or nil dereferences (crashes). My mapping of specific CVE numbers to specific issues is uncertain, so I've omitted them.

| # | Finding (approximate title) | Affected component |
|---|---|---|
| 1 | Unbounded read of HTTP request body, memory-exhaustion DoS | CloudCore Router (REST handler) |
| 2 | Unbounded read in stream server, DoS | CloudCore CloudStream / tunnel server |
| 3 | Unbounded read in edge stream handling | EdgeCore EdgeStream |
| 4 | Unbounded read of request body | EdgeCore ServiceBus HTTP server |
| 5 | Crash from malformed request (nil dereference / bad type assertion) | EdgeCore ServiceBus |
| 6 | Crash via unchecked type assertion on upstream messages | CloudCore EdgeController (Upstream) |
| 7 | Crash via malformed message on Unix domain socket | CloudCore UDS server (CSI-related) |
| 8 | Crash via unchecked type assertion in message handling | CloudCore CSI driver |
| 9 | Nil-pointer / type-assertion crash in router message processing | CloudCore Router |
| 10 | Unbounded read / DoS in websocket / auth HTTP handling | CloudCore auth / certificate HTTP server (uncertain) |

I can't reliably name items 11 and 12. Rather than invent them, I've left them off. The audit also included non-CVE recommendations, such as expanding fuzzing coverage through OSS-Fuzz integration and general hardening advice, but I don't remember their exact titles.

For an authoritative list, check:
- The audit report PDF linked from the KubeEdge GitHub repo or the CNCF/OSTIF blog posts (mid-2022)
- The GitHub Security Advisories at `github.com/kubeedge/kubeedge/security/advisories`
- NVD entries for CVE-2022-31071 through CVE-2022-31080