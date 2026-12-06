1. **HTTP/1.1 request smuggling** via inconsistent `Transfer-Encoding`/`Content-Length` handling: `jetty-http` (`HttpParser`)
2. **URI parsing differentials** (authority, userinfo, path parameters) between Jetty and upstream proxies: `jetty-http` (`HttpURI`)
3. **Ambiguous or encoded path segments** (`%2e`, `%2f`, `..;`) bypassing security constraints or exposing `WEB-INF`: `jetty-http` (`UriCompliance`) / `jetty-server` (`ContextHandler`)
4. **HTTP/2 stream abuse DoS** (rapid reset, `CONTINUATION` flood, `SETTINGS`/`PING` flood): `jetty-http2` (server session)
5. **Unbounded HPACK/QPACK header table or header-list size** causing memory exhaustion: `jetty-http2-hpack` / `jetty-http3-qpack`
6. **WebSocket permessage-deflate decompression bomb**: `jetty-websocket` (`PerMessageDeflateExtension`)
7. **Multipart parsing DoS** (unlimited parts, field sizes, temp files): `MultiPartFormInputStream` / `MultiPartParser`
8. **Lenient cookie parsing** enabling cookie smuggling or injection: `jetty-http` (`CookieCutter` / `RFC6265CookieParser`)
9. **Spoofable client IP** via `X-Forwarded-For`/`Forwarded` headers without trusted-proxy checks: `jetty-server` (`ForwardedRequestCustomizer`)
10. **SSRF and hop-by-hop header injection** in proxying: `jetty-proxy` (`ProxyServlet` / `ProxyHandler`)
11. **Weak default TLS hostname verification** for client connections: `jetty-client` / `SslContextFactory.Client`
12. **Weak default TLS protocols or ciphers and missing SNI host checks**: `SslContextFactory.Server` / `SecureRequestCustomizer`
13. **Reflected XSS in error pages or directory listings**: `jetty-server` (`ErrorHandler`, `ResourceService`)
14. **Symlink or alias traversal** serving files outside the base resource: `jetty-server` (`ResourceHandler`, `AllowedResourceAliasChecker`)
15. **Unsafe Java deserialization of persisted session data**: `jetty-session` (`FileSessionDataStore`, `JDBCSessionDataStore`)
16. **Session fixation or weak session ID handling**: `jetty-session` (`DefaultSessionIdManager`) / `jetty-security`
17. **Authentication weaknesses** (Digest nonce reuse, FORM login open redirect, timing-unsafe credential comparison): `jetty-security` (`DigestAuthenticator`, `FormAuthenticator`, `Credential`)
18. **Request-body decompression bomb and BREACH-style response compression issues**: `jetty-server` (`GzipHandler` / `CompressionHandler`)
19. **Command or argument injection and environment leakage via CGI**: `jetty-ee*-servlets` (`CGI` servlet)