# 10 Likely Findings from a Professional OpenVPN Security Review

These are grounded in the code areas and weakness classes that past audits (OSTIF/QuarksLab 2017, Cryptography Engineering 2017), independent fuzzing efforts and published CVEs have repeatedly hit.

1. **Pre-authentication remote DoS via reachable assertions (ASSERT() abort)**
   *Component:* Control channel / TLS packet processing (`ssl.c`, `reliable.c`, packet-ID handling)
   *Precedent:* CVE-2017-7478, CVE-2017-7479

2. **Memory disclosure and corruption in HTTP proxy NTLM authentication parsing**
   *Component:* Proxy client code (`ntlm.c`, `proxy.c`)
   *Precedent:* CVE-2017-7520

3. **Memory-safety bugs in X.509 certificate field and extension parsing**
   *Component:* TLS backend glue (`ssl_verify_openssl.c`, `ssl_verify_mbedtls.c`), including ASN.1 string handling and memory leaks
   *Precedent:* CVE-2017-7521, CVE-2017-7522

4. **Authentication bypass or logic flaws in deferred authentication and multi-plugin auth flows**
   *Component:* Plugin/auth subsystem (`plugin.c`, `ssl_verify.c`, management-interface client-auth)
   *Precedent:* CVE-2020-15078, CVE-2022-0547

5. **Privilege escalation in the Windows Interactive Service through unsafe named-pipe access and input handling**
   *Component:* `openvpnserv` interactive service
   *Precedent:* CVE-2018-9336, CVE-2024-24974, CVE-2024-27459

6. **Loading plugins or DLLs from untrusted paths, enabling local code execution**
   *Component:* Windows plugin loader and configuration handling
   *Precedent:* CVE-2024-27903

7. **Kernel memory corruption in the virtual network adapter driver**
   *Component:* `tap-windows6` driver
   *Precedent:* CVE-2024-1305

8. **Compression-before-encryption oracle leaking plaintext**
   *Component:* Data channel compression (`comp-lzo`, `compress`)
   *Precedent:* the VORACLE attack class

9. **Weak or legacy cryptographic defaults, with no forward secrecy in static-key mode**
   *Component:* Data channel cipher negotiation (`crypto.c`, `ssl_ncp.c`)
   *Issues:* 64-bit block ciphers such as BF-CBC are exposed to SWEET32, and static-key / `--secret` mode has no forward secrecy

10. **Traffic leakage outside the tunnel via routing/DHCP manipulation**
    *Component:* Threat model / client routing design (`route.c`, pushed options, platform network config)
    *Precedent:* the TunnelVision and TunnelCrack (LocalNet/ServerIP) attacks. A related concern is insufficient sanitization of server-pushed options and control messages.