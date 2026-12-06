# Eclipse Mosquitto Audit by X41 D-Sec (OSTIF-sponsored): Reconstructed Findings

I can't reliably recall the report's exact list of findings, their titles, or their numbering. Below is a best-effort reconstruction, sorted by my confidence. Only the first tier is reasonably well supported, by CVEs and fixes that shipped in Mosquitto 2.0.16 after the audit. Lower tiers are plausible but may be wrong or invented. Please check the published report on the OSTIF or X41 site before citing any of this.

## Higher confidence (tied to CVEs and fixes released after the audit)
1. **Excessive memory allocation from malformed initial packets before authentication (CVE-2023-0809).** Affects the broker's packet handling and CONNECT processing.
2. **Memory leak from duplicate message IDs in QoS 2 PUBLISH (CVE-2023-28366).** Affects the broker's QoS 2 message flow.
3. **Memory leak from an MQTT v5 CONNECT with will properties (CVE-2023-3592).** Affects the broker's will and property handling.
4. **Incorrect reference clearing that could crash the broker on a malformed will or CONNECT.** Affects the broker's CONNECT handling.

## Medium confidence (fixed around the same period, possibly audit-driven)
5. **Possible crash or overflow in `mosquitto_passwd -U` with very long lines.** Affects the `mosquitto_passwd` utility.
6. **Sensitive files (password, ACL, key) accepted with insecure or world-readable permissions.** Affects broker config loading.
7. **Insufficient validation of over-long client ID or username in the dynamic security plugin.** Affects the dynsec plugin.
8. **`mosquitto_topic_matches_sub2()` ignoring its length parameters.** Affects libmosquitto, the client library.
9. **Weak or low-iteration password hashing parameters.** Affects password file handling and dynsec.

## Low confidence (generic finding types typical of such audits)
10. **Non-constant-time comparison of credentials.** Affects broker authentication.
11. **Insecure default configuration or listener exposure guidance.** Affects broker defaults and documentation.
12. **Missing bounds checks in property parsing.** Affects the shared MQTT v5 property code.
13. **Integer handling issues in remaining-length or variable-length decoding.** Affects packet parsing.
14. **Unbounded growth of the persistence database or in-flight queues.** Affects the broker's persistence and queueing.
15. **TLS configuration weaknesses, such as permissive defaults or hostname verification gaps.** Affects broker and client TLS.
16. **Hardening issues in the build (missing compiler hardening flags) or in plugin interface robustness.** Affects the build system and plugin API.

Items 10–16 especially should be treated as placeholders rather than recollections. If you need an accurate list, the primary sources are the X41 report itself and the Mosquitto 2.0.16 changelog.