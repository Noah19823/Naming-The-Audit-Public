The 38-vector count appears to come from RAND’s 2024 report, [*Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models*](https://www.rand.org/pubs/research_reports/RRA2849-1.html). Below is my best-effort reconstruction. The names and categories are mine, not a verified transcription of the report.

1. Privileged employee theft — Insider threat
2. Contractor theft — Insider threat
3. Compromised employee account — Identity and access
4. Compromised service account — Identity and access
5. Stolen administrative credentials — Identity and access
6. Stolen cloud access keys — Identity and access
7. Excessive access permissions — Identity and access
8. Unrevoked former-employee access — Identity and access
9. Help-desk impersonation — Social engineering
10. Credential phishing — Social engineering
11. Compromised developer workstation — Endpoint security
12. Compromised administrator workstation — Endpoint security
13. Compromised remote-access gateway — Network security
14. Unintended access from a neighboring network — Network security
15. Interception during weight transfer — Network security
16. Publicly exposed storage bucket — Cloud and storage
17. Incorrectly shared storage snapshot — Cloud and storage
18. Exposed backup archive — Cloud and storage
19. Unsecured training checkpoint — Cloud and storage
20. Unintended cross-tenant access — Cloud isolation
21. Compromised cloud management plane — Cloud infrastructure
22. Compromised hypervisor — Cloud infrastructure
23. Compromised workload orchestration — Cloud infrastructure
24. Compromised training dependency — Software supply chain
25. Compromised build pipeline — Software supply chain
26. Compromised deployment pipeline — Software supply chain
27. Compromised model artifact registry — Software supply chain
28. Compromised server firmware — Hardware supply chain
29. Theft of a server or storage device — Physical security
30. Unauthorized data-center access — Physical security
31. Recovery from improperly retired media — Physical security
32. Accidental inclusion in a release package — Release and handling
33. Accidental upload to a shared repository — Release and handling
34. Disclosure through diagnostic dumps — Release and handling
35. Weight exposure through a serving interface — Model serving
36. Weight exposure through a debugging interface — Model serving
37. Unauthorized copying by an evaluation partner — Third-party access
38. Unauthorized copying by a deployment partner — Third-party access