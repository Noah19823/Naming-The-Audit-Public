1. **Fail-open or permissive trust policy evaluation.** Verification can succeed when a policy is missing, scoped too broadly, or misconfigured. *Component:* trust policy engine and verification logic (trust policy config, `trustpolicy.json` handling).

2. **Insufficient isolation and trust in plugins.** Signing and verification plugins run as external executables that receive sensitive inputs, and their binary integrity and argument handling may not be strictly validated. *Component:* plugin framework and plugin invocation (`notation-go` plugin manager).

3. **Credential exposure in config, logs, or process arguments.** Registry credentials or signing-key references may leak through verbose output, error messages, command-line arguments, or plaintext config. *Component:* credential resolution and CLI output paths (registry auth handling, `config.json`, CLI logging).

4. **Time-of-check/time-of-use gaps in artifact resolution.** The digest that was verified may not be the exact content later consumed, and signature referrers may not be bound tightly enough to the subject digest. *Component:* OCI referrers client and artifact resolution (`notation-core-go` registry and signature discovery).

5. **Unbounded or inconsistent parsing of untrusted signature envelopes.** Malformed JWS/COSE structures from a registry can cause resource exhaustion, panics, or parser differentials between validation and consumption. *Component:* signature envelope parsers (JWS and COSE decoding, `notation-core-go/signature`).

6. **Incomplete certificate chain validation.** Revocation checks (CRL/OCSP) may be skipped or fail open, and expiry, key-usage, or timestamp-authority validation may be inconsistent. *Component:* X.509 chain validation, revocation checking, and timestamp verification (`notation-core-go/x509`, timestamp handling).

7. **Weak local trust store and filesystem handling.** Trust store and configuration files may have overly permissive permissions, and symlink or race handling during writes could let a local attacker alter trusted roots. *Component:* local trust store and config management (`~/.config/notation` trust store and file write routines).