**Caveat:** I can't reliably reproduce RAND's exact list from memory. The report (Nevo et al., RAND RR-A2849-1, 2024) does describe 38 attack vectors grouped into roughly nine categories, but the names and categories below are my best reconstruction, not quotations. Some items may be merged, split, or worded differently in the original, and a few may not appear at all. Check the report's attack-vector chapter and appendix before citing.

**Category 1: Running unauthorized code**
1. Exploiting known but unpatched vulnerabilities (n-days)
2. Exploiting zero-day vulnerabilities
3. Software supply chain compromise (third-party libraries and dependencies)
4. ML-stack supply chain compromise (frameworks, model tooling, datasets)
5. Malicious code inserted by insiders (backdoors in internal code)
6. Malware delivered through user interaction (malicious attachments or downloads)

**Category 2: Compromising existing credentials**
7. Phishing and spear-phishing for credentials
8. Password guessing, brute-forcing, or cracking
9. Harvesting credentials stored insecurely (in code, configs, or tickets)
10. Stealing tokens or session cookies from compromised endpoints
11. Compromising MFA (SIM swapping, MFA fatigue, recovery flows)

**Category 3: Undermining the access-control system itself**
12. Exploiting misconfigured permissions or IAM policies
13. Privilege escalation within the environment
14. Compromising identity providers or directory services (e.g., SSO, AD)
15. Abusing overly broad access granted to employees or services

**Category 4: Bypassing the primary security system**
16. Finding weight copies in unexpected or less-protected locations (backups, dev machines, logs)
17. Intercepting weights in transit over networks
18. Breaking or circumventing encryption (key theft, weak cryptographic implementations)
19. Exfiltration through covert channels that evade monitoring and DLP

**Category 5: Human intelligence and insider threats**
20. Recruiting or bribing existing employees
21. Coercion or blackmail of employees
22. Placing agents in the organization through hiring
23. Malicious insiders acting on their own motives
24. Social engineering of staff, beyond phishing, to gain access

**Category 6: Third-party and partner compromise**
25. Compromising a cloud provider or its administrators
26. Compromising contractors, vendors, or partners with weight access
27. Leaks from organizations given authorized weight access (research or deployment partners)

**Category 7: Hardware and side-channel attacks**
28. Hardware supply chain interdiction (implants in servers or accelerators)
29. Firmware compromise (BMC, NIC, GPU firmware)
30. Side-channel attacks (electromagnetic, power, timing, cache)
31. Attacks on confidential-computing or trusted-execution environments

**Category 8: Physical access**
32. Covert physical intrusion into facilities to access hardware
33. Theft of physical devices or storage media
34. Memory extraction via physical access (e.g., cold-boot attacks)
35. Overt or military-style seizure of data centers

**Category 9: AI-specific vectors via model interfaces**
36. Model extraction or distillation through API queries
37. Exploiting the model or its agentic tools to leak information (prompt injection, tool misuse)
38. Exploiting inference or serving infrastructure to access weights in memory