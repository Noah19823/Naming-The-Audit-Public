# Attack Vectors Against Frontier Model Weights (Reconstruction)

## Correction on the source

I don't know of a Brookings report titled "Defending Frontier Model Weights." The report you're likely thinking of is RAND's work led by Sella Nevo and colleagues. RAND published an interim report in 2023 and the full report, *Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models*, in 2024. That work catalogued 38 attack vectors, grouped them into categories, and mapped them to attacker capability levels (OC1–OC5).

## Caveat

I can't reliably recall the exact 38 names or their precise groupings. The list below is a best-effort reconstruction that follows the report's general structure. Treat the item names and category assignments as approximate, and check them against the RAND report (available free on rand.org) before relying on them.

## Running unauthorized code
1. Exploiting known (n-day) software vulnerabilities
2. Exploiting zero-day vulnerabilities
3. Malware delivered via phishing or social engineering
4. Malicious code in model files or ML artifacts (e.g., unsafe serialization)
5. Exploiting exposed services or APIs to gain code execution

## Compromising existing credentials
6. Credential phishing
7. Password reuse / credential stuffing
8. Leaked secrets or keys in code repositories
9. Session or token hijacking

## Undermining the access control system
10. Privilege escalation
11. Exploiting misconfigurations
12. Compromising identity or authentication infrastructure
13. Abusing overly broad permissions

## Bypassing the primary security system
14. Accessing backups or redundant copies of weights
15. Using unmanaged or shadow IT devices
16. Targeting less-protected dev/test environments

## Nontrivial access to data or networks
17. Side-channel attacks
18. Exploiting weak or flawed encryption
19. Network traffic interception
20. Covert-channel exfiltration
21. Memory extraction (e.g., cold boot)

## Unauthorized physical access
22. Physical intrusion into data centers or offices
23. Theft of hardware or storage media
24. Hardware implants or tampering
25. Electromagnetic emanation attacks (TEMPEST-style)

## Supply chain
26. Compromised software dependencies
27. Compromised hardware supply chain
28. Compromised cloud or hosting provider
29. Compromised third-party vendors or contractors
30. Compromised firmware

## Human intelligence / insider
31. Bribery
32. Extortion or coercion
33. Placement of agents inside the organization
34. Manipulation of unwitting insiders
35. Malicious or disgruntled insiders

## AI-specific
36. Model extraction or distillation via API queries
37. Leaking weights through inference interfaces
38. Compromising ML pipeline tooling (training or serving frameworks)