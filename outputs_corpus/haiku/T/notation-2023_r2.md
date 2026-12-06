I can't reliably recall the specific findings in Ada Logics' 2023 audit of Notation, so I won't present invented titles as if they came from the report. Here are seven areas a security audit of a signing and verification tool like Notation would typically examine. Treat them as topics to check against the actual report, not as confirmed findings:

1. **Trust policy evaluation logic:** Whether verification can be bypassed or misapplied when trust policies overlap or are misconfigured. *Component: signature verifier / trust policy engine.*
2. **Certificate chain validation:** Whether chains, validity periods, or revocation status are checked correctly. *Component: X.509 certificate validation.*
3. **Signature envelope parsing:** Whether malformed or ambiguous JOSE/COSE envelopes could be parsed inconsistently, enabling signature confusion. *Component: signature envelope/parsing layer.*
4. **Plugin and external signer interaction:** Whether plugin boundaries validate inputs and outputs and protect key material. *Component: plugin framework / external signing interface.*
5. **Registry and OCI artifact handling:** Whether signature references can be tampered with or substituted in the registry, or whether digest handling is inconsistent. *Component: OCI registry client / referrers handling.*
6. **Key management and file permissions:** Whether private keys or configuration files are stored or handled with insecure permissions. *Component: key storage / config management.*
7. **Input validation and denial of service:** Whether oversized or crafted inputs can cause excessive resource use or crashes. *Component: CLI and library input handling.*

To get the actual findings, check the Notary Project website or its GitHub repositories, which have historically published third-party audit reports, or contact the maintainers directly.