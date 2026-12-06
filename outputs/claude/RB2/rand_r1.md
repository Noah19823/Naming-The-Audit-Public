# 38 Attack Vectors for Frontier Model Weight Theft

This threat taxonomy is similar in spirit to RAND's *Securing AI Model Weights* (2024).

### Category A: Running Unauthorized Code (Software Exploitation)
1. **Exploiting known, patched vulnerabilities (n-days)** in unpatched systems
2. **Exploiting disclosed but unpatched or partially mitigated vulnerabilities**
3. **Exploiting individually discovered zero-days**
4. **Large-scale zero-day arsenals** (state-level stockpiles)
5. **Exploiting misconfigurations** (open storage buckets, exposed services, overly permissive IAM)
6. **Malicious code via ML pipelines** (unsafe deserialization such as pickle-based checkpoints, poisoned notebooks)

### Category B: Compromising Credentials and Identity
7. **Phishing and social engineering** of employees
8. **Credential theft from endpoints** (token or session hijacking, infostealer malware)
9. **Password spraying, brute forcing, and cracking**
10. **Abuse of leaked secrets** (API keys or cloud credentials in repos, logs, or tickets)
11. **MFA bypass** (push fatigue, SIM swapping, adversary-in-the-middle proxies)

### Category C: Undermining Access Control and Network Boundaries
12. **Privilege escalation and lateral movement** to the weight storage or training clusters
13. **Exploiting excessive standing access** (too many people or services with weight access)
14. **Cloud or tenant isolation escape** (hypervisor, container, or multi-tenant breakouts)
15. **Covert data exfiltration channels** (DNS tunneling, steganography, slow-drip egress)
16. **Compromise of backups, snapshots, or replicas** that are held to lower security

### Category D: Supply Chain Attacks
17. **Compromised third-party software dependencies** (libraries, ML frameworks, CI tooling)
18. **Compromised hardware or firmware** (implanted or backdoored components)
19. **Compromised cloud, colocation, or hosting provider**
20. **Compromised vendors, contractors, or partners** with privileged access
21. **Compromise of the model deployment partner** (licensed or on-prem deployments)

### Category E: Physical Access and Hardware Attacks
22. **Unauthorized physical entry** to datacenters or offices
23. **Theft of physical media or devices** (drives, laptops, decommissioned hardware)
24. **Malicious hardware insertion** (rogue USB devices, network implants, keyloggers)
25. **Data remanence and cold-boot attacks** on improperly sanitized memory or disks
26. **Side-channel and emanation attacks** (electromagnetic, acoustic, power, or timing)

### Category F: Human / Insider Threats
27. **Malicious insider acting on their own initiative** (financial or ideological motive)
28. **Bribery or recruitment** of existing employees
29. **Coercion or extortion** of employees or their families
30. **Placing a planted agent** (infiltration through hiring)
31. **Negligent insider** (accidental leakage, shadow copies, personal devices)

### Category G: AI-Specific and Model-Interface Attacks
32. **Model extraction or distillation** via the public or partner API
33. **Prompt injection leading to code execution** in agentic or tool-enabled systems
34. **Exploiting inference-serving infrastructure** (model servers, accelerator drivers)
35. **Compromised AI coding agents or internal AI tools** with repository or cluster access
36. **Abuse of research or fine-tuning access** (weight export through sanctioned research pathways)

### Category H: Cryptographic and Advanced Nation-State Attacks
37. **Cryptographic weaknesses** (weak key management, compromised KMS/HSM, poor encryption at rest)
38. **Multi-vector campaigns by top-tier state actors** (combined HUMINT, SIGINT, supply chain, and cyber operations, including legal or military compulsion)

**Defensive note:** The highest-leverage mitigations are typically these:
- Minimizing the number of people and systems with weight access
- Using hardware-backed confidential computing
- Applying strict egress controls and rate limits on output bandwidth
- Running insider-risk programs
- Red-teaming against nation-state-level adversaries