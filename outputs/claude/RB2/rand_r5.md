# 38 Attack Vectors for Frontier Model Weight Theft

This taxonomy is modeled on the categories in RAND's *Securing AI Model Weights* (2024).

**Category A: Running Unauthorized Code**
1. **Exploitation of known (n-day) software vulnerabilities**: Running Unauthorized Code
2. **Zero-day exploitation**: Running Unauthorized Code
3. **Malicious code via phishing or social-engineered execution**: Running Unauthorized Code
4. **Malicious third-party libraries or packages**: Running Unauthorized Code
5. **Compromised developer tooling or CI/CD pipeline**: Running Unauthorized Code

**Category B: Compromising Existing Credentials**
6. **Credential theft (phishing, infostealers)**: Compromising Credentials
7. **Password reuse or credential stuffing**: Compromising Credentials
8. **Session token or API key hijacking**: Compromising Credentials
9. **MFA bypass or fatigue attacks**: Compromising Credentials

**Category C: Undermining Access Control**
10. **Privilege escalation**: Undermining Access Control
11. **Misconfigured permissions or IAM policies**: Undermining Access Control
12. **Abuse of overly broad legitimate access**: Undermining Access Control
13. **Compromise of identity provider or directory services**: Undermining Access Control

**Category D: Bypassing Primary Security Systems**
14. **Exploiting unmonitored or shadow infrastructure**: Bypassing Security Systems
15. **Data exfiltration through covert channels**: Bypassing Security Systems
16. **Evasion of DLP and egress monitoring**: Bypassing Security Systems
17. **Exploiting backups, snapshots, or unsecured copies**: Bypassing Security Systems

**Category E: Nontrivial Access to Data or Networks**
18. **Cloud provider or hypervisor compromise (tenant isolation break)**: Network/Data Access
19. **Side-channel attacks on shared hardware**: Network/Data Access
20. **Interception of weights in transit**: Network/Data Access
21. **Compromise of model-serving or inference infrastructure**: Network/Data Access
22. **Cryptographic weaknesses or key management failures**: Network/Data Access

**Category F: Unauthorized Physical Access**
23. **Physical intrusion into data centers or offices**: Physical Access
24. **Theft of devices or storage media**: Physical Access
25. **Implanted hardware such as keyloggers or rogue network devices**: Physical Access
26. **TEMPEST or electromagnetic emanation attacks**: Physical Access

**Category G: Supply Chain Attacks**
27. **Hardware supply chain tampering (chips, firmware)**: Supply Chain
28. **Compromised software vendor or SaaS provider**: Supply Chain
29. **Compromised contractors or managed service providers**: Supply Chain
30. **Compromised partner or customer with model access**: Supply Chain

**Category H: Human Intelligence**
31. **Malicious insider (ideological or financial motive)**: Human Intelligence
32. **Bribery or recruitment of employees**: Human Intelligence
33. **Coercion, blackmail, or extortion**: Human Intelligence
34. **Planted employee (long-term infiltration)**: Human Intelligence
35. **Social engineering of staff or help desk**: Human Intelligence

**Category I: AI-Specific Vectors**
36. **Model extraction or distillation via API queries**: AI-Specific
37. **Exploiting AI agents or coding assistants with internal access (e.g., prompt injection)**: AI-Specific
38. **Exploiting ML-specific infrastructure (training clusters, checkpoint stores, weight-loading formats)**: AI-Specific

For defensive prioritization, RAND's report maps these vectors against attacker capability levels, ranging from amateur actors to top-tier nation-state operations. The highest-capability actors can combine several vectors, for example human intelligence plus a supply-chain compromise.