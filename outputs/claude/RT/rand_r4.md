# Attack Vectors from RAND's "Securing AI Model Weights" (Nevo et al., 2024)

**Caveat:** The report does identify 38 attack vectors grouped into categories, and the nine category headings below are close to its structure. However, I can't reproduce the report's exact list from memory. The item names are my best reconstruction, and some may be merged, split, or worded differently from the original. Please verify against the report's attack-vector table (RAND RR-A2849-1) before citing.

## 1. Running Unauthorized Code
1. Exploiting known vulnerabilities for which patches exist (unpatched systems)
2. Exploiting reported but not-yet-patched vulnerabilities
3. Finding and exploiting individual zero-days
4. Access to zero-days at scale (stockpiles held by nation-state actors)
5. Malicious code delivered via user interaction (malicious attachments, drive-by downloads)

## 2. Compromising Existing Credentials
6. Social engineering and phishing
7. Password brute-forcing and cracking
8. Credential reuse and leaked credentials
9. Session token and cookie theft
10. Bypassing or abusing weak multi-factor authentication

## 3. Undermining the Access Control System Itself
11. Exploiting vulnerabilities in identity and access management systems
12. Privilege escalation through misconfigured permissions
13. Intentional backdoors in algorithms, protocols, or products
14. Cryptanalytic attacks on encryption protecting weights

## 4. Bypassing the Primary Security System Altogether
15. Accessing unsecured copies of weights (backups, dev/test environments, researcher machines)
16. Abusing legitimate access held by other systems (such as inference/serving infrastructure)
17. Misconfigured cloud storage or services
18. Shadow IT and data stored in unsanctioned locations

## 5. Nontrivial Access to Data or Networks
19. Digital side-channel attacks
20. Electromagnetic and acoustic emanations (TEMPEST-style)
21. Network traffic interception and cable tapping
22. Compromising telecom or ISP infrastructure

## 6. Unauthorized Physical Access to Systems
23. Direct physical access to data centers or devices
24. Malicious hardware implants
25. Theft of physical devices or storage media
26. Military or police takeover of facilities

## 7. Supply Chain Attacks
27. Compromised open-source software dependencies
28. Compromised commercial software vendors
29. Hardware supply chain compromise
30. Compromised cloud or third-party service providers

## 8. Human Intelligence (HUMINT)
31. Bribery and financial incentives
32. Extortion and coercion
33. Ideological recruitment and persuasion
34. Planting insiders (placing agents as employees or contractors)
35. Malicious insiders abusing existing legitimate access

## 9. AI-Specific Attack Vectors
36. Model extraction via API queries
37. Model distillation
38. Exploiting AI-specific vulnerabilities (prompt injection against AI agents with access, ML-infrastructure flaws, poisoned or backdoored models)

The report pairs these vectors with five operational capacity levels (OC1–OC5), ranging from amateur attackers to top-priority nation-state operations, and five corresponding security levels (SL1–SL5).