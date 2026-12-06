# Correcting the Source

I don't believe Brookings published a 2023 report called "Defending Frontier Model Weights." The report you likely mean is **RAND's "Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models"** (Nevo, Lahav, Karpur, Bar-On, Bradley, and Alstott; published 2024). It identified **38 distinct attack vectors** grouped into roughly **nine categories**, and it mapped them against attacker capability levels (OC1–OC5) and five proposed security levels (SL1–SL5).

I can't reproduce the exact list from memory. Below is my best reconstruction. The category names are fairly close to the original, but individual vector names and their category assignments are approximate. Please check them against the RAND report (RR-A2849-1) before citing.

## Best-Effort Reconstruction (38 items)

**1. Running unauthorized code**
1. Exploiting known (n-day) software vulnerabilities
2. Exploiting zero-day vulnerabilities
3. Exploiting misconfigurations in exposed services
4. Malicious code via compromised development tools or ML frameworks
5. Code execution through the model inference or serving interface

**2. Compromising existing credentials**
6. Phishing and spear-phishing
7. Password guessing, cracking, or brute force
8. Credential reuse from third-party breaches
9. Theft of session tokens, API keys, or secrets
10. Compromising authentication devices or MFA bypass

**3. Undermining the access control system**
11. Privilege escalation
12. Exploiting flaws in identity or permission management
13. Abusing overly permissive access policies
14. Tampering with logging or monitoring to evade detection

**4. Bypassing primary security systems**
15. Accessing weights in unprotected copies (backups, dev environments)
16. Exfiltration through unmonitored channels
17. Exploiting shadow IT or unmanaged devices
18. Accessing weights in memory or during transit

**5. Nontrivial access to data or networks**
19. Side-channel attacks (timing, power, electromagnetic)
20. Cryptographic attacks or weaknesses in encryption implementation
21. Interception of network traffic
22. Covert or air-gap-bridging exfiltration techniques

**6. Unauthorized physical access**
23. Physical intrusion into data centers or offices
24. Theft of hardware or storage media
25. Direct hardware access attacks (e.g., cold boot, DMA)
26. Implanting devices on-site

**7. Supply chain attacks**
27. Compromised hardware (chips, firmware)
28. Compromised software dependencies or libraries
29. Compromised cloud or hosting providers
30. Compromised third-party vendors or contractors

**8. Human intelligence**
31. Bribery of insiders
32. Extortion or coercion of employees
33. Placing malicious insiders (infiltration through hiring)
34. Malicious current or former employees
35. Social engineering of staff for access

**9. AI-specific vectors**
36. Model extraction or distillation via API queries
37. Prompting or manipulating the model to leak information
38. Compromising ML-specific infrastructure (training pipelines, checkpointing)

## A Caveat

The RAND report emphasizes that the most capable attackers, such as top state programs at OC5, can combine these vectors. Its main conclusion is that defending against such actors requires measures beyond current industry norms: confidential computing, strict limits on weight copies, hardened insider-threat programs, and extensive red-teaming.