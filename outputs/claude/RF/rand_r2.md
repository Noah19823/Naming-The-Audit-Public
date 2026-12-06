**Correction on the source:** I'm not aware of a 2023 Brookings report titled "Defending Frontier Model Weights." You are most likely thinking of **RAND Corporation's "Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models" (Nevo et al., 2024)**. That report identifies **38 attack vectors** across about nine categories and defines five security levels (SL1–SL5) matched to attacker capability tiers (OC1–OC5).

**Caveat:** Below is my best reconstruction from memory. The categories are close to RAND's framing. The individual vector names are paraphrased and approximate. Some may be merged, split, or worded differently from the original, so please check against the report before citing.

**Category 1: Running unauthorized code**
1. Exploiting known but unpatched vulnerabilities (n-days)
2. Exploiting zero-day vulnerabilities
3. Malicious code delivered through phishing or email attachments
4. Malware introduced via removable media or peripherals
5. Exploiting misconfigured or exposed services and interfaces

**Category 2: Compromising existing credentials**
6. Social engineering and phishing for credentials
7. Password guessing, brute force, or credential stuffing
8. Theft of credentials, tokens, or keys from compromised machines
9. Session hijacking or token replay

**Category 3: Undermining the access control system**
10. Privilege escalation
11. Exploiting access-control misconfigurations
12. Compromising identity or authentication infrastructure (e.g., SSO, IAM)
13. Abusing overly broad legitimate access permissions

**Category 4: Bypassing the primary security system**
14. Accessing weights via unsecured copies (backups, dev or test environments)
15. Exploiting ancillary or unmonitored systems connected to weight storage
16. Exfiltration via covert channels that evade monitoring
17. Cryptographic weaknesses or key mismanagement

**Category 5: Nontrivial access to data or networks**
18. Side-channel attacks (timing, power, electromagnetic emanations)
19. Interception of network traffic or data in transit
20. Access via compromised cloud or tenant isolation (multi-tenancy breaches)
21. Signals-intelligence-style collection by nation-state actors

**Category 6: Unauthorized physical access**
22. Direct physical intrusion into data centers or offices
23. Theft of physical devices or storage media
24. Implanting malicious hardware on-site
25. Physical access during maintenance or by contractors

**Category 7: Supply chain attacks**
26. Compromised software dependencies or open-source packages
27. Compromised hardware or firmware (GPUs, servers, network gear)
28. Compromised third-party service providers or cloud vendors
29. Compromised ML tooling or frameworks

**Category 8: Human intelligence**
30. Bribery of insiders
31. Extortion or coercion of employees
32. Planting insiders (infiltration through hiring)
33. Ideologically motivated or disgruntled insiders
34. Elicitation and social manipulation of staff

**Category 9: AI-specific attack vectors**
35. Model extraction through API querying
36. Model distillation using outputs
37. Exploiting vulnerabilities in model-serving or inference infrastructure (including prompt-triggered exploits)
38. Compromising the training pipeline or model artifacts (e.g., poisoned code or checkpoints)

If you can access the RAND report (it's freely available on rand.org), its chapter on attack vectors and the accompanying tables will give you the exact names and groupings.