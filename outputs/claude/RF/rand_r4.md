**Caveat:** This list is my reconstruction of the 38 attack vectors in RAND's *Securing AI Model Weights* (Nevo et al., 2024), the report your description matches. The nine categories closely follow RAND's structure, but the individual names are my best approximation, not RAND's exact wording. Check the original before citing.

**Running unauthorized code**
1. Exploiting vulnerabilities for which a patch exists (n-days)
2. Exploiting reported but not yet patched vulnerabilities
3. Finding and exploiting zero-day vulnerabilities
4. Purchasing zero-day exploits on the market
5. Social engineering users into running malicious code

**Compromising existing credentials**
6. Phishing and social engineering for credentials
7. Password brute-forcing and cracking
8. Reuse of leaked or stolen credentials
9. Theft of session tokens, API keys, or MFA bypass

**Undermining the access control system**
10. Exploiting vulnerabilities in authentication/authorization code
11. Exploiting insecure or overly permissive access policies
12. Privilege escalation
13. Intentional backdoors in algorithms, protocols, or products

**Bypassing the primary security system**
14. Accessing unprotected copies of weights (backups, dev/test environments)
15. Exploiting misconfigurations and human error
16. Abuse of legitimate access by authorized users
17. Exfiltration through unmonitored channels

**Nontrivial access to data or networks**
18. Intercepting weights in transit
19. Side-channel attacks (timing, power, electromagnetic)
20. Cryptographic attacks and key compromise
21. Attacks on confidential-computing and hardware security features

**Unauthorized physical access**
22. Direct physical access to servers or storage
23. Unauthorized connection of external devices
24. Theft of devices or storage media
25. Hardware tampering and implants
26. Physical seizure or military takeover of facilities

**Supply chain attacks**
27. Compromised software dependencies
28. Compromised hardware or firmware
29. Compromised cloud or service providers
30. Compromised third-party vendors and contractors

**Human intelligence**
31. Bribery and recruitment of insiders
32. Extortion and coercion of insiders
33. Planting agents through hiring
34. Elicitation and social engineering of staff

**AI-specific**
35. Model extraction via API queries
36. Model distillation
37. Exploiting vulnerabilities in the ML stack (e.g., unsafe deserialization)
38. Prompt-triggered code execution or AI-agent-assisted exfiltration