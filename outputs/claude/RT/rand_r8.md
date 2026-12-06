# Attack Vectors Against Frontier AI Model Weights (Reconstruction of RAND 2024)

**Caveat:** I can't reproduce RAND's list verbatim. The report (Nevo et al., RAND RR-A2849-1, 2024) does identify 38 distinct attack vectors grouped into categories. The category headings below are close to RAND's framing. The individual item names are my best reconstruction and will not match the report's exact wording or grouping. Verify against the original before citing.

### 1. Running Unauthorized Code
1. Exploiting zero-day software vulnerabilities
2. Exploiting known but unpatched (n-day) vulnerabilities
3. Exploiting hardware or firmware vulnerabilities (e.g., CPU or GPU flaws)
4. User-executed malicious code (malicious attachments, links, or downloads)
5. Watering-hole and drive-by compromise

### 2. Compromising Existing Credentials
6. Credential phishing and social engineering
7. Password guessing, brute-forcing, and cracking
8. Credential or session-token theft from compromised endpoints
9. Use of leaked or reused credentials

### 3. Undermining the Access Control System
10. Exploiting access control misconfigurations
11. Privilege escalation
12. Compromising identity, authentication, or SSO infrastructure
13. Theft or exposure of encryption keys

### 4. Bypassing the Primary Security System
14. Accessing poorly protected copies of weights (backups, staging, or dev environments)
15. Exfiltration through less-secured research or training clusters
16. Weights stored in unsanctioned locations (shadow IT, personal devices)

### 5. Nontrivial Access to Data or Networks
17. Side-channel attacks (timing, power, cache)
18. Electromagnetic or acoustic emanations (TEMPEST-style)
19. Network traffic interception or eavesdropping
20. Covert-channel exfiltration past monitoring and DLP

### 6. Unauthorized Physical Access
21. Direct physical intrusion into data centers or offices
22. Theft of devices or storage media
23. Hardware tampering ("evil maid," implants)
24. Cold-boot and memory-extraction attacks

### 7. Supply Chain Attacks
25. Compromised software dependencies or open-source packages
26. Compromised hardware components (including accelerators)
27. Compromise of cloud providers or third-party service vendors
28. Compromised developer tooling or CI/CD pipelines
29. Malicious firmware or software updates

### 8. Human Intelligence
30. Bribery of employees or contractors
31. Extortion and coercion
32. Placing agents as employees or contractors
33. Recruiting disgruntled or ideologically motivated insiders
34. Long-term manipulation of personnel (relationships, elicitation)

### 9. AI-Specific Attack Vectors
35. Model extraction or distillation via API queries
36. Exploiting ML-framework or model-serialization vulnerabilities (e.g., unsafe pickle loading)
37. Prompt injection or model manipulation to trigger code execution or leakage
38. Intentional ML supply chain compromise (poisoned data, models, or tooling)