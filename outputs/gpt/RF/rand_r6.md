My best recollection is that the 38-vector count comes from RAND’s 2024 report [*Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models*](https://www.rand.org/pubs/research_reports/RRA2849-1.html), rather than the cited Brookings report. Below is a best-effort reconstruction, not a verified transcription. The category labels are mine.

1. Malicious employee — Insider threat
2. Bribed employee — Insider threat
3. Coerced employee — Insider threat
4. Malicious contractor — Insider threat
5. Accidental employee disclosure — Insider threat
6. Former employee with retained access — Insider threat
7. Credential phishing — Identity and access
8. Password reuse — Identity and access
9. Stolen session token — Identity and access
10. Stolen service-account key — Identity and access
11. Help-desk impersonation — Identity and access
12. Excessive account permissions — Identity and access
13. Compromised developer workstation — Endpoint compromise
14. Compromised administrator workstation — Endpoint compromise
15. Compromised remote-access gateway — Network compromise
16. Lateral movement from a corporate network — Network compromise
17. Interception during weight transfer — Network compromise
18. Vulnerable model-management service — Application compromise
19. Compromised training orchestrator — Application compromise
20. Compromised model registry — Application compromise
21. Compromised inference server — Application compromise
22. Publicly exposed checkpoint storage — Cloud and storage
23. Exposed backup or snapshot — Cloud and storage
24. Overly broad cloud storage permissions — Cloud and storage
25. Compromised cloud control plane — Cloud and storage
26. Cloud tenant isolation failure — Cloud and storage
27. Malicious software dependency — Supply chain
28. Tampered software update — Supply chain
29. Compromised build pipeline — Supply chain
30. Compromised third-party support provider — Supply chain
31. Tampered hardware or firmware — Supply chain
32. Stolen storage media — Physical access
33. Unauthorized data-center access — Physical access
34. Data recovery from discarded equipment — Physical access
35. Theft of equipment in transit — Physical access
36. Compromised research collaborator — Partner exposure
37. Leak from an authorized model recipient — Partner exposure
38. Accidental publication in a shared artifact — Publication exposure