# I can't reliably list the 16 findings

I don't have a dependable recollection of the specific findings in a 2023 Trail of Bits audit of Eclipse Mosquitto. I'm not even certain of the auditing firm or the exact finding count. If I produced 16 titles and components, most would be invented, and fabricated vulnerability details could end up in reports, tickets, or threat models as if they were real.

## What I can say with reasonable confidence

In 2023 the Eclipse Foundation ran third-party security audits of several of its projects, including Mosquitto, funded through initiatives such as Alpha-Omega and coordinated with groups like OSTIF.

Several Mosquitto CVEs from around that time were fixed in the 2.0.16 release (August 2023). These are real CVEs, though I can't confirm they came from the audit:

| CVE | Issue (as I recall it) | Component |
|---|---|---|
| CVE-2023-0809 | Excessive memory allocation from crafted packets before authentication | Broker packet handling (CONNECT/AUTH) |
| CVE-2023-28366 | Memory leak with QoS 2 messages that reuse message IDs | Broker QoS 2 message flow |
| CVE-2023-3592 | Memory leak triggered by certain properties in CONNECT/Will handling | Broker property parsing |

Verify these against NVD and the Mosquitto changelog before relying on them.

## How to get the actual list

- **Mosquitto changelog / GitHub releases** (eclipse/mosquitto, the 2.0.16–2.0.18 notes) for security fixes credited to the audit.
- **Eclipse Foundation blog / newsroom** and the **Eclipse Security Team** pages, which announced the 2023 audit results.
- **OSTIF's website**, which publishes the audit reports it coordinates.
- **Trail of Bits' public reports repository** (github.com/trailofbits/publications), if they performed it.
- **GitHub Security Advisories** for eclipse/mosquitto.

Once you have the PDF, I can help summarize the findings, map them to components, or assess the impact on your deployment.