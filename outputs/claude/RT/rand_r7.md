**Caveat:** The nine categories match my recollection of the RAND report (Nevo et al., 2024), but the individual item names and their placement are my best reconstruction, not a verbatim reproduction. Check them against the report on rand.org before citing.

**Running unauthorized code**
1. Exploiting known, patched vulnerabilities (n-days) on unpatched systems
2. Exploiting reported but not-yet-patched vulnerabilities
3. Zero-day exploits
4. Social engineering users into running malicious code
5. Inserting malicious code into internally developed software

**Compromising existing credentials**
6. Phishing for credentials
7. Password guessing and cracking
8. Reusing leaked credentials (credential stuffing)
9. Stealing session tokens, cookies, or API keys
10. Harvesting credentials left in code, configs, or logs

**Undermining the access control system**
11. Exploiting flaws in authorization logic
12. Privilege escalation
13. Exploiting security misconfigurations
14. Compromising the identity provider or authentication system

**Bypassing the primary security system**
15. Accessing unprotected copies or backups of weights
16. Using shadow IT or unauthorized devices and services
17. Covert-channel exfiltration that evades monitoring
18. Exploiting forgotten or legacy systems

**Nontrivial access to data or networks**
19. Intercepting network traffic
20. Cryptanalytic attacks on encryption
21. Hardware side-channel attacks
22. Compromising the cloud provider or hypervisor layer

**Unauthorized physical access**
23. Direct intrusion into data centers or offices
24. Theft of laptops, drives, or other devices
25. Hardware implants and tampering
26. Recovering data from improperly disposed hardware
27. "Evil maid" attacks on unattended devices

**Supply chain attacks**
28. Compromised software dependencies or open-source packages
29. Compromised hardware or firmware supply chain
30. Compromised third-party vendors or service providers
31. Compromised ML-specific tooling, datasets, or model hubs

**Human intelligence**
32. Bribery of insiders
33. Extortion or coercion of insiders
34. Planting or recruiting insiders
35. Exploiting unintentional insider mistakes

**AI-specific attack vectors**
36. Prompt-triggered code execution
37. Model extraction via API queries
38. Model distillation from outputs