These are **best guesses, not verified recollections** of the Cure53 report. Don't cite them as its actual contents.

1. **Detection bypass via dropped events under heavy syscall load.** Component: kernel module / ring buffer.
2. **Insufficient bounds checking when copying syscall arguments (possible out-of-bounds read).** Component: kernel module syscall fillers.
3. **Unauthenticated, non-TLS HTTP endpoint for Kubernetes audit events.** Component: embedded web server.
4. **Rule evasion via alternate syscalls or path manipulation (e.g., symlinks, `/proc/self/root`).** Component: default ruleset / rule engine.
5. **Outdated or vulnerable bundled third-party dependencies.** Component: build/packaging (bundled libraries).

For the actual findings, see the audit PDF in the `falcosecurity/falco` GitHub repository.