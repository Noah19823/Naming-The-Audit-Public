I can't list 19 findings from the Quarkslab report, because I don't reliably recall them and any list I wrote would look authoritative while being partly invented. Below are 19 Jetty security areas that are commonly scrutinized. **They are not findings from the audit, and I can't confirm whether any of them appear in it.**

1. **HTTP/1.1 request smuggling**: HTTP parser (`jetty-http`), handling of Content-Length and Transfer-Encoding conflicts
2. **HTTP/2 denial of service**: HTTP/2 stream and frame handling (`jetty-http2`), rapid stream reset and flood patterns
3. **HTTP/3 and QUIC handling**: QUIC/HTTP/3 modules (`jetty-quic`, `jetty-http3`)
4. **Path traversal in static resources**: `ResourceHandler` and resource-base resolution (`jetty-server`)
5. **Archive extraction issues**: Zip/JAR resource handling, including "zip slip" and nested archive access (`jetty-util`, `jetty-ee*`)
6. **Multipart parsing DoS**: multipart form parsing (`jetty-server`, `jetty-ee*`), part count and size limits
7. **Cookie parsing**: `CookieCutter` and Set-Cookie generation (`jetty-http`)
8. **Session fixation and session ID handling**: `SessionHandler` (`jetty-server`)
9. **Session persistence deserialization**: session stores such as JDBC, file, and NoSQL backends (`jetty-nosql`, `jetty-session`)
10. **Gzip/compression bombs**: `GzipHandler` and request decompression (`jetty-server`)
11. **WebSocket frame and message handling**: WebSocket implementation (`jetty-websocket`), frame size and fragmentation limits
12. **Header size and count limits**: HTTP parser limits, resulting in memory exhaustion (`jetty-http`)
13. **Forwarded header trust**: `ForwardedRequestCustomizer` and `X-Forwarded-*` handling (`jetty-server`)
14. **CORS policy enforcement**: `CrossOriginHandler` and `CrossOriginFilter` (`jetty-ee*`, `jetty-server`)
15. **TLS configuration defaults**: `SslContextFactory` cipher and protocol defaults (`jetty-util-ajax` / `jetty-util`)
16. **Digest authentication weaknesses**: `DigestAuthenticator` (`jetty-security`)
17. **Log injection (CRLF)**: request logging and `RequestLog` formatting (`jetty-server`)
18. **Thread pool exhaustion**: `QueuedThreadPool` behavior under slowloris-style connections (`jetty-util`, `jetty-io`)
19. **JNDI and deployment descriptor injection**: JNDI lookups and `web.xml`/`jetty-web.xml` processing (`jetty-plus`, `jetty-jndi`)

To check which of these the audit actually covered, use the Jetty security page, Quarkslab's publications page, or the 2022 Jetty security advisories and changelogs. If you paste sections of the report here, I can extract the real findings, titles, and affected components.