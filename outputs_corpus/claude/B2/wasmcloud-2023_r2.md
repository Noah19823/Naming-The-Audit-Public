These are informed predictions based on wasmCloud's architecture, not findings from a specific published audit.

1. **Weak or default-off authentication and authorization on the lattice control plane.** *Component:* host control interface over NATS (`wasmbus.ctl.*` subjects) and wadm. Any client that can reach the NATS lattice could start or stop components and providers, create links, or modify config unless NATS accounts, credentials and subject permissions are configured.

2. **Capability providers run as unsandboxed native processes.** *Component:* capability provider runtime and host provider supervisor. Providers execute outside the Wasm sandbox with the host's OS privileges. A malicious or compromised provider binary pulled from a registry can break the isolation model and access host secrets and the NATS connection.

3. **Insufficient verification of artifact provenance and signed claims.** *Component:* OCI artifact fetching and JWT/nkey claims validation in the host. Likely gaps include optional signature and issuer enforcement, permitted `latest` tags and insecure (HTTP) registries, and incomplete checks on claim expiry or revocation. Together these enable supply-chain substitution of components or providers.

4. **Resource exhaustion and denial of service.** *Component:* Wasmtime runtime configuration in the host and the HTTP server/messaging providers. Possible causes include missing or lax memory, fuel/epoch and instance-count limits, and unbounded request or message sizes. Unlimited concurrent invocations would also let a single tenant or remote request starve the host.

5. **Secrets and sensitive configuration exposed in transit, at rest, or in logs.** *Component:* secrets/config subsystem (NATS KV config store, secrets backends) and the `wash` CLI key storage. Possible exposures include:
   - config and secrets stored or transmitted unencrypted over NATS
   - sensitive values emitted in debug logs
   - nkey seeds stored on disk by `wash` with permissive file permissions