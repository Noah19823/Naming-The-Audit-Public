I can't give you that list, because I don't have reliable knowledge of an NCC Group audit of OpenVPN dated 2021. I'm not confident such a report exists, and any "findings" I produced would be invented. In security work, a fabricated finding with a plausible title and component is worse than none, since it can end up in reports, risk registers, or patch decisions.

**Public OpenVPN reviews I'm aware of (verify details):**
- **OSTIF-funded audit by QuarksLab (2017)** of OpenVPN 2.4.x
- **Cryptography Engineering (Matthew Green) review (2017)**, also OSTIF-funded
- **Guido Vranken's independent fuzzing (2017)**, which found several remotely triggerable bugs

**10 real, publicly documented OpenVPN vulnerabilities** (CVEs, *not* attributed to any NCC Group report):

1. **CVE-2017-7478**: Unauthenticated oversized control packet triggers an ASSERT, causing a server crash (control channel / packet handling)
2. **CVE-2017-7479**: Packet-ID counter rollover triggers an ASSERT, causing a DoS by an authenticated peer (data channel replay protection)
3. **CVE-2017-7508**: Malformed IPv6 fragment with `--mssfix` triggers an ASSERT (MSS fixup / IPv6 parsing)
4. **CVE-2017-7520**: Pre-auth out-of-bounds read / info leak via a malicious HTTP proxy (client NTLM proxy auth)
5. **CVE-2017-7521**: Memory leak / remote DoS in X.509 extension handling (certificate verification, OpenSSL backend)
6. **CVE-2017-7522**: Crash on ASN.1 string parsing with the mbed TLS backend (certificate handling, mbed TLS)
7. **CVE-2017-12166**: Buffer overflow when legacy key-method 1 is used (key exchange, key-method 1)
8. **CVE-2018-9336**: Double free in the Windows interactive service (`openvpnserv`, Windows)
9. **CVE-2020-15078**: Authentication bypass with deferred auth, allowing a client to get keys without valid credentials (server auth / deferred authentication)
10. **CVE-2022-0547**: Authentication bypass with multiple deferred-auth plugins (plugin/auth subsystem)

**To find the report you're thinking of:**
- Check NCC Group's public research/report archive and OSTIF's audit list
- Check openvpn.net and the OpenVPN community wiki's "Security Announcements" page
- If the audit was of a commercial product (e.g., OpenVPN Access Server or OpenVPN Cloud), it may not have been published in full

If you can share the report or a link, I'm happy to help summarize or triage its findings.