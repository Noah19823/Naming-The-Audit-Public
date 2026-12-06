Here are 5 numbered items. **These are guesses based on wasmCloud's architecture, not recalled findings from an actual Ada Logics report.** I don't know whether such a report exists, so please don't cite these as real audit results.

1. **Insufficient validation of JWT claims in signed actors.** Component: `wascap` (capability claims library)
2. **Missing authorization on lattice control interface messages.** Component: lattice control interface (NATS)
3. **Unbounded resource consumption when fetching OCI artifacts.** Component: host OCI artifact fetching
4. **Panic/denial of service from malformed RPC message deserialization.** Component: host runtime RPC handling
5. **Sensitive credentials exposed in logs or insecure file permissions.** Component: `wash` CLI

To find the real findings, check wasmCloud's GitHub Security Advisories, Ada Logics' published reports page, and OSTIF/CNCF audit listings.