I can't produce that list reliably. I'm not aware of a publicly released 2021 NCC Group audit report of OpenVPN, and I don't recall its contents if one exists. Inventing ten "findings" attributed to a named firm would create plausible but fabricated security claims that could end up in reports, tickets, or citations, so I'll decline that part even with the "best recollection" allowance.

Here are publicly documented OpenVPN security assessments and issues from my memory. Please verify the details against the original advisories.

**Formal audits of OpenVPN 2.4 (2017)**
- **Quarkslab, funded by OSTIF.** It led to fixes in OpenVPN 2.4.2, including:
  - **CVE-2017-7478:** an unauthenticated remote denial of service, where an oversized control-channel packet triggers an ASSERT (affects the control channel / TLS handling).
  - **CVE-2017-7479:** an authenticated denial of service caused by packet-ID wraparound triggering an ASSERT (affects data-channel replay protection).
- **Cryptography Engineering (Matthew Green), commissioned via Private Internet Access.** It reported mostly low-severity and hardening observations.

**Guido Vranken's fuzzing work (fixed in 2.4.3, June 2017)**
- **CVE-2017-7508:** a remotely triggerable ASSERT from a malformed IPv6 packet (affects `--mssfix` handling).
- **CVE-2017-7520:** a pre-authentication crash or memory disclosure (affects NTLM proxy authentication).
- **CVE-2017-7521:** remotely triggerable memory leaks and a double free (affects X.509 extension parsing and `--x509-username-field`).
- **CVE-2017-7522:** a post-authentication crash (affects `--x509-track` ASN.1 parsing).

**OpenVPN issues from around 2021**
- **CVE-2020-15078:** an authentication bypass or key leak with deferred authentication (affects the auth plugin / management interface flow).
- **CVE-2021-3606:** an OpenSSL configuration file loaded from an attacker-writable path on Windows (affects the Windows build / OpenSSL initialization).

**To find the report you're thinking of:**
- Check NCC Group's public research and reports page.
- Check OpenVPN's security announcements and wiki.
- Check OSTIF's audit list.

You may also be thinking of a different product or firm, such as an audit of a VPN provider's OpenVPN-based client, or a WireGuard-related audit. If you have the report or a link, I'm happy to help summarize or analyze it.