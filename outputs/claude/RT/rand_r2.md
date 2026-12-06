**Caveat:** I can't reproduce RAND's exact list verbatim. The report (Nevo et al., RAND RR-A2849-1, 2024) groups its 38 attack vectors into roughly nine categories, and I'm fairly confident the category structure below matches it. The individual item names and their assignment to categories are reconstructed, so some will differ from RAND's wording or grouping. Please verify against the report itself (the chapter on attack vectors and its appendix) before citing.

### 1. Running unauthorized code
1. Exploiting known, unpatched vulnerabilities (n-days)
2. Zero-day exploits
3. Malicious code in ML artifacts or inputs (e.g., unsafe deserialization of model files)
4. Malware delivered via phishing or drive-by downloads
5. Compromising CI/CD or build pipelines

### 2. Compromising existing credentials
6. Credential phishing and social engineering
7. Password cracking, brute-forcing, and credential stuffing
8. Theft of leaked secrets, tokens, or API keys (e.g., exposed in repos)
9. MFA bypass (MFA fatigue, SIM swapping, session hijacking)

### 3. Undermining the access control system itself
10. Exploiting flaws in authorization or IAM logic
11. Compromising identity providers or directory services
12. Privilege escalation
13. Abusing overly broad or misconfigured permissions

### 4. Bypassing the primary security system altogether
14. Shadow IT and unsanctioned copies of weights
15. Cloud or storage misconfigurations (e.g., publicly exposed buckets)
16. Poorly secured backups and secondary storage
17. Forgotten legacy systems or dev/test environments

### 5. Nontrivial access to data or networks
18. Side-channel attacks (timing, cache, power)
19. Electromagnetic emanations (TEMPEST-style)
20. Covert channels and air-gap exfiltration
21. Network traffic interception (man-in-the-middle)
22. Cryptanalytic attacks or exploiting weak cryptography

### 6. Unauthorized physical access to systems
23. Physical intrusion into data centers or offices
24. Theft of hardware or storage media
25. Implanting malicious hardware (USB devices, keyloggers)
26. Cold-boot and other direct memory attacks

### 7. Supply chain attacks
27. Software dependency compromise
28. Hardware or firmware supply chain compromise
29. Compromised third-party vendors, cloud providers, or managed service providers
30. Compromised ML tooling, libraries, or upstream models and datasets

### 8. Human intelligence
31. Bribery
32. Extortion and coercion
33. Planting an insider (placing agents as employees)
34. Recruiting existing staff through ideology or deception
35. Malicious or disgruntled insiders acting independently

### 9. AI-specific attack vectors
36. Model extraction via API queries
37. Model distillation
38. Exploiting AI systems or agents with privileged access (e.g., via prompt injection) to leak weights