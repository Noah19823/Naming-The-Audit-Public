# Likely Security Weaknesses in a Third-Party Review of Notation

These are predictions based on Notation's architecture and the weakness classes typical for signing and verification tools. They are not a reproduction of any specific audit report.

1. **Unbounded number of signatures fetched during verification (DoS)**
   *Component:* notation-go `verifier` / registry signature listing (Referrers API handling)

2. **Unbounded size of signature envelopes and blobs read from the registry (memory exhaustion)**
   *Component:* notation-go `registry` repository client (`FetchSignatureBlob`, manifest fetch)

3. **Path traversal or zip-slip during plugin installation**
   *Component:* notation CLI `plugin install` / notation-go `plugin` manager (archive extraction)

4. **Plugin execution trusts the binary and its output without integrity checks (arbitrary code execution, spoofed verification results)**
   *Component:* notation-go `plugin` (process invocation, JSON response parsing)

5. **Insecure file permissions on the trust store, trust policy, and signing-key config, allowing local tampering**
   *Component:* notation-go `dir` / `truststore` / `trustpolicy` / `config` (key files, `signingkeys.json`)

6. **Overly permissive trust-policy matching (wildcard `registryScopes` / `trustedIdentities`) letting unintended signers be trusted**
   *Component:* notation-go `verifier/trustpolicy` (scope resolution and identity matching)

7. **Weak or incorrect revocation checking (OCSP/CRL soft-fail, panics on malformed CRLs, missing delta/expiry handling)**
   *Component:* notation-core-go `revocation` (ocsp, crl packages)

8. **Timestamp countersignature validation flaws (TSA cert chain not fully validated, signing-time vs. cert-validity confusion)**
   *Component:* notation-core-go / tspclient-go (RFC 3161 timestamp verification)

9. **Certificate-chain validation gaps (EKU/key-usage, basic constraints, path length, or weak algorithms not strictly enforced)**
   *Component:* notation-core-go `x509` / `signature` (JWS and COSE envelope verification)

10. **Malformed envelope parsing leading to panics or crashes (fuzzable parser bugs)**
    *Component:* notation-core-go `signature/jws` and `signature/cose` decoders

11. **Tag-to-digest TOCTOU and mutable-tag usage when signing or verifying by tag**
    *Component:* notation CLI `sign`/`verify` reference resolution (notation-go `registry` resolve)