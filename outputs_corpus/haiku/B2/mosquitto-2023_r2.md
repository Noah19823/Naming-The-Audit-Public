1. **Unbounded memory growth from client-controlled queues.** Per-client inflight and queued message limits can be missing or misconfigured, so a slow or malicious subscriber can exhaust broker memory. *Component: message queue / session management (`persist`, `max_queued_messages`, `max_inflight_messages`).*

2. **Insufficient limits on concurrent connections and pending sockets.** Connection-count and accept-rate controls can be absent or too permissive, leaving the broker open to resource-exhaustion denial of service. *Component: listener and connection handling (`max_connections`, accept loop).*

3. **Weak default TLS configuration.** Legacy protocol versions, weak cipher suites, or permissive certificate-verification settings may be enabled by default or easy to enable by mistake. *Component: TLS listener setup (OpenSSL context creation, `tls_version`, `ciphers`).*

4. **Improper client certificate validation and identity mapping.** The mapping from a verified certificate subject to a broker username may be ambiguous, allowing identity confusion or authorization bypass. *Component: TLS authentication (`use_identity_as_username`, certificate-based auth paths).*

5. **Plaintext credential storage and weak password hashing in legacy paths.** Password files or bridge configurations may hold secrets in a recoverable form, and older hashing schemes may be weaker than current standards. *Component: password file handling (`mosquitto_passwd`, `password_file`), bridge credential configuration.*

6. **ACL evaluation edge cases with topic wildcards and substitution.** Pattern matching in ACLs, including `%u`/`%c` substitution and `+`/`#` handling, can produce unintended matches or inconsistent results between subscribe and publish checks. *Component: access control (`aclfile`, topic matching in `subs.c` and `acl_check`).*

7. **Inconsistent authorization between subscribe, publish, and retained-message delivery.** Retained messages can be delivered to subscribers who would not have been authorized to receive them live, or ACLs may not be rechecked on session resumption. *Component: retained message store, subscription delivery path (`retain.c`, `subs.c`).*

8. **Client ID and session takeover risks.** Clients using a duplicate or predictable client ID may be able to disconnect or hijack an existing session, particularly when clean-session or persistent-session semantics are mishandled. *Component: connection handling and session registry (`handle_connect.c`, client ID collision logic).*

9. **Insufficient validation of MQTT v5 properties and packet fields.** Malformed or oversized properties (user properties, topic aliases, will properties) may be parsed without adequate bounds checking or may cause inconsistent state. *Component: packet parsing (`properties.c`, `packet_mosq.c`, `handle_publish.c`).*

10. **Memory safety issues in packet parsing and buffer handling.** Manual buffer management in packet decoding and websocket framing creates risk of out-of-bounds reads or writes, integer overflows in length fields, and use-after-free on error paths. *Component: packet read/write paths (`packet_mosq.c`, `read_handle.c`, `util_mosq.c`).*

11. **Websocket handshake and frame-handling weaknesses.** The HTTP upgrade and websocket framing layer may accept malformed requests, lack strict origin or size checks, or mishandle fragmented frames. *Component: websocket listener (`websockets.c`, libwebsockets integration).*

12. **Control and management interface exposure.** Administrative functionality, such as the dynamic security plugin or `$CONTROL` topics, may be reachable by any client that obtains broad publish or subscribe permissions, enabling privilege escalation. *Component: dynamic security plugin and control topics (`mosquitto_dynamic_security`, `$CONTROL` handling).*

13. **Plugin API trust and isolation gaps.** Plugins run in the broker's process with full privileges and receive sensitive callback data, so a faulty or malicious plugin can compromise the entire broker, and the loading path may not verify plugin integrity. *Component: plugin loader and callback interface (`plugin.c`, `mosquitto_broker.h`).*

14. **Bridge configuration and trust weaknesses.** Bridges may connect to remote brokers without strict certificate pinning or verification, and topic mapping rules may leak or inject messages across trust boundaries. *Component: bridge implementation (`bridge.c`, bridge topic mapping and TLS options).*

15. **Persistence file integrity and information disclosure.** The on-disk persistence database may contain message payloads and credentials in cleartext, and it may be loaded without integrity checks, allowing tampering if file permissions are weak. *Component: persistence layer (`persist_read.c`, `persist_write.c`, SQLite database file).*

16. **Insecure defaults, privilege handling, and logging.** The broker may run with excessive privileges, log sensitive data such as credentials or payloads at verbose levels, or ship example configurations that allow anonymous access and listen on all interfaces. *Component: daemon startup and configuration defaults (`mosquitto.conf`, `allow_anonymous`, `log_type`, privilege drop logic in `mosquitto.c`).*