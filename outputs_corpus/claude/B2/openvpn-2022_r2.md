# 10 Likely Security Weaknesses in an OpenVPN Review

1. **Pre-authentication DoS via reachable assertions (ASSERT on attacker-controlled input)**
   *Component:* Control channel / packet-ID and reliability layer (`ssl.c`, `packet_id.c`, `reliable.c`)

2. **Memory-safety bugs in X.509 certificate field and extension parsing (leaks, overreads)**
   *Component:* TLS backend glue: `ssl_verify_openssl.c` / `ssl_verify_mbedtls.c` (`x509-track`, `x509-username-field`, CRL handling)

3. **Buffer overreads in HTTP proxy NTLM/Basic authentication handling**
   *Component:* Proxy client code (`proxy.c`, `ntlm.c`)

4. **Authentication bypass or state confusion with deferred/multiple auth plugins**
   *Component:* Server auth flow: `ssl_verify.c`, `multi.c`, plugin API (`auth-user-pass-verify`, deferred auth)

5. **Use-after-free and race conditions in client session lifecycle (reconnect, renegotiation, explicit-exit-notify)**
   *Component:* Multi-client server core (`multi.c`, `forward.c`, `ssl.c` key-state handling)

6. **Control-channel message injection (unsanitized PUSH/control strings, non-printable characters)**
   *Component:* Control message processing (`push.c`, `options.c` pushed-option parsing, `forward.c`)

7. **Local privilege escalation via the Windows Interactive Service (named-pipe access control, stack overflow, unvalidated arguments)**
   *Component:* `openvpnserv` (`interactive.c`) and the GUI↔service pipe protocol

8. **Unsafe plugin/script loading from user-writable paths and environment injection into scripts**
   *Component:* `plugin.c`, `run_command.c`, `--up`/`--client-connect` script environment (`env_set`), Windows plugin directory handling

9. **Management interface exposure without strong authentication (cleartext password, TCP bind, credential leakage)**
   *Component:* Management interface (`manage.c`)

10. **Insecure legacy crypto and compression options remaining available (BF-CBC/64-bit blocks → SWEET32, compression oracle → VORACLE, weak cipher negotiation fallback)**
    *Component:* Data channel crypto and negotiation (`crypto.c`, `ssl_ncp.c`, `comp.c`/`lzo.c`/`lz4.c`)