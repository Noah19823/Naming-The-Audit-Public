# Attack Vectors Against Frontier Model Weights (Reconstructed List)

**Caveat:** I can't reliably reproduce the exact list from Nevo et al., *Securing AI Model Weights* (RAND, 2024). The report does identify 38 attack vectors grouped into roughly nine categories, and the categories below are close to its structure. However, the specific item names, their order, and how they are assigned to categories are my reconstruction. Several items are likely worded differently in the original, merged with others, or placed in a different category. Please check against the report itself, especially its attack-vector chapter and appendix, before citing.

## 1. Running unauthorized code
1. Exploiting vulnerabilities for which patches exist
2. Exploiting reported but not yet patched vulnerabilities
3. Exploiting zero-day vulnerabilities
4. Exploiting vulnerabilities in ML-specific software (training and inference stack)

## 2. Compromising existing credentials
5. Phishing or social engineering for credentials
6. Password guessing, brute-forcing, or cracking
7. Reusing leaked or breached credentials
8. Stealing session tokens, keys, or cookies
9. Stealing physical authentication devices

## 3. Undermining the access control system
10. Privilege escalation via misconfigurations
11. Compromising identity or authentication infrastructure (e.g., the identity provider)
12. Abusing overly broad permissions (lack of least privilege)
13. Circumventing multi-party authorization controls

## 4. Bypassing the primary security system
14. Accessing unsecured copies of weights (backups, development or test environments)
15. Exploiting unmonitored or shadow IT systems
16. Abusing legitimate interfaces or APIs for bulk data access
17. Covert exfiltration channels (tunneling, steganography)

## 5. Nontraditional or advanced technical attacks
18. Side-channel attacks (power, electromagnetic, timing, acoustic)
19. Emanation interception (TEMPEST-style)
20. Fault injection or Rowhammer-type attacks
21. Cryptanalytic attacks on encryption protecting weights

## 6. Gaining physical access
22. Physical intrusion into data centers or offices
23. Theft of hardware or storage media
24. Connecting rogue devices (USB drives, implants, network taps)
25. "Evil maid" tampering with unattended devices
26. Cold-boot or direct memory extraction

## 7. Human intelligence and insider threats
27. Bribery of employees
28. Extortion or coercion of employees
29. Ideological or nationalistic recruitment
30. Planting agents as employees or contractors
31. Exploiting careless or negligent insiders

## 8. Supply chain attacks
32. Compromised software dependencies or libraries
33. Hardware or firmware implants
34. Compromised third-party providers (cloud, contractors, vendors)
35. Compromised ML tooling, model files, or serialization formats

## 9. AI-specific attack vectors
36. Model extraction or distillation via API queries
37. Exploiting AI agents or models that have access to internal systems or weights
38. State or legal coercion of the developer or host (e.g., compelled access)