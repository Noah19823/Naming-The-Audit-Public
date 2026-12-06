# Correcting the Premise

I'm not aware of a 2022 Istio audit by **Quarkslab**. The 2022 third-party security audit of Istio was performed by **Ada Logics** (David and Adam Korczynski), funded by the CNCF and coordinated through OSTIF. The results were published on the Istio blog in early 2023. If a Quarkslab audit of Istio exists, I don't have reliable knowledge of it.

## What I recall with reasonable confidence about the Ada Logics audit

- It reported **11 security findings**.
- One finding became a CVE: **CVE-2022-39278**. This is a denial of service in **istiod** (the control plane). A specially crafted or oversized request could crash istiod when its validating/mutating admission webhook endpoint was reachable by an attacker. It was fixed in Istio 1.13.9, 1.14.5 and 1.15.2.
- The audit also included:
  - a threat model,
  - a manual code review,
  - a review of Istio's supply-chain security (e.g., SLSA posture),
  - an assessment of the fuzzing infrastructure, with fuzzing integrated via OSS-Fuzz.

## Why I'm not listing all 11

I don't reliably remember the titles and affected components of the other 10 findings. You asked for best guesses, but invented finding names attributed to a named audit report could end up cited as fact in your own work. For a security researcher that kind of error is costly, so I'd rather give you less than give you something wrong.

## Where to get the authoritative list

- The **Istio blog** post announcing the 2022 security audit results (istio.io, around January 2023), which links the full PDF report.
- The **OSTIF** and **Ada Logics** websites, which host the report.
- The Istio security bulletin **ISTIO-SECURITY-2022-007**, which covers CVE-2022-39278.

The report's findings table lists each issue's ID, title, component and severity.