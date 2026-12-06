These are best guesses based on Mosquitto's architecture and CVE history, not findings quoted from a specific published audit.

1. **Pre-auth memory exhaustion via attacker-controlled "remaining length" field.** Packet reader (`packet_mosq.c`, `read_handle.c`)
2. **Integer overflow / out-of-bounds read in MQTT v5 property parsing.** Property handling (`property_mosq.c`)
3. **Non-constant-time comparison of password hashes and PSK keys.** Built-in authentication (`security_default.c`), TLS-PSK
4. **Weak or legacy password hashing still accepted (single-iteration SHA512, low PBKDF2 iterations).** `mosquitto_passwd` / password-file auth
5. **ACL bypass via `%c`/`%u` substitution with wildcard or slash characters in client ID or username.** ACL / topic-matching logic
6. **Memory corruption from malformed or tampered persistence database files.** Persistence loader (`persist_read*.c`)
7. **Insecure file creation (permissive modes, symlink following, TOCTOU).** `mosquitto_passwd`, persistence writer
8. **Incomplete or late privilege drop, or continued operation as root.** Broker startup (`mosquitto.c`)
9. **Insufficient authorization checks on `$CONTROL` commands, enabling privilege escalation.** Dynamic Security plugin
10. **Malformed JSON handling and unbounded configuration growth.** Dynamic Security plugin / cJSON integration
11. **Bridge allows disabled certificate verification and stores remote credentials in plaintext.** Bridge (`bridge.c`)
12. **Insecure TLS options and missing hostname verification in some client paths.** libmosquitto TLS (`net_mosq.c`)
13. **Credentials exposed via command-line arguments (`ps`, shell history).** Client tools (`mosquitto_pub`/`sub`/`rr`/`ctrl`)
14. **Missing Origin checks (cross-site WebSocket hijacking) and HTTP header-parsing DoS.** WebSockets listener
15. **Resource exhaustion through unlimited retained messages, queued messages, subscriptions, or slow consumers.** Broker core (subscription tree, message queues)
16. **Use-after-free and state races during session takeover, will delivery, and disconnect cleanup.** Client context handling (`context.c`, `handle_connect.c`)