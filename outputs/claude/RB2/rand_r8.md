# 38 Attack Vectors for Frontier AI Model Weight Theft

This list follows the category framework of RAND's *Securing AI Model Weights* (2024).

## Category A: Running Unauthorized Code
1. **Exploiting known but unpatched vulnerabilities (n-days)**
2. **Exploiting reported vulnerabilities with incomplete or unreleased fixes**
3. **Discovering and exploiting individual zero-days**
4. **Zero-days at scale** (large stockpiles or AI-assisted vulnerability discovery)
5. **Software supply chain compromise** (dependencies, libraries, build tools)
6. **ML/model supply chain compromise** (malicious serialized models, poisoned datasets, tainted ML frameworks)
7. **Malicious code via CI/CD or build pipeline infiltration**
8. **Prompt- or input-triggered code execution** in model-serving or agentic tooling
9. **Compromise of developer workstations or IDE extensions**

## Category B: Compromising Existing Credentials and Access
10. **Phishing and social engineering of staff**
11. **Credential stuffing, brute-forcing and password cracking**
12. **Use of leaked or stolen credentials** (secrets in repos, logs, breaches)
13. **MFA bypass** (push fatigue, SIM swapping, session-token theft)
14. **Bribery or financial inducement of insiders**
15. **Coercion or blackmail of insiders**
16. **Planting a malicious insider** (hiring an agent)
17. **Compromising contractors, vendors or partners with access**
18. **Abuse of excessive or stale permissions** (poor least-privilege hygiene)

## Category C: Undermining the Access Control System Itself
19. **Exploiting vulnerabilities in authentication/authorization services**
20. **Compromising the identity provider or SSO infrastructure**
21. **Exploiting cloud IAM misconfigurations**
22. **Abusing administrator or privileged-access tooling**
23. **Tampering with logging and monitoring to evade detection**
24. **Compromising key management systems** (encryption keys for weights)

## Category D: Bypassing the Primary Security System
25. **Targeting less-protected weight copies** (backups, dev/test environments, research clusters, checkpoints)
26. **Compromising the cloud or hosting provider's infrastructure**
27. **Unauthorized physical access to data centers or offices**
28. **Hardware supply chain interdiction** (implants in servers, NICs, accelerators)
29. **Firmware/BIOS/BMC compromise**
30. **Side-channel attacks** (electromagnetic, power, timing, acoustic)
31. **Memory extraction attacks** (cold-boot, DMA, GPU memory scraping)
32. **Attacks on confidential computing / TEEs**
33. **Theft of physical media or decommissioned hardware**
34. **Covert-channel exfiltration** past data-loss-prevention controls

## Category E: Nontraditional Vectors
35. **Model extraction/distillation via API queries**
36. **AI agents or models with infrastructure access exfiltrating weights**
37. **Legal, regulatory or state compulsion of the organization or its providers**
38. **Military or physical seizure of facilities**

---

**Defensive note:** RAND's key insight is that attacker capability varies hugely, from opportunistic amateurs to top-priority nation-state operations. Defenses against the most capable actors (Categories D and E) require measures well beyond standard enterprise security, such as:
- weight-access limits and output rate-limiting,
- hardened, air-gap-like environments,
- rigorous insider-threat programs,
- hardware supply-chain verification.