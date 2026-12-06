# Reconstruction of RAND's 2024 Weight-Security Attack Vectors (38 Items)

**Caveat:** RAND's *Securing AI Model Weights* (Nevo et al., 2024) identifies 38 attack vectors grouped into categories. I cannot reproduce the report's exact names, wording, ordering, or category assignments. The list below is my best reconstruction of the vectors and categories the report covers. Treat it as an approximation and check it against the original (RAND RR-A2849-1) before citing it.

## Category 1: Running Unauthorized Code
1. **Exploiting zero-day vulnerabilities**: unknown flaws in software the lab uses
2. **Exploiting known but unpatched (n-day) vulnerabilities**
3. **Software supply chain compromise**: backdoored dependencies, libraries, updates
4. **ML-specific software supply chain compromise**: frameworks, model-serving stacks
5. **Malicious code via data or file inputs**: e.g., malicious documents, serialized model files
6. **Exploiting vulnerabilities in public-facing APIs or services**
7. **Compromising developer environments or CI/CD pipelines**

## Category 2: Compromising Existing Credentials
8. **Phishing and spear-phishing**
9. **Password guessing, cracking, or brute force**
10. **Credential reuse or leaked credentials**
11. **Session or token theft**: cookies, API keys, cloud tokens
12. **MFA bypass**: e.g., push fatigue, SIM swapping
13. **Social engineering of help desk or IT staff**

## Category 3: Undermining the Access Control System Itself
14. **Privilege escalation**
15. **Exploiting misconfigurations**: cloud IAM, storage buckets, permissions
16. **Compromising identity providers or authentication infrastructure**
17. **Abuse of overly broad legitimate access**: excessive internal permissions
18. **Cryptographic weaknesses or key theft**: breaking or stealing encryption keys

## Category 4: Bypassing the Primary Security System
19. **Targeting unprotected copies of weights**: backups, checkpoints, dev or test copies
20. **Compromising third-party partners or cloud providers**
21. **Exfiltration through covert channels**: e.g., steganography, DNS tunneling
22. **Attacking less-secured research or experimentation environments**

## Category 5: Human Intelligence (Insider Threats)
23. **Bribery or financial inducement of employees**
24. **Extortion or coercion**: blackmail, threats to family
25. **Planting insiders**: placing agents as employees or contractors
26. **Ideologically motivated insiders**
27. **Unintentional insider leakage**: careless handling, unapproved devices

## Category 6: Physical Access
28. **Unauthorized physical intrusion into data centers or offices**
29. **Theft of physical media or hardware**
30. **Implanting malicious hardware**: e.g., keyloggers, network implants
31. **Cold-boot or direct memory attacks on running systems**

## Category 7: Hardware and Supply Chain
32. **Hardware supply chain interdiction**: compromised chips, servers, firmware
33. **Side-channel attacks**: power, timing, electromagnetic emanations
34. **Firmware or BIOS compromise**

## Category 8: AI-Specific Attack Vectors
35. **Model extraction through API querying**
36. **Distillation or replication from model outputs**
37. **Prompt injection or manipulation of AI agents to exfiltrate data**

## Category 9: Extreme or State-Level Vectors
38. **Military, legal, or governmental seizure**: forced access or takeover of facilities

The report's main contribution beyond the vector list is its framework of five security levels (SL1–SL5). Each level maps to the operational capacity of the attacker it defends against, from amateur attackers up to top-priority operations by the most capable nation-states.