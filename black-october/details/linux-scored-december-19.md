# Linux kernel: four flaws scored on December 19

**Last updated:** 2026-12-22 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-four-flaws-scored-on-december-19) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

kernel.org scored four older Linux kernel CVE records CVSS 3.1 9.8 Critical on 2026-12-19. The records were published in August and September with no score, which is why they were not in the guide. NVD has not added a score of its own. One is in IPsec and any packet that takes the async path can reach it. One is in the NFS client. One is in SCTP and needs a peer that can send a cookie. One is in the SMB client and needs a server that sends a malformed reply. None of the records reports exploitation in the wild. This is not the [December 16 set](linux-december-16.md).

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-22). None of the four is in the catalog. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [What each flaw needs](#what-each-flaw-needs)
- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## What each flaw needs

kernel.org is the CNA for every row. A vendor that scores the same flaw lower is named in [Remediation](#remediation). The first fixed tag is the CNA's unaffected line, not a distribution package.

| CVE | CNA score | What has to be true | First fixed upstream |
|---|---|---|---|
| [CVE-2026-72463](https://www.cve.org/CVERecord?id=CVE-2026-72463) | 9.8 | The host resumes an IPsec receive asynchronously, and the callback changes the device the packet is attached to. The CNA says the code then uses the device after it has been freed. Present from the 6.1.191, 6.6.160, 6.12.94, and 6.18.23 stable points, and from 6.19.13 and 7.0. | 6.1.191's line is fixed at 6.6.166, 6.12.112, 6.18.54, and 7.1.5. |
| [CVE-2026-72472](https://www.cve.org/CVERecord?id=CVE-2026-72472) | 9.8 | An NFS client walks its file-lock list. The CNA says the walk drops the lock that protects the list. Present since 4.0. | 6.1.191, 6.6.166, 6.12.97, 6.18.40, and 7.1.5. |
| [CVE-2026-74752](https://www.cve.org/CVERecord?id=CVE-2026-74752) | 9.8 | An SCTP peer sends a COOKIE_ECHO while cookie authentication is off. The CNA says the stack restores authentication fields from bytes the peer chose. Present since 2.6.24. | 6.1.196, 6.6.160, 6.12.114, 6.18.67, and 7.1.10. |
| [CVE-2026-89637](https://www.cve.org/CVERecord?id=CVE-2026-89637) | 9.8 | An SMB server sends a secondary TRANSACT2 reply that the client rejects after accepting the first. The CNA says the client then uses the first reply after freeing it. Present since 3.6. | 6.1.196, 6.6.166, 6.12.123, 6.18.51, and 7.2.4. |

Red Hat scores all four below the CNA. CVE-2026-72463 is 7.0, and Red Hat marks RHEL 6 through 10 Not affected. CVE-2026-72472 is 5.5 and is Fix deferred. CVE-2026-74752 is 8.8, and Red Hat has errata for it. CVE-2026-89637 is 7.5, with RHEL 9 and 10 Affected and no erratum. Those are Red Hat's scores. They do not replace the CNA score.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Records published, unscored | 2026-08-15, 2026-08-26, and 2026-09-11 | kernel.org CNA. No CVSS at publication. |
| **Scored** | **2026-12-19; time unknown** | All four records updated. kernel.org score 9.8. |
| Debian security kernel | Tracker read 2026-12-22 | trixie and forky are fixed for three of the four. bookworm security 6.1.195-1 is fixed for two. |
| **Last updated** | **2026-12-22 (America/New_York)** | New item. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. Match that build to a vendor advisory that names the CVE. The upstream floors above are not a verdict for a distribution kernel.
3. Decide which rows can fire:
   - A host that terminates IPsec, including a VTI tunnel, is the path for CVE-2026-72463.
   - An NFS client that takes file locks is the path for CVE-2026-72472.
   - A host that accepts SCTP associations is the path for CVE-2026-74752. The record says the flaw is reachable when cookie authentication is off.
   - An SMB client (`cifs`) talking to a server it does not fully trust is the path for CVE-2026-89637.
4. A kernel changelog that names one CVE in this table does not prove the other three are present.

No public proof of concept was found for these four records. Do not send packets to test them.

## Remediation

Install a distribution kernel that names the CVE and reboot into it. Installing the package does not fix a running host.

| Distribution | Status checked 2026-12-22 | What to install |
|---|---|---|
| Debian | CVE-2026-72463: bookworm, trixie, and forky are fixed, and Debian marks bookworm's 6.1 kernel not affected. CVE-2026-72472: bookworm security 6.1.195-1, trixie 6.12.117-1, and forky 7.3.9-1 are fixed. CVE-2026-74752: trixie 6.12.117-1 and forky 7.3.9-1 are fixed, and bookworm security 6.1.195-1 is still vulnerable. bookworm's optional `linux-6.12` 6.12.122-1~deb12u1 is fixed for it. CVE-2026-89637: forky and sid 7.3.9-1 are fixed, and bookworm security and trixie security are still vulnerable. | trixie: 6.12.117-1 covers three of the four. The SMB row needs a newer kernel. bookworm: 6.1.195-1 covers the NFS row only. |
| Ubuntu | Not opened. | Unknown. |
| Red Hat | CVE-2026-74752 has errata and no others do. RHEL 8 is `kernel-4.18.0-553.176.1.el8_10` (RHSA-2026:85773). RHEL 9 is `kernel-5.14.0-741.22.1.el9_9` (RHSA-2026:99135). RHEL 10 is `kernel-6.12.0-264.16.1.el10_3` (RHSA-2026:99133). RHEL 7 is Affected for that one, with no erratum. CVE-2026-72463: RHEL 6 through 10 Not affected, scored 7.0. CVE-2026-72472: Fix deferred, scored 5.5. CVE-2026-89637: RHEL 9 and 10 Affected, scored 7.5, with no erratum. | Reboot into the kernel the SCTP erratum names. That kernel does not cover the other three. |
| SUSE | Not opened. | Unknown. |
| Amazon Linux | Not opened. | Unknown. |

## Verification

- After reboot, `uname -r` matches the build named in the advisory for the CVE you patched.
- A trixie host on 6.12.117-1 is fixed for the IPsec, NFS, and SCTP rows and not for the SMB row.
- A bookworm host on 6.1.195-1 is fixed for the NFS row and not for the SCTP or SMB rows.
- Do not use a proof of concept as the check.

## Compromise response

No compromise indicators were published for these four records. A kernel oops in the IPsec receive path, or in `cifs_check_trans2`, is a reason to keep the crash dump, not proof of an attack. Rebooting into a fixed kernel does not remove persistence.

## Sources

- kernel.org CNA records: [CVE-2026-72463](https://www.cve.org/CVERecord?id=CVE-2026-72463) and [CVE-2026-72472](https://www.cve.org/CVERecord?id=CVE-2026-72472), published 2026-08-15; [CVE-2026-74752](https://www.cve.org/CVERecord?id=CVE-2026-74752), published 2026-08-26; [CVE-2026-89637](https://www.cve.org/CVERecord?id=CVE-2026-89637), published 2026-09-11. All four were updated 2026-12-19. Scores, prerequisites, and unaffected version lines are taken from those records.
- Debian security tracker, read 2026-12-22, for all four.
- Red Hat security-data API, read 2026-12-22, for all four.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.18, checked 2026-12-22.
