# Trail of Bits Audit of Dragonfly2 (2023): Best-Recollection Findings

Items 1–9 match security advisories Dragonfly later published that cite the audit. Items 10–19 are best guesses and may not match the report's actual titles or numbering.

1. **Hard-coded JWT signing key allows forging authentication tokens.** Manager (auth/JWT middleware)
2. **Server-side request forgery: peers can be made to fetch arbitrary, including internal, URLs.** dfdaemon (peer task download / source clients)
3. **Arbitrary file read and write on peer machines via user-controlled paths.** dfdaemon (gRPC daemon API, upload server)
4. **Manager issues mTLS certificates for arbitrary IP addresses/hostnames.** Manager (certificate issuance service)
5. **Data race on a task's `usedTraffic` field.** dfdaemon (traffic accounting)
6. **Timing attacks possible due to non-constant-time secret comparisons.** Manager (auth handling)
7. **Password change does not require the old password.** Manager (user REST API)
8. **Weak integrity checks for downloaded pieces/files.** dfdaemon (piece manager / storage)
9. **Tiny-file download uses hard-coded plaintext HTTP.** Scheduler / dfdaemon (tiny file download path)
10. **TLS certificate verification disabled (`InsecureSkipVerify`) in gRPC/HTTP clients.** dfdaemon, scheduler, manager clients
11. **Insecure defaults: default admin credentials and services bound to all interfaces.** Manager (deployment config)
12. **Use of MD5 for digests and identifiers.** pkg/digest, task ID generation
13. **Incorrect HTTP Range header parsing leading to panics/out-of-range reads.** pkg/net/http, dfdaemon proxy
14. **Unsafe integer conversions/overflow in size and piece calculations.** pkg utilities, piece size computation
15. **Unauthenticated scheduler APIs allow impersonating seed peers or announcing fake hosts.** Scheduler (AnnounceHost/AnnouncePeer)
16. **Nil pointer dereferences on malformed input causing denial of service.** Scheduler / dfdaemon gRPC handlers
17. **Unbounded memory allocation from attacker-controlled sizes / missing rate limiting.** dfdaemon upload/download handlers, Manager API
18. **Non-cryptographic RNG (`math/rand`) used for security-relevant values.** pkg/idgen and related
19. **Overly permissive proxy rules/regex allow unintended hosts to be proxied.** dfdaemon HTTP proxy