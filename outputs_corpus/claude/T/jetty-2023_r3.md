# Trail of Bits Audit of Eclipse Jetty (2023): Reconstructed Findings

I can't reliably reproduce the 19 findings from this report. I'm fairly confident Trail of Bits audited Jetty around 2023, and several Jetty CVEs from that year are commonly associated with it. Beyond those, I don't have dependable recall of the full table. I've given 19 entries as requested, but many are guesses and should not be cited. Check them against the published report, which should be in the Trail of Bits publications repo on GitHub and in the Jetty GitHub security advisories.

**Higher confidence (corresponding Jetty CVEs/advisories exist; their link to the audit is likely but unverified):**
1. Integer overflow in HPACK header size accounting (`MetaDataBuilder.checkSize`). Component: HTTP/2 HPACK (CVE-2023-36478)
2. `Content-Length` header values with a leading `+` accepted, enabling request smuggling. Component: HTTP/1.1 parser (CVE-2023-40167)
3. Improper quoting of command arguments in `CgiServlet`, enabling command injection. Component: `jetty-servlets` CGI (CVE-2023-36479)
4. OpenID authentication not re-validated after revocation or expiry. Component: `jetty-openid` (CVE-2023-41900)

**Medium/low confidence (plausible themes, uncertain whether they appear in this report):**

5. XML parser not hardened against external entities (XXE). Component: `jetty-xml` `XmlParser`
6. Inconsistent URI and path normalization between components. Component: `HttpURI` / `URIUtil`
7. Huffman decoding edge-case and bounds issues. Component: HPACK Huffman decoder
8. Cookie parsing inconsistencies with quoted values. Component: cookie parser
9. Unbounded resource usage in multipart parsing. Component: `MultiPartFormInputStream`
10. HTTP/2 stream or settings handling enabling DoS. Component: `http2-common`
11. Lenient header parsing (whitespace or obs-fold) leading to desync. Component: `HttpParser`
12. Potential path traversal or alias-check bypass. Component: `ResourceService` / `AliasCheck`
13. Weak default TLS configuration options. Component: `SslContextFactory`
14. Integer overflow or unchecked arithmetic in buffer handling. Component: `BufferUtil` / `ByteBufferPool`
15. Missing limits on WebSocket frame or message size. Component: `jetty-websocket`
16. Gzip decompression bomb handling. Component: `GzipHandler` / `GzipHttpInputInterceptor`
17. Information leakage in error pages or stack traces. Component: `ErrorHandler`
18. Race conditions in session handling. Component: `jetty-server` sessions
19. Code-quality and robustness issues found by fuzzing (unchecked exceptions). Component: multiple parsers

If you can share the report or its findings table, I can help summarize, classify, or map the findings to CVEs and fixed versions.