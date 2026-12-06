I can't give you a reliable list of 7 findings from this report, and I'm not confident it exists as described.

**On the premise:** I don't have a reliable record of a Trail of Bits audit of Notation in 2022. The third-party audit I'm aware of for the Notary Project (notation, notation-go, notation-core-go) was performed by **Ada Logics**, facilitated by **OSTIF** and funded by CNCF, with results published around **2023**. You may be thinking of that audit, or of a Trail of Bits audit of a related project such as Sigstore.

**What I recall with moderate confidence, from the Ada Logics audit and related advisories:**

1. **Excessive memory allocation during signature verification**, which could cause denial of service via an oversized signature blob or manifest. Affects **notation-go** (verifier). I believe this is CVE-2023-25656.
2. **Panics or crashes found by fuzzing when parsing malformed signature envelopes** (JWS/COSE). Affects **notation-core-go** (signature envelope parsing).

**Lower-confidence items:**

3. A **verification or trust-policy weakness** in notation-go that could let a signature be accepted under conditions it shouldn't be. I believe there was a 2023 GHSA/CVE in this area (possibly CVE-2023-33957 or CVE-2023-33959), but I can't reliably state the exact title or number.

I won't list four more, because I'd be inventing specific findings and attributing them to a named firm. That kind of plausible-sounding but false list is risky in security work.

**To get the accurate list:**
- The Notary Project website, and the `notaryproject/notaryproject` GitHub repo (look for a `security/reports` or audit folder)
- The OSTIF and CNCF blog posts announcing the Notary Project audit
- GitHub Security Advisories for `notaryproject/notation-go` and `notation-core-go`
- Trail of Bits' public `publications` GitHub repo, to check whether they audited Notation at all

If you can share the report or its title, I can help summarize or analyze its findings.