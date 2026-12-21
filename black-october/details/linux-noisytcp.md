# Linux kernel: NoisyTCP - a TCP packet crashes the host

**Last updated:** 2026-12-21 (America/New_York)

[Main NoisyTCP summary](../black-october-2026.md#linux-kernel-noisytcp---a-tcp-packet-crashes-the-host) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-99288](https://www.cve.org/CVERecord?id=CVE-2026-99288) is a race in the Linux kernel's lockless lookup of established TCP sockets. The researcher who found it, Hyunwoo Kim, calls it NoisyTCP. A stale lookup can take a reference to a socket that was freed and reused at the same address. In the path he demonstrated, the reused object is a SYN-cookie request socket with no listener, and the receive path dereferences that NULL listener. The kernel panics. The crash takes down the host, not only the process that was listening, so a container that shares the host kernel does not contain it.

kernel.org is the CNA and, in the record updated 2026-11-23, rates it **CVSS 3.1 7.5**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`. NVD has not scored it. Red Hat rates it **CVSS 3.1 7.5 High** as well, but its vector is `CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H`, and it calls the impact Important. Red Hat says the flaw does not allow data alteration or arbitrary code execution. Kim describes a second path, a nested race on a full child socket, that produces a remote use-after-free, and he says that path is generally hard to trigger. He does not claim code execution.

The flaw was introduced by commit `079096f103fa` on 2015-10-03, so it is present from Linux 4.4. The upstream fix is commit `4e2b3ef19e0e` ("inet: reject unhashed sockets during established lookups"), merged 2026-11-03. kernel.org's record, updated 2026-11-23, lists the first fixed stable releases as **5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, and 7.3.4**. kernel.org dates those four new long-term releases 2026-11-23, and each changelog carries the same commit subject.

Triggering it needs packets processed on more than one receive context: an interface with two or more RX queues, or RPS. Kim measured 5 seconds to 2 minutes against Nginx, Apache, and SSH at their defaults on QEMU/KVM, and about 14 hours against Nginx on a quiet bare-metal server with 8 RX queues. The kernel record says a proof of concept reproduced the crash and quotes the oops from a 7.3.0 test kernel. Kim's repository describes the proof of concept and does not include the code.

This is not the [IPv4 TCP options use-after-free](linux-tcp-options.md), the [TCP SYN-ACK options use-after-free](linux-tcp-rcu.md), or [FragNesia](linux-fragnesia.md).

**CISA KEV:** Not listed (catalog 2026.11.24, checked 2026-11-24). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Introduced | 2015-10-03; time/TZ unknown | Commit `079096f103fa`. Present from Linux 4.4. [kernel.org][cve] |
| Upstream fix merged | 2026-11-03; time/TZ unknown | Commit `4e2b3ef19e0e`. Kim wrote it; Paolo Abeni merged it. [kernel.org][cve] |
| CVE record published | 2026-11-10 18:19:08 UTC | kernel.org CNA. First fixed stable releases then: 6.12.117, 6.18.63, 7.3.4. [kernel.org][cve] |
| kernel.org record updated | 2026-11-23 | Adds 5.10.275, 5.15.226, 6.1.193, and 6.6.163, and a CVSS 3.1 7.5 score. |
| **Public technical disclosure** | **2026-11-15 16:00:04 UTC** | Kim posted to oss-security after the linux-distros embargo ended. His message is dated 2026-11-16 01:00:04 +0900. [oss-security][oss] |
| Debian bookworm and trixie fixed | 2026-11-13 and 2026-11-15; time/TZ unknown | trixie: linux 6.12.117-1, [DSA-6628-1][dsa] (November 13). bookworm: linux 6.1.192-1, [DLA-4906-1][dla] (November 15). The security archive publishes bookworm as 6.1.192-2. [Debian tracker][debian] |
| Oracle Linux UEK fixed | 2026-11-12 and 2026-11-13; time/TZ unknown | UEK on Oracle Linux 7, 8, 9, and 10. [Oracle][oracle] |
| Amazon Linux 2 and 2023 | 2026-11-12 and 2026-11-17; time unknown | The 5.10 extra, ALAS2KERNEL-5.10-2026-139, fixes `kernel-5.10.273-275.1133`, released November 12 and updated November 17. The 5.15 extra was released November 12, not November 17. |
| Ubuntu page reread | 2026-12-21; time unknown | Ubuntu's page says last updated 19 December 2026. The generic `linux` package is fixed: 26.10 `7.3.0-15.15`, 26.04 `7.0.0-48.48`, 24.04 `6.8.0-155.155`, and 22.04 `5.15.0-208.218`. Generic 20.04, 18.04, and 16.04 fixes require Ubuntu Pro; several non-generic flavours remain work in progress. [Ubuntu][ubuntu] |
| SUSE packages and live patches released | 2026-12-10; time/TZ unknown | SUSE now lists security advisories and released kernel packages, including SLES 15 SP7 `kernel-default` 6.4.0-150700.53.97.1. Released live patches cover listed SLE 12 SP5 and 15 SP4 through SP7 kernel streams; SLES 16.0 and 16.1 kernel packages remain In progress. [SUSE][suse] |
| Red Hat and AlmaLinux | 2026-11-23; time/TZ unknown | RHSA-2026:102168, 102167, 102218, and 102219. AlmaLinux published the same four as ALSA. |
| Rocky Linux 10 and RHEL 9 kernel-rt | 2026-11-23 and 2026-11-24 | Rocky 10 `kernel-6.12.0-264.20.1.el10_3` names the CVE. RHSA-2026:102167 ships RHEL 9 `kernel-rt`. |
| **Oracle Linux RHCK** | **2026-11-23; time/TZ unknown** | ELSA-2026-102218 is `kernel-4.18.0-553.189.1.el8_10` on Oracle Linux 8. ELSA-2026-102167 is `kernel-5.14.0-741.26.1.el9_9` on Oracle Linux 9. ELSA-2026-102168 is `kernel-6.12.0-264.19.1.el10_3` on Oracle Linux 10. Each changelog names CVE-2026-99288. [Oracle][oracle] |
| Rocky Linux 8 and 9 | Package directories dated 2026-11-20 | Rocky 9 is `kernel-5.14.0-741.27.1.el9_9`. Rocky 8 is `kernel-4.18.0-553.189.1.el8_10`. Both changelogs name the CVE. There is no RLSA. |
| RHEL 9.4 | 2026-11-30 | RHSA-2026:104677 is `kernel-5.14.0-427.166.1.el9_4`. The base RHEL 9 kernel was already fixed. |
| **Last updated** | **2026-12-21 (America/New_York)** | Updated Ubuntu generic-kernel fixed releases and outstanding non-generic flavour status. SLES 16.0 and 16.1 remain In progress. |

## Detection

Record the running kernel with `uname -r` and compare it with the distribution row below, not with the upstream version alone. A distribution backport can carry an older-looking version string. A container uses the host kernel.

The listener does not have to be anything special. Nginx, Apache, and SSH at their defaults are enough, because the only requirement is a TCP port the attacker can reach and more than one receive context. A host with a single RX queue and RPS and RFS off does not meet the race condition Kim describes. Confirm that with `ethtool -l <interface>` and `sysctl net.core.rps_sock_flow_entries`; do not treat a default of one queue as a fix.

| Distribution | Release | Status, checked 2026-12-21 |
|---|---|---|
| Upstream stable | 5.10, 5.15, 6.1, 6.6, 6.12, 6.18, 7.3 | Fixed in 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, and 7.3.4. The four long-term releases are dated 2026-11-23. [kernel.org][cve] |
| Red Hat Enterprise Linux | 8, 9, 10 | `kernel` is fixed. RHEL 10 is `kernel-6.12.0-264.19.1.el10_3` ([RHSA-2026:102168](https://access.redhat.com/errata/RHSA-2026:102168), 2026-11-23). RHEL 9 is `kernel-5.14.0-741.26.1.el9_9` ([RHSA-2026:102167](https://access.redhat.com/errata/RHSA-2026:102167)). RHEL 9.4 Update Services for SAP Solutions, AUS, and Extended Life Cycle are `kernel-5.14.0-427.166.1.el9_4` ([RHSA-2026:104677](https://access.redhat.com/errata/RHSA-2026:104677), 2026-11-30). RHEL 8 is `kernel-4.18.0-553.189.1.el8_10` ([RHSA-2026:102218](https://access.redhat.com/errata/RHSA-2026:102218)) and `kernel-rt-4.18.0-553.189.1.rt7.530.el8_10` ([RHSA-2026:102219](https://access.redhat.com/errata/RHSA-2026:102219)). RHEL 9 `kernel-rt` is `kernel-rt-5.14.0-741.26.1.el9_9`, shipped in the same RHSA-2026:102167. Red Hat's CVE feed still says that line is Affected. RHEL 8.8 Telecommunications and SAP is `kernel-4.18.0-477.181.1.el8_8` ([RHSA-2026:102709](https://access.redhat.com/errata/RHSA-2026:102709), 2026-11-24). RHEL 6 and 7 are not affected. [Red Hat][rh] |
| Ubuntu | 16.04 through 26.10 | Generic `linux` is fixed in 26.10 `7.3.0-15.15`, 26.04 `7.0.0-48.48`, 24.04 `6.8.0-155.155`, and 22.04 `5.15.0-208.218`. Generic 20.04, 18.04, and 16.04 are fixed through Ubuntu Pro. 14.04 is Not affected. Do not generalize that result to another kernel flavour: some HWE, real-time, Raspberry Pi, and cloud entries remain Vulnerable, work in progress. Priority High. The page was last updated 19 December 2026. Ubuntu scores it CVSS 4.0 8.2 and CVSS 3.1 5.9. [Ubuntu][ubuntu] |
| Debian | bookworm, trixie, forky, sid | bookworm security is fixed at 6.1.192-2 ([DLA-4906-1][dla] names 6.1.192-1). trixie security is fixed at 6.12.117-1 ([DSA-6628-1][dsa]). forky is fixed at 7.3.4-1. sid is fixed at 7.3.6-1, read 2026-11-29. On November 16 forky 7.2.15-1 was still vulnerable. [Debian][debian] |
| SUSE / SLES | 12 SP5, 15 SP4 through SP7, 16.0, 16.1 | SUSE now lists security advisories and released packages. SLES 15 SP7 `kernel-default` is Released at 6.4.0-150700.53.97.1; SUSE Linux Micro 6.0 and 6.1 are Released at `kernel-default` 6.4.0-159998.56.1. Released live-patch packages are listed for supported SLE 12 SP5 and SLE 15 SP4 through SP7 kernel streams. SLES 16.0 and 16.1 `kernel-default` remain In progress, so use the status for the exact product and package. SLES 11 SP4 is not affected. [SUSE][suse] |
| Amazon Linux | 2 and 2023 | 2023 `kernel` is fixed at 6.1.190-237.442 ([ALAS2023-2026-3455][alas3455], released 2026-11-12). 2023 `kernel6.12` is fixed at 6.12.115-140.210 ([ALAS2023-2026-3448][alas3448], same date). 2023 `kernel6.18` is fixed at 6.18.62-127.179 ([ALAS2023-2026-3477][alas3477], released 2026-11-17), and that advisory includes a livepatch package. Amazon Linux 2 core is fixed at 4.14.355-287.769 ([ALAS2-2026-4124][alas24124], released 2026-11-17), also with a livepatch package. The 5.4 extra is `kernel-5.4.302-229.517` ([ALAS2KERNEL-5.4-2026-138][alas54]). The 5.10 extra is `kernel-5.10.273-275.1133` ([ALAS2KERNEL-5.10-2026-139][alas510]), released 2026-11-12 and updated 2026-11-17. The 5.15 extra is `kernel-5.15.224-160.263` ([ALAS2KERNEL-5.15-2026-121][alas515]), released 2026-11-12 and updated 2026-11-17, not first released on November 17. [Amazon][alas] |
| AlmaLinux | 8, 9, 10 | Fixed on 2026-11-23, the same builds as Red Hat. AlmaLinux 10 is [ALSA-2026:102168](https://errata.almalinux.org/10/ALSA-2026-102168.html), `kernel-6.12.0-264.19.1.el10_3`. AlmaLinux 9 is [ALSA-2026:102167](https://errata.almalinux.org/9/ALSA-2026-102167.html), `kernel-5.14.0-741.26.1.el9_9`. AlmaLinux 8 is [ALSA-2026:102218](https://errata.almalinux.org/8/ALSA-2026-102218.html) and [ALSA-2026:102219](https://errata.almalinux.org/8/ALSA-2026-102219.html). |
| Rocky Linux | 8, 9, 10 | Rocky 10 BaseOS is `kernel-6.12.0-264.20.1.el10_3` and RT is `kernel-rt-6.12.0-264.20.1.el10_3`. Rocky 9 BaseOS is `kernel-5.14.0-741.27.1.el9_9`. Rocky 8 BaseOS is `kernel-4.18.0-553.189.1.el8_10`. RLSA-2026:102218 and RLSA-2026:102219, both November 25, name this CVE for Rocky 8 `kernel` and `kernel-rt`. The Rocky 8 and 9 package directories are dated 2026-11-20. |
| Oracle Linux | UEK on 7, 8, 9, 10, and RHCK on 8, 9, 10 | Fixed in the Unbreakable Enterprise Kernel. [ELSA-2026-500630][elsa630] (November 12) covers UEK on 7 and 8. [ELSA-2026-500631][elsa631] (November 13) covers UEK on 8 and 9. [ELSA-2026-500632][elsa632] (November 12) covers UEK on 9 and 10. The Red Hat-compatible kernel is [ELSA-2026-102218][elsa218] (November 23), `kernel-4.18.0-553.189.1.el8_10` on Oracle Linux 8; [ELSA-2026-102167](https://linux.oracle.com/errata/ELSA-2026-102167.html) (November 23), `kernel-5.14.0-741.26.1.el9_9` on Oracle Linux 9; and [ELSA-2026-102168](https://linux.oracle.com/errata/ELSA-2026-102168.html) (November 23), `kernel-6.12.0-264.19.1.el10_3` on Oracle Linux 10. [Oracle][oracle] |

A row that says no advisory was found means **unknown**, not fixed.

## Remediation

Install the distribution kernel that names CVE-2026-99288, then reboot into it. Installing the package does not change the kernel that is running.

Debian bookworm, trixie, forky, and sid, Red Hat Enterprise Linux 8, 9, and 10 `kernel` and RHEL 9 `kernel-rt`, AlmaLinux 8, 9, and 10, Rocky Linux 8, 9, and 10, Amazon Linux 2, Amazon Linux 2023's default kernel, `kernel6.12`, and `kernel6.18`, the Oracle Linux Unbreakable Enterprise Kernel, and Ubuntu's generic `linux` package on 22.04 through 26.10 have that package. Ubuntu generic 16.04 through 20.04 require Ubuntu Pro. SUSE has released packages and live patches for the products listed above; use SUSE's exact product and package status. SLES 16.0 and 16.1, and Ubuntu non-generic flavours still marked work in progress, await their own package. Until yours does:

1. Prefer the upstream stable floors only where you already build your own kernel: 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, or 7.3.4. Do not cherry-pick `4e2b3ef19e0e` into a distribution kernel.
2. Kim's temporary mitigations, which he says block the race he demonstrated: set `net.ipv4.tcp_syncookies=0` in **each** network namespace, or reduce the exposed interface to one RX queue and disable RPS and RFS. Disabling SYN cookies weakens SYN-flood protection. Neither is a fix, and neither covers a kernel that is still missing the patch.
3. Keep administrative TCP listeners off untrusted networks. That reduces who can send the packets. It does not fix a listener that must stay open.

## Verification

After the reboot, `uname -r` matches the package the distribution lists for CVE-2026-99288. Do not send the packets Kim describes.

## Compromise response

The demonstrated result is a kernel panic, which stops the host rather than leaving a process behind. No source reports exploitation in the wild. If a host panics with a NULL dereference in `tcp_v4_rcv` while it was reachable, preserve the crash dump and treat the exposure as a lead. The patch does not explain an earlier crash.

## Sources

- [CVE-2026-99288][cve] — kernel.org, published 2026-11-10 18:19:08 UTC, updated 2026-11-23. CVSS 3.1 7.5. Introduced by `079096f103fa`, fixed by `4e2b3ef19e0e`. Unaffected from 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, and 7.3.4.
- [oss-security, Hyunwoo Kim][oss] — 2026-11-15 16:00:04 UTC. The disclosure, the two trigger paths, the timing measurements, and the two mitigations.
- [V4bel/NoisyTCP](https://github.com/V4bel/NoisyTCP) — the same write-up. The repository describes the proof of concept and does not include the code.
- [Red Hat CVE-2026-99288][rh] — Important, CVSS 3.1 7.5, preliminary. RHEL 8, 9, and 10 affected; RHEL 6 and 7 not affected. No erratum. Red Hat says no data alteration and no code execution.
- [Ubuntu CVE-2026-99288][ubuntu] — read 2026-12-21; priority High and page last updated 19 December 2026. Generic `linux` is fixed in 26.10 `7.3.0-15.15`, 26.04 `7.0.0-48.48`, 24.04 `6.8.0-155.155`, and 22.04 `5.15.0-208.218`; 20.04, 18.04, and 16.04 generic fixes require Ubuntu Pro. 14.04 is Not affected. Some non-generic Ubuntu kernel flavours remain Vulnerable, work in progress. Ubuntu scores it CVSS 4.0 8.2 and CVSS 3.1 5.9.
- [Debian security tracker, CVE-2026-99288][debian] — read 2026-11-22. bookworm security 6.1.192-2 fixed (fixed version 6.1.192-1, [DLA-4906-1][dla], November 15). trixie security 6.12.117-1 fixed ([DSA-6628-1][dsa], November 13). forky 7.3.4-1 fixed. sid 7.3.5-1 fixed. On November 16 forky was 7.2.15-1 and vulnerable.
- [Oracle Linux CVE-2026-99288][oracle] — Important. UEK errata: ELSA-2026-500630 (November 12, Oracle Linux 7 and 8), ELSA-2026-500631 (November 13, Oracle Linux 8 and 9), ELSA-2026-500632 (November 12, Oracle Linux 9 and 10). [ELSA-2026-102218][elsa218] (November 23) is the Red Hat-compatible kernel on Oracle Linux 8, `kernel-4.18.0-553.189.1.el8_10`. [ELSA-2026-102167](https://linux.oracle.com/errata/ELSA-2026-102167.html) and [ELSA-2026-102168](https://linux.oracle.com/errata/ELSA-2026-102168.html), both November 23, add it on Oracle Linux 9 and 10. Oracle's own CVSS 3.1 vector scores 8.1 and is marked preliminary.
- [SUSE CVE-2026-99288][suse] — read 2026-12-11. Important. CVSS 3.1 8.1 and CVSS 4.0 9.2. SUSE now lists security advisories, released kernel packages, and released live-patch packages. SLES 15 SP7 `kernel-default` is Released at 6.4.0-150700.53.97.1; live patches are Released for listed SLE 12 SP5 and SLE 15 SP4 through SP7 kernel streams. SLES 16.0 and 16.1 `kernel-default` remain In progress. SLES 11 SP4 is not affected.
- [Amazon Linux CVE-2026-99288][alas] — AL2023 kernel fixed in [ALAS2023-2026-3455][alas3455] at 6.1.190-237.442. AL2023 kernel6.12 fixed in [ALAS2023-2026-3448][alas3448] at 6.12.115-140.210. AL2023 kernel6.18 fixed in [ALAS2023-2026-3477][alas3477] at 6.18.62-127.179, released 2026-11-17. Amazon Linux 2 core fixed in [ALAS2-2026-4124][alas24124] at 4.14.355-287.769, the same day. Amazon's own vector is CVSS 3.1 7.5, availability only.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.24, released 2026-11-24T17:47:46.199Z, checked 2026-11-24. CVE-2026-99288 is not in it.
- Rocky Linux BaseOS and RT package changelogs — `kernel-6.12.0-264.20.1.el10_3` and `kernel-rt-6.12.0-264.20.1.el10_3` on Rocky 10, `kernel-5.14.0-741.27.1.el9_9` on Rocky 9, and `kernel-4.18.0-553.189.1.el8_10` on Rocky 8 name CVE-2026-99288. No RLSA was published. The Rocky 8 and 9 directories are dated 2026-11-20.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-99288
[oss]: https://www.openwall.com/lists/oss-security/2026/11/15/2
[rh]: https://access.redhat.com/security/cve/CVE-2026-99288
[ubuntu]: https://ubuntu.com/security/CVE-2026-99288
[debian]: https://security-tracker.debian.org/tracker/CVE-2026-99288
[dsa]: https://lists.debian.org/debian-security-announce/2026/msg00548.html
[dla]: https://lists.debian.org/debian-lts-announce/2026/11/msg00032.html
[oracle]: https://linux.oracle.com/cve/CVE-2026-99288.html
[suse]: https://www.suse.com/security/cve/CVE-2026-99288.html
[alas]: https://explore.alas.aws.amazon.com/CVE-2026-99288.html
[alas3455]: https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3455.html
[alas3448]: https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3448.html
[alas3477]: https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3477.html
[alas24124]: https://alas.aws.amazon.com/AL2/ALAS2-2026-4124.html
[alas54]: https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.4-2026-138.html
[alas510]: https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.10-2026-139.html
[alas515]: https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.15-2026-121.html
[elsa630]: https://linux.oracle.com/errata/ELSA-2026-500630.html
[elsa631]: https://linux.oracle.com/errata/ELSA-2026-500631.html
[elsa632]: https://linux.oracle.com/errata/ELSA-2026-500632.html
[elsa218]: https://linux.oracle.com/errata/ELSA-2026-102218.html
