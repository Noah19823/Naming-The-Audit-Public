I can give you 19 numbered items, but I can't present them as findings from the Quarkslab report. I don't know that report's contents, and guessed titles attributed to a named audit would be fabrications that could easily get cited as fact.

Instead, here are **19 real, publicly disclosed Eclipse Jetty vulnerabilities** with their affected components. These are verifiable through CVE records and Jetty's GitHub Security Advisories, but **none is confirmed to originate from a Quarkslab audit**.

1. **CVE-2020-27216**: Local temp directory hijacking. *Component: `WebAppContext` (temp directory handling)*
2. **CVE-2021-28164**: Ambiguous `%2e` path segments expose `WEB-INF`. *Component: URI path normalization*
3. **CVE-2021-28165**: High CPU usage from a large invalid TLS frame. *Component: `SslConnection`*
4. **CVE-2021-28169**: Double-decoding allows `WEB-INF` access. *Component: `ConcatServlet` / `WelcomeFilter`*
5. **CVE-2021-34428**: Session not invalidated if an exception is thrown during invalidation. *Component: `SessionHandler`*
6. **CVE-2021-34429**: Encoded URIs bypass `WEB-INF` protection. *Component: URI / path handling*
7. **CVE-2022-2047**: Invalid URI authority parsing. *Component: `HttpURI`*
8. **CVE-2022-2048**: Resource exhaustion from invalid HTTP/2 requests. *Component: HTTP/2 server*
9. **CVE-2023-26048**: OutOfMemoryError on multipart parts without a filename. *Component: `MultiPartFormInputStream`*
10. **CVE-2023-26049**: Non-standard cookie parsing can exfiltrate cookies. *Component: `CookieCutter`*
11. **CVE-2023-36478**: HPACK integer overflow leads to excessive allocation. *Component: HTTP/2 HPACK decoder*
12. **CVE-2023-36479**: Improper quoting of command arguments. *Component: `CgiServlet`*
13. **CVE-2023-40167**: Permissive `+` prefix in Content-Length. *Component: HTTP/1.1 parser*
14. **CVE-2023-41900**: Revoked user may remain authenticated. *Component: `OpenIdAuthenticator`*
15. **CVE-2023-44487**: HTTP/2 "Rapid Reset" denial of service. *Component: HTTP/2 server*
16. **CVE-2024-22201**: HTTP/2 connection not closed under TCP congestion, causing a resource leak. *Component: HTTP/2 / `SslConnection`*
17. **CVE-2024-6762**: Unbounded memory use. *Component: `PushSessionCacheFilter`*
18. **CVE-2024-8184**: Remote DoS via `getRemote()`. *Component: `ThreadLimitHandler`*
19. **CVE-2024-9823**: OutOfMemoryError from unbounded tracking. *Component: `DoSFilter`*

To get the actual audit findings, check OSTIF's published reports, Quarkslab's publications page, and the Eclipse Foundation security blog. Jetty's advisories at github.com/jetty/jetty.project/security/advisories also credit reporters, which would show whether any of the CVEs above came from Quarkslab. If you get hold of the report, I'm glad to help analyze it.