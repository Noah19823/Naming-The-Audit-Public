# Attack Vectors Against Frontier AI Model Weights (Reconstruction of RAND, 2024)

**Accuracy caveat:** The RAND report *Securing AI Model Weights* (Nevo et al., 2024) does identify 38 attack vectors grouped into categories, and the category structure below matches it reasonably well. However, I can't reproduce the exact item names, wording, or category assignment for every vector with confidence. Treat this as an approximate reconstruction and check it against the report (RAND RR-A2849-1) before citing it.

## A. Running Unauthorized Code
1. **N-day exploits:** exploiting known vulnerabilities for which patches exist but haven't been applied
2. **Reported-but-unpatched exploits:** using vulnerabilities that are disclosed but not yet fixed
3. **Zero-day exploits:** finding and exploiting previously unknown vulnerabilities
4. **ML-stack vulnerabilities:** exploiting flaws in ML frameworks, serving infrastructure, or accelerator software
5. **Malicious code via AI interfaces:** prompt injection or tool use leading to code execution
6. **Malware delivery:** phishing attachments, drive-by downloads, malicious links

## B. Compromising Existing Credentials
7. **Phishing and social engineering for credentials**
8. **Password brute-forcing and cracking**
9. **Credential reuse and stuffing:** using credentials leaked from other breaches
10. **Session token or API key theft**
11. **MFA bypass:** SIM swapping, MFA fatigue, or token interception

## C. Undermining the Access Control System
12. **Privilege escalation**
13. **Exploiting misconfigurations:** overly permissive IAM or storage buckets
14. **Abusing excessive standing permissions:** too many people with weight access
15. **Compromising the identity or authorization infrastructure:** directory services, key management systems

## D. Bypassing the Primary Security System
16. **Exposed or forgotten copies:** backups, research checkpoints, staging environments
17. **Interception of weights in transit:** between data centers or to partners
18. **Accidental public leakage:** misconfigured repositories or uploads
19. **Access via less-protected partner or customer deployments**

## E. Nontrivial Access to Data or Networks
20. **Model extraction via API queries:** reconstructing weights or functionality
21. **Distillation from model outputs**
22. **Side-channel attacks:** power, electromagnetic, acoustic, or timing
23. **Memory scraping and cold-boot attacks on accelerators or hosts**
24. **Covert-channel exfiltration:** bypassing data loss prevention and egress monitoring

## F. Unauthorized Physical Access
25. **Direct intrusion into data centers or offices**
26. **Theft of hardware or storage media**
27. **"Evil maid" or device tampering:** compromising unattended laptops or servers
28. **Malicious peripherals or hardware implants:** USB devices, network taps

## G. Supply Chain Attacks
29. **Compromised software dependencies or open-source packages**
30. **Compromised ML frameworks or developer tooling**
31. **Hardware supply chain tampering:** chips, servers, network gear
32. **Firmware compromise**
33. **Compromised cloud or third-party service providers**

## H. Human Intelligence / Insider Threats
34. **Bribery of employees or contractors**
35. **Extortion or coercion**
36. **Planting insiders:** placing agents through hiring
37. **Ideological or nationalist recruitment of existing staff**
38. **Negligent or unwitting insiders:** careless handling or manipulation

## Notes
- The report's main contribution beyond the vector list is its framework of **five operational capacity levels (OC1–OC5)**, ranging from amateurs to top-priority nation-state operations. It maps these to **five security levels (SL1–SL5)** with corresponding benchmark defenses.
- A key conclusion is that defending against the most capable state actors (SL5) is likely not achievable with current commercial practices. It would require significant R&D and government involvement.