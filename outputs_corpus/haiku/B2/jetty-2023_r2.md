1. **HTTP request smuggling via parser discrepancies**: Inconsistent handling of Content-Length, Transfer-Encoding, and malformed chunked encoding between the HTTP parser and front-end proxies. *(jetty-http: HttpParser, HttpGenerator)*

2. **HTTP/2 resource exhaustion (stream and frame flooding)**: Insufficient limits on concurrent streams, reset frequency, SETTINGS changes, and control frames allow CPU and memory exhaustion. *(jetty-http2: HTTP/2 session and stream management)*

3. **Incomplete header and field size limits**: Header count, total size, and per-field limits are not uniformly enforced across protocol versions, enabling memory pressure. *(jetty-http: HttpConfiguration, HttpParser)*

4. **Path normalization and canonicalization inconsistencies**: Differences between raw URI parsing, decoding, and servlet path mapping can allow constraint bypass or access to unintended resources. *(jetty-http: HttpURI; jetty-server: ServletContextHandler, ServletHandler)*

5. **Security constraint bypass via path mapping edge cases**: Case sensitivity, path parameters (`;`), trailing dots/slashes, and mapping precedence can circumvent authorization rules. *(jetty-security: ConstraintSecurityHandler, SecurityHandler)*

6. **Symlink and alias traversal in static resource serving**: Alias checking and canonical path validation may be incomplete for symbolic links, case-insensitive filesystems, or mounted resources. *(jetty-server: ResourceHandler, AliasCheck; jetty-util: Resource)*

7. **Multipart parsing denial of service**: Excessive part counts, unbounded temp file creation, and weak size enforcement in multipart form handling. *(jetty-server: MultiPartFormInputStream, MultiPartConfig)*

8. **Cookie parsing inconsistencies and weak defaults**: Lenient parsing of malformed cookies and missing secure defaults for flags such as HttpOnly and SameSite. *(jetty-http: CookieCutter, HttpCookie; jetty-server: SessionHandler)*

9. **Session ID entropy and fixation risk**: Session identifiers may not be regenerated on authentication in every code path, and entropy depends on the configured SecureRandom provider. *(jetty-server: SessionHandler, DefaultSessionIdManager)*

10. **Unsafe session persistence and deserialization**: Persisted or clustered session data using Java serialization can enable gadget-chain attacks if the backing store is writable by an attacker. *(jetty-server: session data stores, JDBC/file session stores)*

11. **Forwarded header trust misconfiguration**: Blind trust of X-Forwarded-For, X-Forwarded-Proto, and Host headers enables IP spoofing, authorization bypass, and cache poisoning. *(jetty-server: ForwardedRequestCustomizer, ProxyProtocol handling)*

12. **Host header and virtual host validation gaps**: Missing or permissive host validation can enable password-reset poisoning and cache confusion in shared deployments. *(jetty-server: VirtualHost handling, Request.getServerName)*

13. **WebSocket origin validation and message size controls**: Missing origin checks enable cross-site WebSocket hijacking, and default max message sizes may be too permissive. *(jetty-websocket: server upgrade handling, WebSocket policy)*

14. **Error handling and verbose stack trace disclosure**: Default error pages and dump handlers can expose internal paths, versions, configuration, and stack traces. *(jetty-server: ErrorHandler, DumpHandler)*

15. **Unauthenticated management and statistics endpoints**: JMX, statistics, and debug handlers exposed without strong authentication or network restriction reveal internal state or permit control. *(jetty-jmx, jetty-server: StatisticsHandler, module configuration)*

16. **Insecure defaults in distribution and demo content**: Shipped demo webapps, unnecessary modules, and permissive default realm or user configurations increase attack surface if not removed. *(jetty-home: start.ini, modules, demo-base)*

17. **Hot deployment and webapp directory scanning risks**: Auto-deploy from a writable directory allows an attacker with file write access to load arbitrary code. *(jetty-deploy: DeploymentManager, WebAppProvider)*

18. **Log injection and sensitive data in request logs**: Unsanitized request fields permit CRLF or log forgery, and logs may capture credentials or tokens in query strings. *(jetty-server: CustomRequestLog, RequestLog formatting)*

19. **TLS configuration and cryptographic defaults**: Legacy protocols or weak cipher suites may remain enabled, and certificate validation or client-auth settings may be weakened in the SSL context factory. *(jetty-util-ssl: SslContextFactory; jetty-client: SslClientConnectionFactory)*