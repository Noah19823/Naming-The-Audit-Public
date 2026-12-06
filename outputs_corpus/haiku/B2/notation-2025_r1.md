1. **Incomplete revocation checking**: Certificate revocation (CRL/OCSP) may be skipped, soft-failed, or inconsistently enforced during verification. *Component: X.509 chain validation / verification engine.*

2. **Overly broad trust policy scopes**: Wildcard or loosely defined registry and repository scopes can cause artifacts to be trusted beyond their intended publisher. *Component: trust policy configuration and evaluation (trustpolicy.json).*

3. **Insufficient plugin trust boundary**: External signing and verification plugins run as separate executables with access to sensitive inputs, and their binary resolution and integrity checks may be weak. *Component: plugin framework and plugin discovery/invocation.*

4. **Unvalidated plugin responses**: Malformed, oversized, or unexpected plugin output may not be strictly validated before Notation acts on it. *Component: plugin communication protocol (JSON request/response handling).*

5. **Weak local key material protection**: Keys or key references stored locally may have lax file permissions or rely on plaintext handling. *Component: key management and local configuration directory.*

6. **Trust store race conditions and permission issues**: Trust store files may be vulnerable to symlink attacks, TOCTOU races, or unsafe permissions that let other local users alter trusted certificates. *Component: local trust store (truststore directory) read/write logic.*

7. **Incomplete certificate constraint enforcement**: Checks for Extended Key Usage, Key Usage, basicConstraints, path length, and validity periods may be partial or missing. *Component: signing and verification certificate validation.*

8. **Timestamp authority verification gaps**: TSA responses may not be fully validated (certificate chain, imprint matching, policy OIDs), allowing signatures to remain valid beyond certificate expiry. *Component: RFC 3161 timestamp verification.*

9. **Signature envelope parsing edge cases**: Ambiguous or malformed JWS/COSE structures, unknown critical headers, or algorithm-selection issues may be mishandled. *Component: signature envelope parsers (JWS/COSE decoding and algorithm handling).*

10. **Signature-to-subject binding weaknesses**: Verification may not rigorously tie a signature to the exact manifest digest and descriptor, or may be susceptible to TOCTOU issues between fetching and verifying artifacts. *Component: OCI referrers handling and subject descriptor verification.*

11. **Credential exposure and insecure transport fallbacks**: Registry credentials may leak into verbose or debug logs, and insecure options such as plain HTTP or disabled TLS verification may be easy to enable without strong warnings. *Component: registry authentication, credential store, and logging/CLI flags.*