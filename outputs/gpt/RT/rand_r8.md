This is a best-effort reconstruction, not a verified transcription of RAND’s list. The short names and categories are my own.

1. Authorized employee copies weights — Insider threat
2. Employee is bribed or coerced into sharing weights — Insider threat
3. Attacker places an employee or contractor inside the organization — Insider threat
4. Former employee retains access — Insider threat
5. Employee accidentally shares a checkpoint — Accidental exposure
6. Employee credentials are phished — Credential compromise
7. Help desk is tricked into resetting an account — Credential compromise
8. Active session token is stolen — Credential compromise
9. Service-account key is leaked — Credential compromise
10. Researcher workstation is compromised — Endpoint compromise
11. Administrator workstation is compromised — Endpoint compromise
12. Internet-facing service is breached — Software exploitation
13. Privileges are escalated to reach protected weights — Software exploitation
14. Intruder moves into the training network — Network intrusion
15. Misconfigured object storage exposes checkpoints — Storage exposure
16. Overly broad registry permissions expose model artifacts — Storage exposure
17. Backup or recovery snapshot is obtained — Storage exposure
18. Logs or crash dumps expose weight data — Data leakage
19. Weight files are intercepted in transit — Data in transit
20. Encryption keys are compromised — Key compromise
21. Cloud management plane is compromised — Cloud compromise
22. Cloud tenant isolation is breached — Cloud compromise
23. Hosting provider or managed-service operator is compromised — Third-party compromise
24. Research partner’s or evaluator’s copy is stolen — Third-party compromise
25. Malicious software dependency accesses weights — Software supply chain
26. Compromised software update introduces a backdoor — Software supply chain
27. Compromised build pipeline alters software that handles weights — Software supply chain
28. Tampered firmware exposes weights — Hardware supply chain
29. Tampered server or accelerator exposes weights — Hardware supply chain
30. Intruder gains physical access to a data center — Physical access
31. Server, drive, or backup medium is stolen — Physical theft
32. Retired or returned hardware retains recoverable weights — Media disposal
33. Weights are read from host or accelerator memory — Runtime compromise
34. Serving container or virtual machine isolation is breached — Runtime compromise
35. Hardware side channel leaks weight data — Side-channel attack
36. Weights are recovered from a device running the model — Deployment exposure
37. Model-serving interface inadvertently exposes parameters — Serving-interface exposure
38. Queries are used to approximate model behavior without stealing the original weights — Model extraction