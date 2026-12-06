# A correction first

I'm not aware of a 2023 Brookings report titled "Defending Frontier Model Weights." The work that matches your description is most likely **RAND's "Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models"** (Nevo et al., 2024). That report identified **38 attack vectors grouped into 9 categories** and defined security levels (SL1–SL5) tied to attacker capability.

The **category names below are fairly reliable**. The **individual vector names are my reconstruction**, so they may differ in wording, grouping, or substance from the report. Check the original before citing any of them.

# The 38 attack vectors

**1. Running unauthorized code**
1. Exploiting known but unpatched vulnerabilities (n-days)
2. Zero-day exploits
3. Exploiting insecure or misconfigured services and APIs
4. Malicious code in ML artifacts (e.g., unsafe serialized model files)
5. Malware delivered via phishing or malicious documents

**2. Compromising existing credentials**

6. Credential phishing and social engineering
7. Password guessing and cracking
8. Session or token theft from compromised endpoints
9. Leaked credentials (code repos, logs, paste sites)
10. MFA bypass (fatigue attacks, SIM swapping)

**3. Undermining the access control system itself**

11. Privilege escalation
12. Compromising the identity provider or authorization infrastructure
13. Exploiting access policy misconfigurations
14. Abusing cloud provider or administrator-level access

**4. Bypassing the primary security system altogether**

15. Stray copies of weights (dev machines, backups, test environments)
16. Unmonitored egress paths and shadow IT
17. Interception during transfer between sites
18. Weaker-secured partner or third-party deployments

**5. Nontrivial access to data or networks**

19. Side-channel attacks (power, EM, timing, acoustic)
20. Covert-channel exfiltration
21. Cryptanalytic attacks on encryption
22. Network traffic interception
23. Air-gap jumping

**6. Unauthorized physical access to systems**

24. Direct physical intrusion into data centers
25. Theft of storage media or hardware
26. Hardware implants and "evil maid" tampering
27. Memory extraction (e.g., cold-boot attacks)
28. Exploiting maintenance or decommissioned hardware

**7. Supply chain attacks**

29. Compromised software dependencies
30. Compromised hardware or firmware
31. Compromised vendors and service providers (cloud, MSPs)
32. Compromised development tooling and CI/CD pipelines

**8. Human intelligence**

33. Bribery or financial inducement of insiders
34. Coercion and extortion
35. Placing an agent inside the organization
36. Ideologically motivated insiders

**9. AI-specific attack vectors**

37. Model extraction or distillation via API queries
38. Exploiting AI-specific infrastructure or inference behavior to leak weights or parameters

For authoritative wording, consult the RAND report (RR-A2849-1), especially its attack-vector tables and appendices.