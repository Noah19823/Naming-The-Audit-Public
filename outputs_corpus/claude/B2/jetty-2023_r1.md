1. **Ambiguous URI path normalization (encoded `%2e`, `%2f`, `;` segments) allowing access-control bypass to `WEB-INF`/`META-INF`**: `HttpURI` / `URIUtil` / `ServletContextHandler`
2. **Lenient authority/host parsing enabling SSRF or open-redirect validation bypass in applications**: `HttpURI` authority parser
3. **HTTP request smuggling via lenient `Content-Length`/`Transfer-Encoding` handling**: `HttpParser` (HTTP/1.1)
4. **Cookie parsing quirks enabling cookie smuggling or injection (quoted values, legacy RFC2965 mode)**: `CookieCutter` / `RFC6265CookieParser`
5. **HPACK integer/length overflow causing excessive memory allocation**: HTTP/2 `HpackDecoder`
6. **HTTP/2 stream-reset abuse ("Rapid Reset") causing resource exhaustion**: HTTP/2 `HTTP2Session` / flow control
7. **Unbounded header list size or `SETTINGS` abuse leading to memory exhaustion**: HTTP/2 and HTTP/3 (`QPACK`) decoders
8. **Multipart parsing without enforced part-count or size limits (OOM/disk exhaustion)**: `MultiPartFormInputStream` / `MultiPartParser`
9. **CPU-expensive processing of large quality lists or many form parameters**: `QuotedQualityCSV` / `MultiMap` form decoding
10. **DoS-protection components with unbounded tracking maps that can themselves be exhausted**: `DoSFilter` / `ThreadLimitHandler`
11. **Buffer reuse across requests causing data leakage or corruption on error paths**: `GzipHandler` / `ByteBufferPool`
12. **Double-decoding of paths enabling file disclosure**: `ConcatServlet` / `WelcomeFilter` / `ResourceService`
13. **Command injection through insufficient quoting of the executable path**: `CGI` servlet
14. **Insecure temporary directory creation (predictable path, permissive permissions)**: `WebAppContext` / `WebInfConfiguration`
15. **Information disclosure and XSS in default error pages and directory listings**: `ErrorHandler` / `ResourceService`
16. **Authentication state not revalidated after token revocation, plus session fixation edge cases**: `OpenIdAuthenticator` / `SessionAuthentication`
17. **TLS handshake handling causing CPU spin or connection exhaustion on malformed or closed input**: `SslConnection` / `SslContextFactory`
18. **Permissive defaults (CORS wildcard with credentials, missing `SameSite`/`HttpOnly`/`Secure` cookie flags)**: `CrossOriginFilter` / `SessionHandler`
19. **Unbounded memory use in WebSocket message aggregation with large `maxMessageSize` defaults**: WebSocket `FrameHandler` / message aggregation