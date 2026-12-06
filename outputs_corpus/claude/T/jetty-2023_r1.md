# Eclipse Jetty: Trail of Bits Audit (2023), Best-Guess Findings

These are best guesses, not a verified reproduction of the report. Items 1–10 are real Jetty vulnerabilities, but their attribution to this audit is uncertain. Items 11–19 are plausible findings for these components, not specific recollections. Please check them against the published report in the Trail of Bits publications repository on GitHub.

1. **Integer overflow in HPACK header decoding (CVE-2023-36478).** Component: jetty-http2, HPACK decoder.
2. **URI authority parsing inconsistency enabling SSRF/open redirect (CVE-2024-6763).** Component: HttpURI.
3. **Content-Length header accepts "+" sign, enabling request smuggling (CVE-2023-40167).** Component: HttpParser (HTTP/1.1).
4. **Command injection via improper quoting in CGI handling (CVE-2023-36479).** Component: CgiServlet.
5. **Quoted cookie values swallow subsequent cookies (CVE-2023-26049).** Component: CookieCutter (cookie parser).
6. **Out-of-memory via large multipart parts without filename (CVE-2023-26048).** Component: MultiPartFormInputStream.
7. **Revoked OpenID tokens remain valid in existing sessions (CVE-2023-41900).** Component: OpenIdAuthenticator.
8. **Remote IP extraction flaw enabling DoS (CVE-2024-8184).** Component: ThreadLimitHandler.
9. **Unbounded resource growth in session push cache (CVE-2024-6762).** Component: PushSessionCacheFilter.
10. **Buffer reuse/corruption in gzip inflation path.** Component: GzipHandler / inflater pool.
11. **Inconsistent percent-decoding and ambiguous path segment normalization.** Component: URIUtil.
12. **Header parsing tolerates invalid characters (e.g., whitespace before colon).** Component: HttpParser / HttpField.
13. **Insufficient bounds on HPACK dynamic table and header list size.** Component: jetty-http2 HpackContext.
14. **Missing limits on HTTP/2 CONTINUATION frames.** Component: jetty-http2 frame parser.
15. **Escape sequences mishandled in quoted-string tokenization.** Component: QuotedStringTokenizer.
16. **WebSocket frame/message size limits not enforced consistently.** Component: jetty-websocket core.
17. **Non-constant-time comparison of credentials.** Component: Credential / security classes.
18. **X-Forwarded-* headers trusted without validation.** Component: ForwardedRequestCustomizer.
19. **Weak or predictable session ID generation configuration.** Component: DefaultSessionIdManager.