# Attack Vectors Against Frontier AI Model Weights (Reconstruction of RAND 2024)

**Caveat:** I can't reproduce RAND's exact list from memory. The report by Nevo, Lahav, Karpur, Bar-On, Bradley and Alstott does describe about 38 attack vectors grouped into categories, and many of the items below match its content. However, some names, the category assignments, and possibly several specific items are my reconstruction rather than RAND's wording. Check the original report (RR-A2849-1) before citing anything.

### Category 1: Running Unauthorized Code
1. **Exploiting patched (n-day) vulnerabilities:** targeting systems that haven't applied available patches
2. **Exploiting reported but unpatched vulnerabilities:** acting in the window before a fix exists
3. **Finding and exploiting individual zero-days:** novel vulnerabilities discovered by the attacker
4. **Direct access to zero-days at scale:** large stockpiles typical of nation-states
5. **Prompt-triggered code execution:** abusing model-integrated tools or agents to run code
6. **Malicious serialized model or data files:** code execution through unsafe deserialization

### Category 2: Compromising Existing Credentials
7. **Social engineering and phishing**
8. **Password brute-forcing and cracking**
9. **Credential or token theft from compromised endpoints**
10. **Exploiting credential reuse or leaked credentials**

### Category 3: Undermining the Access Control System
11. **Exploiting flaws in authentication or authorization systems**
12. **Privilege escalation**
13. **Compromising identity providers or SSO infrastructure**
14. **Abusing misconfigured or overly broad permissions**

### Category 4: Bypassing the Primary Security System
15. **Accessing unsecured copies of the weights,** such as backups, dev or test environments, and research clusters
16. **Exploiting shadow IT or unsanctioned systems**
17. **Abusing legitimate admin tools or internal APIs**
18. **Exfiltration through unmonitored channels**

### Category 5: Nontrivial Access to Data or Networks
19. **Side-channel attacks** using timing, power, or cache behavior
20. **Electromagnetic or acoustic emanations** (TEMPEST-style attacks)
21. **Cryptanalytic attacks** on encryption protecting the weights
22. **Interception of data in transit**
23. **Cloud or hypervisor compromise,** including multi-tenant breakout

### Category 6: Unauthorized Physical Access
24. **Direct physical access to sensitive systems**
25. **Implanting hidden hardware,** such as implants and keyloggers
26. **Theft of physical media or devices**
27. **Military or armed takeover of facilities**

### Category 7: Supply Chain Attacks
28. **Compromised software dependencies**
29. **Compromised hardware supply chain**
30. **Compromised third-party vendors or service providers**
31. **Compromised ML frameworks or tooling**
32. **Malicious firmware or software updates**

### Category 8: Human Intelligence
33. **Bribery**
34. **Extortion and coercion**
35. **Insertion of agents,** meaning placing operatives as employees
36. **Recruiting disgruntled or ideologically motivated insiders**

### Category 9: AI-Specific Vectors
37. **Model extraction** through large-scale API querying
38. **Model distillation** to replicate capabilities from outputs