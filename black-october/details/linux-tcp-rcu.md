# Linux kernel: IPv4 TCP SYN-ACK options use-after-free

**Last updated:** 2026-12-21 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-ipv4-tcp-syn-ack-options-use-after-free) · [Main TOC](../black-october-2026.md#table-of-contents)

**[CVE-2026-98432](https://www.cve.org/CVERecord?id=CVE-2026-98432): kernel.org CNA CVSS 3.1 9.8 Critical.** A concurrent IPv4 TCP SYN-ACK path can use freed IP options, producing a remote unauthenticated use-after-free. The CNA record does not report in-the-wild exploitation. On 2026-10-27 Anthropic reported a lab proof of concept that runs commands as root against a Linux server exposing a multipath TCP listener; Anthropic did not publish the exploit. On 2026-12-18, Project Zero demonstrated that RSS/multiqueue receive processing and IPv4 fragmentation can also make two CPUs concurrently process one ordinary TCP connection, so MPTCP is not a required exposure condition. Its intentionally race-widened KASAN test did not assess practical exploitability and does not establish in-the-wild exploitation.

**CISA KEV:** Not listed (catalog 2026.12.10, checked 2026-12-11). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents
- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Current remediation status](#current-remediation-status)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline
| Event | Date and time (timezone) | Notes |
|---|---|---|
| Public CVE publication | 2026-10-15; time/TZ unknown | kernel.org CNA record. |
| Upstream mainline fix | 2026-10-05 16:21:57 -0700 | Commit [`e3f33b0a1d89d738e2b913dab519226eaf76e15b`][upstream-fix] changes the affected IPv4 options frees in the destructors to `kfree_rcu()`, deferring release until after an RCU grace period. |
| Red Hat bulletin resolved | 2026-12-05 17:56; timezone not stated | RHSB-2026-016 says Red Hat has released fixes for all affected RHEL 8, 9 and 10 and OpenShift products. The bulletin does not provide package NVRs. |
| Project Zero alternate race demonstration | 2026-12-18; time/TZ unknown | RSS/multiqueue receive processing plus IPv4 fragmentation made two CPUs concurrently process one ordinary TCP connection without MPTCP. The KASAN test intentionally widened the race window and did not assess practical exploitability. [Project Zero][project-zero] |
| **Last updated** | **2026-12-21 (America/New_York)** | Project Zero's December 18 report was reviewed. |

## Detection
Record every running kernel with `uname -r` and match its vendor package against the vendor’s advisory. The kernel.org CNA record establishes these fixed stable floors: **5.10.272, 5.15.223, 6.1.190, 6.6.159, 6.12.113, 6.18.56, and 7.2.10**; **7.3** is unaffected. A distribution backport may use another version string, so an upstream comparison alone is not a verdict.

This is a network-reachable IPv4 TCP flaw. Inventory internet-facing and untrusted-network listeners first, whether or not they use MPTCP: Project Zero demonstrated a non-MPTCP RSS/multiqueue-and-IPv4-fragmentation route to concurrent processing. Missing package or backport information means **unknown**, not fixed. Do not run proof-of-concept traffic against production.

## Remediation
Install the vendor kernel package that explicitly fixes CVE-2026-98432 and reboot into it. This is the same flaw as [IPv4 TCP options use-after-free](../black-october-2026.md#linux-kernel-ipv4-tcp-options-use-after-free). The upstream fix is [`e3f33b0a1d89d738e2b913dab519226eaf76e15b`][upstream-fix], which uses `kfree_rcu()` for the affected IPv4 options frees. For Red Hat, follow the applicable product erratum: RHSB-2026-016 is resolved and says fixes are released for all affected RHEL 8, 9 and 10 and OpenShift products, but it does not name package NVRs. Where a vendor package is unavailable, restrict untrusted network access to affected services as a temporary exposure reduction; disabling MPTCP is not sufficient, and do not cherry-pick upstream patches into production kernels.

## Verification
After the reboot, confirm `uname -r` and the installed package against the vendor tracker, then perform normal approved service checks. Do not use exploit traffic as a verification control.

## Current remediation status
**Red Hat and OpenShift:** RHSB-2026-016 was updated 2026-12-05, marked Resolved, and says fixes are released for all affected RHEL 8, 9 and 10 and OpenShift products. Use the applicable product erratum to identify the booted fixed package; the bulletin itself does not provide package NVRs.

**Other tracked distributions:** Keep the cross-distribution status **awaiting-distros** while the [main item's](../black-october-2026.md#linux-kernel-ipv4-tcp-options-use-after-free) unresolved Ubuntu Xilinx flavors or Arista NDR lack a released fix. Do not infer a fixed package for those lines from an upstream floor or another distribution's package.

## Compromise response
No exploitation is established by the reviewed primary sources. If suspicious crashes, kernel faults or unexpected privileged activity coincide with exposure, preserve logs and memory where feasible, isolate the host and investigate under the incident-response process; patching does not remove persistence.

## Sources
- [kernel.org CNA CVE record](https://www.cve.org/CVERecord?id=CVE-2026-98432)
- [Project Zero, Jann Horn, “Concurrency in the Linux IP stack using RSS and IP fragmentation,” 2026-12-18][project-zero] — non-MPTCP concurrent processing through RSS/multiqueue receive processing and IPv4 fragmentation; the intentionally race-widened KASAN test does not assess practical exploitability.
- [upstream fix `e3f33b0a1d89d738e2b913dab519226eaf76e15b`][upstream-fix] — `kfree_rcu()` for the affected IPv4 options frees.
- [Red Hat RHSB-2026-016](https://access.redhat.com/security/vulnerabilities/RHSB-2026-016)
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)

[project-zero]: https://projectzero.google/2026/12/linux-ip-concurrency.html
[upstream-fix]: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e3f33b0a1d89d738e2b913dab519226eaf76e15b
