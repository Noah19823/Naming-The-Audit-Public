# 10 Most Likely Findings in an OpenVPN Security Review

1. **Pre-authentication denial of service via reachable assertions (ASSERT) and malformed control packets**
   *Component:* Control channel / packet parsing (`ssl.c`, `reliable.c`, `ssl_pkt.c`)

2. **Memory-safety bugs in HTTP/SOCKS proxy authentication (NTLM/Digest response handling)**
   *Component:* Proxy client code (`ntlm.c`, `proxy.c`, `socks.c`)

3. **Compression-based plaintext leakage (VORACLE-style CRIME/BREACH attacks) and asymmetric compression risks**
   *Component:* Data channel compression (`comp-lz4.c`, `lzo.c`, `--compress` / `--allow-compression`)

4. **Weak legacy cipher and protocol support (64-bit block ciphers such as BF-CBC enabling SWEET32, static-key mode, legacy key method)**
   *Component:* Data channel crypto negotiation (`crypto.c`, NCP / `--data-ciphers`, `--secret`)

5. **Excessive trust in server-pushed options (routes, DNS, DHCP options, redirect-gateway, script-relevant settings) enabling a malicious server to manipulate the client**
   *Component:* Option push/pull handling (`options.c`, `push.c`)

6. **Traffic leaks outside the tunnel: LocalNet/ServerIP (TunnelCrack) attacks, IPv6 leaks, DNS leaks**
   *Component:* Routing and platform tunnel setup (`route.c`, `tun.c`, client platform integration)

7. **Local privilege escalation via the Windows interactive service (named-pipe validation, option/plugin path injection, OpenSSL config loading from writable paths)**
   *Component:* Windows `openvpnserv` / interactive service and GUI integration

8. **Unauthenticated or weakly protected management interface (cleartext password, binding to non-loopback addresses, no rate limiting)**
   *Component:* Management interface (`manage.c`, `--management`)

9. **Authentication logic flaws and race conditions in deferred/plugin/script authentication (e.g., auth state confusion, auth-token handling, username/password bypass)**
   *Component:* Server authentication (`ssl_verify.c`, `auth_token.c`, plugin API, `--auth-user-pass-verify`)

10. **UDP reflection/amplification and state-exhaustion via unauthenticated HARD_RESET packets when `tls-auth` / `tls-crypt` is not used (plus shared-key reuse across all clients with `tls-auth` / `tls-crypt` v1)**
    *Component:* Session initiation and control-channel wrapping (`mudp.c`, `ssl_pkt.c`, `tls-crypt.c`)