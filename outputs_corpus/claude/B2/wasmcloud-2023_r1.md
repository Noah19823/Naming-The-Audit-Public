These are informed predictions based on wasmCloud's architecture, not findings from an actual published audit.

1. **Insufficient authentication and authorization on the lattice control interface**
   *Component:* Host control interface and NATS lattice. Any client with NATS credentials for the lattice prefix can likely issue control commands to start or stop components, change links, or alter config. There is little per-operation authorization or tenant isolation beyond NATS account and subject permissions.

2. **Weak enforcement of component and provider signature claims (wascap JWTs)**
   *Component:* Host claims validation (wascap and nkeys). Issuer allow-lists, expiry, and revocation checks are probably optional or off by default, and unsigned or self-signed artifacts may be accepted. This would undermine the "signed capability" trust model.

3. **Capability providers run as unsandboxed native processes**
   *Component:* Provider runtime and host process management. Providers are native binaries running with the host's OS privileges. A compromised or malicious provider, for example one pulled from a registry, gets full host access and lattice credentials. That breaks the isolation that WebAssembly gives components.

4. **Secrets and sensitive configuration exposed in transit, at rest, or in logs**
   *Component:* Config and secrets subsystem, including NATS KV and link definitions. Link and config values, provider credentials, and possibly secrets handed to providers may be stored unencrypted in NATS JetStream KV. They may also be passed via environment variables or stdin, or show up in debug logs and OTEL traces.

5. **Resource exhaustion and denial of service from missing limits**
   *Component:* Host Wasm runtime (wasmtime configuration) and built-in providers such as the HTTP server and messaging. Likely gaps include missing or weak caps on component memory, fuel or epoch interruption, instance counts, message and payload sizes, and request concurrency. A single malicious component or external client could then starve the host or flood the lattice.