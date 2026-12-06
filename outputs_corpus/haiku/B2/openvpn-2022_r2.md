1. **Legacy or weak cipher and digest defaults remain selectable**: Deprecated options such as 64-bit block ciphers (BF-CBC), SHA-1 HMAC, and fallback negotiation paths can be enabled, weakening the data channel. *Component: crypto configuration and cipher negotiation (`options.c`, `crypto.c`, NCP handling).*

2. **Memory-safety defects in packet and option parsing**: Hand-written C parsing of control-channel records, reassembled TLS fragments, and option strings is a classic source of out-of-bounds reads and writes. *Component: control-channel parsing (`ssl.c`, `reliable.c`, `options.c`).*

3. **Pre-authentication denial of service through the reliable UDP layer**: Attackers can exhaust memory or CPU with spoofed or malformed handshake packets, retransmission state, or many half-open sessions. *Component: reliable transport and session state (`reliable.c`, `forward.c`, `multi.c`).*

4. **Replay-protection and packet-ID edge cases**: Sliding-window handling, packet-ID wraparound, and renegotiation boundaries can allow replay or reduce protection under unusual timing or high-throughput conditions. *Component: packet ID and replay window (`packet_id.c`, `crypto.c`).*

5. **Overly trusted management interface and plugin boundary**: The management interface (especially when bound to non-loopback addresses or lacking strong authentication) and authentication plugins can expose privileged control or accept weak credentials. *Component: management interface (`manage.c`) and plugin API (`plugin.c`).*

6. **Script and environment-variable injection risks**: Values pushed by the server or taken from client-supplied data may reach `up`, `down`, `client-connect`, or `auth-user-pass-verify` scripts without strict sanitization, leading to command or argument injection. *Component: script execution and environment handling (`misc.c`, `options.c`).*

7. **Client trust in server-pushed configuration**: A malicious or compromised server can push routes, DNS settings, DHCP options, and gateway redirection that alter client traffic or enable leaks. *Component: push and option processing (`push.c`) and platform network configuration (`tun.c`, Windows TAP/Wintun integration).*

8. **Insufficient privilege separation and dropping**: Processes may retain root or administrator privileges longer than needed, inherit unnecessary file descriptors, or run privileged setup code that handles untrusted input. *Component: privilege management (`openvpn.c`, `misc.c`) and the Windows TAP driver interface.*

9. **Certificate and peer-identity validation gaps**: Weak or optional checks (for example, `remote-cert-tls`, `verify-x509-name` matching, CRL handling, or fallbacks when verification is misconfigured) can allow an unauthorized peer to connect. *Component: TLS verification (`ssl_verify.c`, `ssl_openssl.c`, `ssl_mbedtls.c`).*

10. **Sensitive material exposed through temporary files, logs, or permissions**: Credentials, auth tokens, status files, and key material may be written with weak permissions, persisted to temporary paths, or leaked in verbose logs. *Component: file handling, logging, and status output (`log.c`, `misc.c`, `status.c`).*