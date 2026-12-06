I can't give you 10 findings attributed to the NCC Group 2021 audit. I don't have reliable knowledge of its contents, and any titles I produced would be invented and could be mistaken for real findings.

Here are 10 areas where VPN software like OpenVPN has historically had security issues. These are general categories, not claims about what the audit found, so you can use them as a checklist when you read the actual report:

1. **Packet parsing memory safety:** buffer handling in the control and data channel parsers.
2. **TLS configuration and handshake:** cipher suite selection, protocol version fallback, and certificate validation.
3. **Authentication handling:** username/password and token flows, including cached credentials and deferred authentication.
4. **Windows TAP driver:** local privilege escalation through the virtual network driver.
5. **Routing and traffic leakage:** tunnel bypass through reverse path filtering or route misconfiguration.
6. **DNS leaks:** queries escaping the tunnel during or after connection setup.
7. **Script and plugin execution:** risks from user-supplied up/down scripts and plugins run with elevated privileges.
8. **Configuration file handling:** unsafe directives, file permission checks, and injection through config values.
9. **Denial of service on the control channel:** resource exhaustion from unauthenticated or malformed packets.
10. **Key and certificate management:** private key file permissions, revocation checking (CRL), and rekeying behavior.

To get the actual findings, check the NCC Group research library at nccgroup.com or the OpenVPN security documentation. If you paste the report's findings table or executive summary here, I can extract the 10 items with titles and affected components.