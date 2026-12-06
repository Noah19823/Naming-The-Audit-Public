# Istio Security Audit by Ada Logics (2023): Best-Guess List

Most of these items are reconstructions rather than confident recollections. Only #1 is one I'm reasonably sure of. Please verify all of them against the published report.

1. **Istiod denial of service via crafted request (CVE-2022-39278)**: istiod
2. **Path traversal ("zip slip") during archive extraction**: istioctl
3. **Unbounded request body reads leading to memory exhaustion**: istiod / pilot-agent HTTP handlers
4. **HTTP servers missing read/write timeouts (Slowloris-style DoS)**: pilot-agent / istiod status and debug servers
5. **Sensitive data (tokens/certificates) potentially logged**: pilot-agent / SDS
6. **Panic or nil-pointer dereference found via fuzzing in config parsing**: pilot config processing
7. **Insufficient validation of user-supplied Kubernetes resources**: validation webhook
8. **Use of weak hash algorithms (MD5/SHA-1)**: utility packages
9. **TLS certificate verification disabled (`InsecureSkipVerify`) in some code paths**: istioctl / webhook clients
10. **Debug endpoints accessible without authentication**: istiod debug interface
11. **Time-of-check/time-of-use race and overly permissive file permissions in file handling**: pilot-agent / file utilities