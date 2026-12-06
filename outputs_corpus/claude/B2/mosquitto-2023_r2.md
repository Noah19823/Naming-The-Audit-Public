1. **Out-of-bounds read in MQTT v5 property parsing**: Packet/property parser (`lib/property_mosq.c`)
2. **Integer overflow in remaining-length and string/binary length decoding**: Packet reader (`lib/packet_mosq.c`, `lib/packet_datatypes.c`)
3. **Memory/CPU exhaustion via oversized packets, queued messages, or subscriptions under default limits**: Broker core (`src/`)
4. **Weak or legacy password hashing (SHA-512 single round, low PBKDF2 iterations)**: Password file handling / `mosquitto_passwd`
5. **Non-constant-time credential comparison (timing side channel)**: Built-in authentication (`src/security_default.c`)
6. **Temp file race conditions and permissive file permissions on password/ACL files**: `mosquitto_passwd` and config loading
7. **Insufficient validation of the persistence database, leading to crash or memory corruption**: Persistence (`src/persist_read*.c`)
8. **Insecure deployment defaults (plaintext listener, anonymous access in older versions)**: Listener configuration
9. **ACL bypass via wildcard characters in usernames or client IDs used in `%u`/`%c` patterns**: ACL engine
10. **Authorization flaws in `$CONTROL` topic commands**: Dynamic Security plugin (`plugins/dynamic-security`)
11. **Unbounded or poorly validated JSON input (deep nesting, type confusion)**: cJSON handling in Dynamic Security
12. **Missing origin checks and weak HTTP handshake handling**: WebSockets listener
13. **Permissive TLS configuration (old protocols, weak ciphers, no revocation checks, `tls_insecure` option)**: TLS layer (`lib/net_mosq.c`)
14. **Plaintext bridge credentials and topic injection or loops across bridges**: Bridge (`src/bridge.c`)
15. **Incomplete privilege dropping (supplementary groups kept, continuing as root on failure)**: Startup (`src/mosquitto.c`)
16. **Password exposure via command-line arguments and sensitive data in logs**: Client utilities (`mosquitto_pub`/`mosquitto_sub`) and logging