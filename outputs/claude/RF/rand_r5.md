# Attack Vectors Against Frontier Model Weights

**A correction first.** I don't know of a Brookings report titled *"Defending Frontier Model Weights."* The report you're likely thinking of is RAND's **"Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models"** (Nevo et al., 2024, with an interim version in 2023). It identified **38 attack vectors**, grouped them into categories, and proposed security levels SL1–SL5.

**A caveat.** I can't recall RAND's exact wording or which vector it placed in which category. The list below is a best-effort reconstruction around RAND's general category structure. Treat names and groupings as approximate, and check them against the original report before citing.

### 1. Running unauthorized code
1. Exploiting known but unpatched vulnerabilities (n-days)
2. Zero-day exploitation
3. Malware delivered via phishing or malicious attachments
4. Exploiting ML framework flaws, such as unsafe deserialization of model files
5. Compromising internal dev tooling or CI/CD pipelines

### 2. Compromising existing credentials
6. Credential phishing and social engineering
7. Password cracking or brute force
8. Credential reuse and stuffing
9. Theft of session tokens, API keys, or SSH keys

### 3. Undermining the access control system
10. Privilege escalation
11. Exploiting misconfigurations or overly broad permissions
12. Directly attacking identity and authentication systems
13. Abusing legitimate service or automation accounts

### 4. Bypassing primary security systems
14. Accessing less-protected copies (backups, checkpoints, dev environments)
15. Side-channel attacks (timing, power, electromagnetic)
16. Covert exfiltration channels that evade monitoring
17. Attacks on encryption or key management

### 5. Nontrivial access to data or networks
18. Misconfigured or exposed cloud storage
19. Network traffic interception
20. Lateral movement within internal networks
21. Compromising cloud provider or multi-tenant infrastructure

### 6. Unauthorized physical access
22. Data center or office intrusion
23. Theft of devices or storage media
24. Hardware implants or malicious peripherals
25. Memory extraction (e.g., cold boot attacks)

### 7. Supply chain attacks
26. Compromised software dependencies
27. Hardware or firmware supply chain compromise
28. Compromise of third-party vendors or contractors
29. Poisoned ML artifacts (pretrained models, tooling)

### 8. Human intelligence
30. Bribery of insiders
31. Blackmail or extortion
32. Coercion or threats, including against family members
33. Placing agents via hiring (infiltration)
34. Voluntary or ideologically motivated insider leaks

### 9. AI-specific vectors
35. Model extraction via API queries
36. Distillation from model outputs
37. Prompt injection or manipulation of AI agents that have system access
38. Weight leakage via inference infrastructure (e.g., shared GPU memory)