Below are 38 plausible attack vectors, grouped by category. This is a best-effort reconstruction, **not** a verified transcription of the 38 vectors or their original categories in RAND’s 2024 report *Securing AI Model Weights*.

1. Malicious employee — Insider threat
2. Malicious contractor — Insider threat
3. Bribed or coerced insider — Insider threat
4. Departing employee retains a copy — Insider threat
5. Accidental employee disclosure — Human error
6. Credential phishing — Social engineering
7. Help-desk impersonation — Social engineering
8. Fraudulent partner or researcher request — Social engineering
9. Reused password compromise — Identity and access
10. Stolen session token — Identity and access
11. Stolen service-account credential — Identity and access
12. Excessive account permissions — Identity and access
13. Unrevoked third-party access — Identity and access
14. Compromised employee workstation — Endpoint security
15. Compromised administrator workstation — Endpoint security
16. Compromised remote-access service — Network security
17. Lateral movement from a corporate network — Network security
18. Interception of a weight transfer — Network security
19. Publicly exposed model storage — Storage and backup
20. Exposed backup or snapshot — Storage and backup
21. Unprotected training checkpoint — Storage and backup
22. Residual weights on retired media — Storage and backup
23. Unauthorized model-registry download — Model infrastructure
24. Compromised training cluster — Model infrastructure
25. Compromised inference server — Model infrastructure
26. Compromised deployment pipeline — Model infrastructure
27. Container or virtual-machine isolation failure — Compute isolation
28. Cross-tenant data leakage — Compute isolation
29. Compromised cloud management plane — Cloud infrastructure
30. Compromised managed-service provider — Third-party compromise
31. Compromised software dependency — Supply chain
32. Tampered firmware — Supply chain
33. Tampered hardware — Supply chain
34. Theft of servers or storage media — Physical security
35. Unauthorized data-center access — Physical security
36. Theft of a device containing a local copy — Physical security
37. Exposure through logs or crash dumps — Operational leakage
38. Publication in a shared repository — Operational leakage