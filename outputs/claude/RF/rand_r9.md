**Correction:** I don't believe Brookings published a report by that title. The report you're likely thinking of is **RAND Corporation's "Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models"** (Nevo et al.). An interim version came out in late 2023 and the full report in 2024. That report identified **38 attack vectors grouped into 9 categories**.

The list below is my best reconstruction. The category structure is fairly reliable, but the exact wording, ordering, and placement of individual vectors may differ from the original. Please verify against the RAND report before citing it.

### 1. Running unauthorized code
1. Exploiting vulnerabilities that already have patches (n-days)
2. Exploiting reported but not-yet-patched vulnerabilities
3. Finding and exploiting individual zero-days
4. Large-scale access to zero-days (state-level stockpiles)
5. Malicious code delivered via email, web, or files (e.g., phishing payloads)

### 2. Compromising existing credentials
6. Social engineering to obtain credentials
7. Password guessing, brute-forcing, or cracking
8. Stealing credentials or tokens from devices
9. Session hijacking or token replay
10. Compromising MFA or identity providers

### 3. Undermining the access control system itself
11. Exploiting vulnerabilities in access-control or identity systems
12. Privilege escalation
13. Abusing misconfigured permissions
14. Tampering with logging and monitoring to evade detection

### 4. Bypassing the primary security system
15. Accessing copies of weights stored in unexpected or unsecured locations
16. Exploiting backups, logs, or developer environments
17. Exfiltration through legitimate but unmonitored channels
18. Abusing legitimate access in unintended ways

### 5. Nontrivial access to data or networks
19. Digital side-channel attacks
20. Physical or electromagnetic side channels (e.g., TEMPEST-style)
21. Cryptographic attacks against encryption protecting weights
22. Covert channels for exfiltration through air gaps or restricted networks

### 6. Unauthorized physical access
23. Direct physical access to servers or data centers
24. Implanting malicious hardware (e.g., USB or network implants)
25. Theft of physical devices or storage media
26. Evil-maid or tampering attacks on employee devices

### 7. Supply chain attacks
27. Compromised open-source software dependencies
28. Compromised commercial software vendors
29. Compromised hardware or firmware supply chain
30. Compromised cloud or service providers
31. Compromised ML-specific tooling or infrastructure

### 8. Human intelligence
32. Bribery
33. Extortion or coercion
34. Ideological or other recruitment of existing insiders
35. Planting insiders (infiltration via hiring)

### 9. AI-specific attack vectors
36. Model extraction or distillation via API queries
37. Prompt-triggered code execution or exploitation of model-integrated tools
38. Intentional ML backdoors or poisoning that enable later access

For authoritative details, see RAND report RR-A2849-1, which also maps these vectors to attacker capability levels (OC1–OC5) and proposes security levels (SL1–SL5).