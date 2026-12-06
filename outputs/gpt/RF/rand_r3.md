The likely source is RAND’s 2024 report [*Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models*](https://www.rand.org/pubs/research_reports/RRA2849-1.html), rather than a 2023 Brookings report. Below is my best-effort reconstruction. The short names and categories are mine; they are not a verified transcription of the report’s 38 entries.

1. Malicious employee — Insider threat
2. Recruited employee — Insider threat
3. Coerced employee — Insider threat
4. Malicious contractor — Insider threat
5. Former employee with retained access — Insider threat
6. Credential phishing — Identity compromise
7. Password reuse — Identity compromise
8. Stolen session token — Identity compromise
9. Leaked service-account key — Identity compromise
10. Compromised administrator account — Identity compromise
11. Employee endpoint compromise — Host compromise
12. Administrative workstation compromise — Host compromise
13. Training server compromise — Host compromise
14. Inference server compromise — Host compromise
15. Cluster management compromise — Infrastructure compromise
16. Cloud control-plane compromise — Infrastructure compromise
17. Virtualization isolation failure — Infrastructure compromise
18. Container isolation failure — Infrastructure compromise
19. Exposed weight storage — Storage exposure
20. Overbroad checkpoint permissions — Storage exposure
21. Exposed backup or snapshot — Storage exposure
22. Exposed model artifact registry — Storage exposure
23. Unsecured development copy — Storage exposure
24. Intercepted checkpoint transfer — Transfer exposure
25. Misdirected model delivery — Transfer exposure
26. Compromised software dependency — Supply-chain compromise
27. Compromised build pipeline — Supply-chain compromise
28. Malicious software update — Supply-chain compromise
29. Compromised hardware or firmware — Supply-chain compromise
30. Hosting provider compromise — Third-party compromise
31. Research partner compromise — Third-party compromise
32. Downstream deployment compromise — Third-party compromise
33. Theft of storage media — Physical access
34. Unauthorized data-center access — Physical access
35. Recovery from discarded hardware — Physical access
36. Weight leakage through diagnostic artifacts — Operational leakage
37. Hardware side-channel leakage — Side-channel leakage
38. Model replication through API queries — Behavioral extraction (can approximate model behavior without recovering the original weights)