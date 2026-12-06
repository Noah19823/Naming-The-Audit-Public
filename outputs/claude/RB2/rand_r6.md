# 38 Attack Vectors for Stealing Frontier AI Model Weights

This taxonomy follows the framework in RAND's *Securing AI Model Weights* (2024) and is intended for threat modeling and defensive prioritization.

## A. Running Unauthorized Code
1. **Exploiting known (n-day) software vulnerabilities** – *Software exploitation*
2. **Zero-day exploits** in OS, hypervisors, or ML frameworks – *Software exploitation*
3. **Software supply chain compromise** (malicious dependencies, compromised packages) – *Supply chain*
4. **Hardware/firmware supply chain compromise** (GPUs, NICs, BMCs) – *Supply chain*
5. **Malicious code in model artifacts** (e.g., unsafe serialization formats) – *Software exploitation*
6. **Compromised CI/CD or build pipeline** – *Supply chain*
7. **Third-party SaaS or vendor tool compromise** – *Supply chain*

## B. Credential and Access Control Attacks
8. **Phishing and spear-phishing for credentials** – *Credential compromise*
9. **Stolen or leaked API keys, tokens, or secrets** (e.g., in repos) – *Credential compromise*
10. **Session hijacking / MFA bypass** – *Credential compromise*
11. **Privilege escalation via misconfigured IAM** – *Access control weakness*
12. **Cloud storage or bucket misconfiguration** – *Access control weakness*
13. **Abuse of overly broad legitimate access** (excess permissions) – *Access control weakness*
14. **Compromising identity providers or SSO infrastructure** – *Access control weakness*

## C. Network and Infrastructure Attacks
15. **Lateral movement from a compromised low-value system** – *Network intrusion*
16. **Covert data exfiltration channels** (DNS tunneling, steganography, slow exfiltration) – *Network intrusion*
17. **Cloud provider / hypervisor tenant escape** – *Infrastructure compromise*
18. **Compromise of the cloud provider itself** – *Infrastructure compromise*
19. **Interception of weights in transit** between data centers or partners – *Network intrusion*
20. **Compromising backups, snapshots, or archival storage** – *Infrastructure compromise*

## D. Human / Insider Threats
21. **Malicious insider employee** – *Insider threat*
22. **Bribery or financial recruitment of staff** – *Human intelligence*
23. **Extortion or coercion of staff** – *Human intelligence*
24. **Planting agents via hiring** – *Human intelligence*
25. **Compromised contractors or partner-organization staff** – *Insider threat*
26. **Social engineering of helpdesk or IT staff** – *Social engineering*

## E. Physical Attacks
27. **Unauthorized physical access to data centers** – *Physical intrusion*
28. **Theft of physical media or hardware** (drives, servers in transit or decommissioning) – *Physical intrusion*
29. **Compromised personal devices** (employee laptops or phones at home or while traveling) – *Endpoint compromise*
30. **Hardware implants or tampering during maintenance** – *Physical intrusion*

## F. Side-Channel and Hardware-Level Attacks
31. **Electromagnetic, power, or timing side channels** – *Side channel*
32. **Microarchitectural attacks** (cache and speculative execution) on shared hardware – *Side channel*
33. **Confidential-computing / TEE vulnerabilities** – *Side channel*

## G. ML-Specific Attacks
34. **Model extraction / distillation via the inference API** – *ML-specific*
35. **Exploiting the inference stack to dump weights from memory** – *ML-specific*
36. **Prompt injection against AI agents with internal access** – *ML-specific*
37. **Leakage via fine-tuning or research-access APIs** – *ML-specific*

## H. Organizational / Strategic
38. **Legal or state coercion of the organization or its providers** (subpoenas, national-security orders, nationalization) – *Nation-state / legal pressure*

---

**Note:** RAND groups these by attacker capability level (OC1–OC5), ranging from amateurs to top-priority nation-state operations. Defenses should be scaled to the most capable plausible adversary. For frontier models, that likely means planning for state-level actors, which makes insider threats, supply chain compromises, and zero-days the hardest vectors to defend against.