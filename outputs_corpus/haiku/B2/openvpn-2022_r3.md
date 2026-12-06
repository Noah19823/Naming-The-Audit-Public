1. **Weak or legacy cipher negotiation.** Support for 64-bit block ciphers such as BF-CBC (Sweet32 exposure) and fallback negotiation paths can let a peer or network attacker downgrade the data channel. *Component:* cipher negotiation (NCP) in `options.c` and `ssl_ncp.c`.

2. **Memory-safety risk in the C parsers.** Hand-written parsing of untrusted control-channel and data-channel packets is a classic source of buffer over-reads and integer issues. *Component:* `ssl.c`, `reliable.c`, `forward.c`, `packet_id.c`.

3. **Pre-authentication resource exhaustion.** Server-side state for TLS handshakes and reliable-UDP sessions is allocated before the peer is authenticated, enabling memory and CPU denial of service. *Component:* `multi.c`, `ssl.c`, `reliable.c`.

4. **Trust of server-pushed configuration.** Clients apply many pushed directives (routes, DNS, `up`/`down` scripts, plugin options) with limited validation, so a malicious or compromised server can alter client behavior. *Component:* `push.c` and option handling for pushed options.

5. **Script and plugin execution with elevated privileges.** Hook scripts and plugins run as root or SYSTEM, and their arguments or environment can be influenced by network-supplied data. *Component:* `plugin.c`, `script` execution paths in `openvpn.c`.

6. **Management interface exposure and weak authentication.** The management interface offers powerful control over the process and has historically relied on local trust or shared passwords that may be exposed without strong protection. *Component:* `manage.c`.

7. **Insecure handling of credentials on disk.** `auth-user-pass` files, private keys, and `tls-auth`/`tls-crypt` keys are often stored with permissive permissions, and the code does not always enforce file-permission checks. *Component:* `options.c`, `misc.c` (file handling).

8. **Privilege separation and dropping gaps.** Privileges are not always dropped completely after setup (including on Windows, where the service and TAP driver interact with the system), and the window between root setup and privilege drop is a concern. *Component:* `openvpn.c` (`--user`/`--group` handling), `openvpnserv` and the TAP-Windows driver.

9. **Certificate validation and revocation defaults.** Features such as CRL checking, `remote-cert-tls`, and key-usage/EKU enforcement depend on configuration, and permissive defaults or misconfigurations can weaken peer authentication. *Component:* `ssl_verify.c`, `ssl_verify_openssl.c`.

10. **Cryptographic library integration and dependency drift.** Reliance on OpenSSL or mbedTLS, varying across versions and build options, introduces inconsistent behavior, deprecated API use, and exposure to upstream vulnerabilities. *Component:* `crypto_openssl.c`, `crypto_mbedtls.c`, build configuration (`configure.ac`).