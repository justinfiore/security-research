# Linux kernel: GRO aggregation, and an NFS callback session

**Last updated:** 2026-12-16 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-gro-aggregation-and-an-nfs-callback-session) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

kernel.org scored two older Linux kernel CVE records CVSS 3.1 9.8 Critical on 2026-12-14. The records themselves were published in August and September with no score, which is why they were not in the guide. NVD has not added a score of its own. One is in generic receive offload and any packet can reach it. The other is in the NFS server and needs a client that can open a callback session. Neither record reports exploitation in the wild. This is not the [December 7 set](linux-december-7.md).

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). Neither CVE is in the catalog. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [What each flaw needs](#what-each-flaw-needs)
- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## What each flaw needs

kernel.org is the CNA for both. A vendor that scores the same flaw lower is named in [Remediation](#remediation). The first fixed tag is the CNA's unaffected line, not a distribution package.

| CVE | CNA score | What has to be true | First fixed upstream |
|---|---|---|---|
| [CVE-2026-80725](https://www.cve.org/CVERecord?id=CVE-2026-80725) | 9.8 | The host aggregates packets with GRO past 64 KB. The CNA says the check that should limit that to plain TCP was loosened, so other traffic can be aggregated. Present since 5.19. | 6.1.185, 6.6.154, 6.12.106, 6.18.47, and later tags the record also names. |
| [CVE-2026-89708](https://www.cve.org/CVERecord?id=CVE-2026-89708) | 9.8 | An NFS client destroys a session while a callback is still in flight. The CNA says the server frees the session and the callback then uses it. Present since 2.6.38. | 6.1.195, 6.6.165, 6.12.111, 6.18.50, and 7.2.4. |

Red Hat scores both below the CNA. CVE-2026-80725 is CVSS 3.1 8.6 Important, with RHEL 6, 7, and 8 Not affected. CVE-2026-89708 is 7.5 Important, with RHEL 6 Not affected and RHEL 7 Affected. Those are Red Hat's scores. They do not replace the CNA score.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Records published, unscored | 2026-08-29 and 2026-09-11 | kernel.org CNA. No CVSS at publication. |
| **Scored** | **2026-12-14; time unknown** | Both records updated. kernel.org score 9.8. NVD shows the records modified 2026-12-14. |
| Debian security kernel | Tracker read 2026-12-16 | trixie and forky are fixed for both. bookworm security 6.1.194-1 fixes only CVE-2026-80725. |
| **Last updated** | **2026-12-16 (America/New_York)** | New item. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. Match that build to a vendor advisory that names the CVE. The upstream floors above are not a verdict for a distribution kernel.
3. Decide which row can fire:
   - Any host that receives packets is the path the CNA describes for CVE-2026-80725. GRO is on by default.
   - An NFS server (`nfsd`) with clients that are not fully trusted is the path for CVE-2026-89708. A host that only mounts NFS, and does not serve it, is outside that record.
4. A kernel changelog that names one CVE does not prove the other is present.

No public proof of concept was found for either record. Do not send packets or NFS calls to test them.

## Remediation

Install a distribution kernel that names the CVE and reboot into it. Installing the package does not fix a running host.

| Distribution | Status checked 2026-12-16 | What to install |
|---|---|---|
| Debian | CVE-2026-80725: bookworm security `linux` 6.1.194-1, trixie 6.12.117-1, and forky 7.3.8-1 are fixed. CVE-2026-89708: trixie 6.12.117-1 and forky 7.3.8-1 are fixed, and bookworm security 6.1.194-1 is still vulnerable. bookworm's optional `linux-6.12` 6.12.121-1~deb12u1 is fixed for both. | trixie and forky: the current kernel covers both. bookworm: 6.1.194-1 covers only the GRO flaw. |
| Ubuntu | Not opened. | Unknown. |
| Red Hat | CVE-2026-80725: RHEL 9 is `kernel-5.14.0-741.31.1.el9_9` (RHSA-2026:109533) and RHEL 10.2 EUS is `kernel-6.12.0-211.82.1.el10_2` (RHSA-2026:115014). RHEL 6, 7, and 8 are Not affected. RHEL 9 `kernel-rt` is still Affected. CVE-2026-89708: RHEL 8 is `kernel-4.18.0-553.192.1.el8_10` (RHSA-2026:107409), RHEL 9 is `kernel-5.14.0-741.29.1.el9_9` (RHSA-2026:105696), and RHEL 10 is `kernel-6.12.0-264.19.1.el10_3` (RHSA-2026:102168). RHEL 7 is Affected, with no erratum. Red Hat scores them 8.6 and 7.5. | Reboot into the kernel the erratum names. One erratum does not cover both CVEs. |
| SUSE | Not opened. | Unknown. |
| Amazon Linux | Not opened. | Unknown. |

## Verification

- After reboot, `uname -r` matches the build named in the advisory for the CVE you patched.
- A bookworm host on 6.1.194-1 is fixed for CVE-2026-80725 and not for CVE-2026-89708.
- Do not use a proof of concept as the check.

## Compromise response

No compromise indicators were published for either record. A kernel oops in GRO receive, or in `nfsd` while a callback is running, is a reason to keep the crash dump, not proof of an attack. Rebooting into a fixed kernel does not remove persistence.

## Sources

- kernel.org CNA records: [CVE-2026-80725](https://www.cve.org/CVERecord?id=CVE-2026-80725), published 2026-08-29 and updated 2026-12-14, and [CVE-2026-89708](https://www.cve.org/CVERecord?id=CVE-2026-89708), published 2026-09-11 and updated 2026-12-14. Scores, prerequisites, and unaffected version lines are taken from those records.
- Debian security tracker, read 2026-12-16, for both.
- Red Hat security-data API, read 2026-12-16, for both.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.15, checked 2026-12-16.
