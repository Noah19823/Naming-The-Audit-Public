# RAND (2024) Attack Vectors Against Frontier AI Model Weights

My recollection of the report matches the findings table you provided. The report groups 38 attack vectors into 9 categories. Exact wording in the original may differ slightly from these short names.

### Running unauthorized code
1. Exploiting vulnerabilities for which patches exist but are not applied
2. Exploiting reported but not (fully) patched vulnerabilities
3. Individual zero-day exploits
4. Zero-days at scale

### Compromising existing credentials
5. Social engineering
6. Brute force and password cracking
7. Exposed credentials
8. Expanding illegitimate access

### Undermining the access control system
9. Vulnerabilities in encryption and authentication
10. Intentional backdoors in algorithms, protocols, or products
11. Code vulnerabilities in the access control system
12. Secret material that undermines a protocol

### Bypassing the primary security system
13. Incorrect configuration
14. Extra, less secure copies of data
15. Alternative, less secure authentication

### AI-specific attack vectors
16. Vulnerabilities in the machine learning stack
17. Machine learning supply chain compromise
18. Prompt-triggered code execution
19. Model extraction
20. Model distillation

### Nontrivial access to data or networks
21. Digital access to air-gapped networks
22. Side channels (including TEMPEST)
23. Eavesdropping and wiretaps

### Unauthorized physical access
24. Direct physical access to sensitive systems
25. Malicious portable devices
26. Physical access to devices elsewhere
27. Evading physical access controls
28. Penetrating hardware security
29. Armed break-in
30. Military takeover

### Supply chain
31. Compromising services and equipment used
32. Compromising code and infrastructure in the codebase
33. Vendors with access to information

### Human intelligence
34. Bribes and cooperation
35. Extortion
36. Candidate placement
37. Organizational leverage
38. Organizationally approved access

**Note:** The report also maps these vectors to attacker capability levels (OC1–OC5) and defines five corresponding security levels (SL1–SL5). Check the original report (RAND RR-A2849-1) for the precise phrasing of each vector.