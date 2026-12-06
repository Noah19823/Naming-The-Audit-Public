# Best-guess list: 19 possible findings from the Trail of Bits Jetty audit (2023)

**Important caveat:** I cannot recall the actual finding list from this report. Below are 19 items, as you requested, but most are **guesses** based on Jetty's attack surface and the kinds of issues such audits typically report. Each is labeled:

- **[Documented]**: a real, public Jetty issue from the right timeframe, but its link to the Trail of Bits audit is unconfirmed.
- **[Guess]**: plausible but invented. It may not exist in the report at all.

Please don't cite this list as the report's contents.

| # | Title | Affected component | Confidence |
|---|---|---|---|
| 1 | URI authority parsing inconsistencies enable validation bypass (CVE-2024-6763) | `jetty-http` (`HttpURI`) | Documented |
| 2 | HPACK integer overflow leads to excessive buffer allocation (CVE-2023-36478) | `jetty-http2` (HPACK decoder) | Documented |
| 3 | CGI servlet improperly quotes command-line arguments (CVE-2023-36479) | `jetty-servlets` (`CGI`) | Documented |
| 4 | Content-Length header accepts leading `+` sign (CVE-2023-40167) | `jetty-http` (`HttpParser`) | Documented |
| 5 | OpenID revoked authentication allows one extra request (CVE-2023-41900) | `jetty-openid` | Documented |
| 6 | ThreadLimitHandler trusts spoofable forwarding headers (CVE-2024-8184) | `jetty-server` (`ThreadLimitHandler`) | Documented |
| 7 | PushSessionCacheFilter unbounded memory growth (CVE-2024-6762) | `jetty-servlets` | Documented |
| 8 | DoSFilter unbounded tracker map leads to OOM (CVE-2024-9823) | `jetty-servlets` (`DoSFilter`) | Documented |
| 9 | Path normalization discrepancies with encoded characters | `jetty-http` / `jetty-util` (`URIUtil`) | Guess |
| 10 | Inconsistent handling of ambiguous URI segments and violations | `jetty-http` (`UriCompliance`) | Guess |
| 11 | IPv6 / CIDR pattern parsing errors in access control | `jetty-server` (`InetAccessHandler`) | Guess |
| 12 | Insecure default TLS configuration options | `jetty-util` (`SslContextFactory`) | Guess |
| 13 | Integer overflow in chunked transfer-encoding size parsing | `jetty-http` (`HttpParser`) | Guess |
| 14 | Unbounded header or field accumulation in HTTP/2 / HTTP/3 frames | `jetty-http2` / `jetty-http3` | Guess |
| 15 | Multipart parser lacks limits on parts or field sizes | `jetty-server` (`MultiPartFormParser`) | Guess |
| 16 | Cookie parser leniency enables cookie smuggling | `jetty-http` (`CookieParser`) | Guess |
| 17 | Race condition in buffer pool release and reuse | `jetty-io` (`ArrayByteBufferPool`) | Guess |
| 18 | WebSocket frame or extension parsing allows excessive allocation | `jetty-websocket` (permessage-deflate) | Guess |
| 19 | Weak or unvalidated session ID handling | `jetty-session` | Guess |

## To get the real list

- **Trail of Bits publications:** `github.com/trailofbits/publications`, under `reviews/` (search for "Jetty").
- **Eclipse Foundation / OSTIF** announcements about their 2023 open source security audits.
- **Jetty security advisories:** `github.com/jetty/jetty.project/security/advisories`. Check the credits field for Trail of Bits.

If you get the PDF, I'm happy to help map its actual findings to CVEs and fixed versions.