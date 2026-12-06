1. **Anonymous access enabled by default:** Listeners accept unauthenticated clients unless `allow_anonymous` is explicitly set to `false`. *Component: Broker configuration (mosquitto.conf, listener defaults)*

2. **Unencrypted listener exposed by default:** The standard listener on port 1883 carries credentials and payloads in plaintext, and deployments often expose it beyond trusted networks. *Component: Network listener / transport layer*

3. **Permissive or optional TLS settings:** Options such as protocol versions, cipher suites, and `require_certificate` can be left weak or disabled, which weakens authentication and confidentiality. *Component: TLS configuration (OpenSSL integration in net/listener code)*

4. **Weak password storage and verification:** The password file scheme, salt handling, and iteration parameters may not meet current standards, and legacy hash formats remain accepted. *Component: Password file authentication plugin (mosquitto_passwd, pwfile handling)*

5. **Plugin trust boundary weaknesses:** Plugins run in the broker's address space with broad authority, can override authorization decisions, and are loaded without integrity verification. *Component: Plugin loader and plugin API (mosquitto_broker.h, plugin callbacks)*

6. **ACL pattern substitution issues:** Placeholders such as `%u` and `%c` can be abused when usernames or client IDs contain wildcard or special characters, potentially widening access. *Component: ACL engine (acl_check, topic pattern matching)*

7. **Overly broad `$SYS` and topic exposure:** Default or lax ACLs let clients read broker statistics, client lists, and internal topics, which aids reconnaissance. *Component: Subscription handling and `$SYS` tree (subs.c, sys_tree.c)*

8. **Unbounded resource consumption:** Connection, queue, inflight, and message-size limits are unlimited or high by default, so clients can exhaust memory, file descriptors, or CPU. *Component: Connection management and message queues (context and db message store)*

9. **Packet parsing and validation gaps:** Malformed or oversized packets, remaining-length fields, and MQTT v5 properties (user properties, topic aliases) can trigger excessive allocation or parser errors. *Component: MQTT packet parser (read_handle.c, property parsing)*

10. **Plaintext persistence of sensitive data:** The persistence database stores queued messages, retained messages, and client state unencrypted, and file permissions may be too permissive. *Component: Persistence layer (persist.c, mosquitto.db handling)*

11. **Bridge credential and TLS handling:** Bridge configurations store passwords in plaintext, and certificate verification can be disabled, enabling interception or impersonation of upstream brokers. *Component: Bridge module (bridge.c, bridge configuration parsing)*

12. **WebSocket upgrade and origin handling:** The WebSocket listener performs limited origin validation and relies on the underlying library for HTTP upgrade parsing, which broadens the attack surface. *Component: WebSocket transport (websockets.c, libwebsockets integration)*

13. **Retained and will message abuse:** Clients can publish retained messages or register will messages that trigger spoofed notifications on disconnect, if authorization for these actions is not scoped tightly. *Component: Retained message store and will handling (retain.c, will logic in handle_disconnect)*

14. **Client ID session takeover:** Reconnecting with an existing client ID can displace the active session, and the binding between a client ID and its credentials is weak in some configurations. *Component: Session management (context lookup and takeover logic in connect handling)*

15. **Unsafe deployment defaults:** Packaged service units may run with excessive privileges, lack sandboxing directives, or leave configuration files with credentials readable by other users. *Component: Packaging and service files (systemd units, default config install paths)*

16. **Insufficient auditing and sensitive logging:** Authentication failures and administrative actions are weakly logged, while debug logging may expose client IDs, topics, or credential-related details. *Component: Logging subsystem (log.c, dynamic security plugin audit paths)*