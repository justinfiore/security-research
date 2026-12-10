# Linux kernel: December 7 Critical fixes

**Last updated:** 2026-12-10 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-three-critical-fixes-from-december-7) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

kernel.org published three Linux kernel CVE records on 2026-12-07 and scored each one CVSS 3.1 Critical, 9.4 or 9.8. NVD has not added a score of its own. One is in the generic receive path and any packet can reach it. One is in the Broadcom BCM4908 Ethernet driver. One is in the SRP target and needs an RDMA peer. None of the records reports exploitation in the wild. The same day kernel.org also published 66 High records, and NVIDIA published CVE-2026-65152 for its own GPU driver. Those are not in this page. This is not the [December 3 set](linux-december-3.md).

**CISA KEV:** Not listed (catalog 2026.12.09, checked 2026-12-10). None of the three is in the catalog. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| [CVE-2026-143522](https://www.cve.org/CVERecord?id=CVE-2026-143522) | 9.8 | The host decapsulates a packet enough times that the 16-bit header offsets wrap. The CNA says a later header update then points outside the buffer. Present since 3.11. | 6.1.194, 6.6.164, 6.12.121, 6.18.67, and 7.3.8. No 5.10 or 5.15 tag. |
| [CVE-2026-143754](https://www.cve.org/CVERecord?id=CVE-2026-143754) | 9.8 | The host has a Broadcom BCM4908 Ethernet device, and the transmit interrupt runs while a packet is queued. The CNA says the two sides share the ring with no ordering. Present since 5.13. | Same floors as CVE-2026-143522. |
| [CVE-2026-143551](https://www.cve.org/CVERecord?id=CVE-2026-143551) | 9.4 | An RDMA peer sends an SRP command with more than 255 indirect descriptors. The CNA says the count is stored in an 8-bit field. Present since 4.7. | Same floors as CVE-2026-143522. |

Red Hat scores all three CVSS 3.1 7.5 Important and has published no erratum. CVE-2026-143522 is Affected on RHEL 6 through 10. CVE-2026-143754 is Not affected on RHEL 6 through 10. CVE-2026-143551 is Affected on RHEL 7 through 10 and Not affected on RHEL 6. Those are Red Hat's scores. They do not replace the CNA score.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| **Records published** | **2026-12-07; time unknown** | kernel.org CNA. NVD's published timestamp for all three is 2026-12-07. |
| Upstream stable tags | The CNA unaffected lines name 6.1.194, 6.6.164, 6.12.121, 6.18.67, and 7.3.8 | A tag is not a distribution package. |
| Debian security kernel | Tracker read 2026-12-10 | bookworm security `linux` 6.1.194-1 and trixie security 6.12.121-1 are fixed for all three. forky 7.3.6-1 is still vulnerable. sid 7.3.8-1 is fixed. |
| **Last updated** | **2026-12-10 (America/New_York)** | New item. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. Match that build to a vendor advisory that names the CVE. The upstream floors above are not a verdict for a distribution kernel.
3. Decide which rows can fire:
   - Any host that receives encapsulated packets, such as VXLAN, Geneve, or IPIP, is the path the CNA describes for CVE-2026-143522. The record does not name a config switch.
   - `lspci` showing a Broadcom BCM4908 is the path for CVE-2026-143754. Other NICs are outside it.
   - An SRP target (`srpt`, an RDMA SCSI target) is the path for CVE-2026-143551. A host with no RDMA devices is outside it.
4. A kernel changelog that names one CVE in this table does not prove the other two are present.

No public proof of concept was found for these three records. Do not send packets to test them.

## Remediation

Install a distribution kernel that names the CVE and reboot into it. Installing the package does not fix a running host. Do not copy an upstream commit into a production kernel.

| Distribution | Status checked 2026-12-10 | What to install |
|---|---|---|
| Debian | bookworm security `linux` 6.1.194-1 and trixie security 6.12.121-1 are fixed for all three. The plain bookworm 6.1.176-1 and trixie 6.12.117-1 builds are still vulnerable. forky 7.3.6-1 is vulnerable. sid 7.3.8-1 is fixed. | bookworm: 6.1.194-1 from security. trixie: 6.12.121-1 from security. Then reboot. |
| Ubuntu | Not opened. | Unknown. |
| Red Hat | No erratum. CVE-2026-143522: RHEL 6 through 10 Affected, scored 7.5. CVE-2026-143754: RHEL 6 through 10 Not affected, scored 7.5. CVE-2026-143551: RHEL 7 through 10 Affected, RHEL 6 Not affected, scored 7.5. | No package. Not affected on one record does not clear the set. |
| SUSE | The page for CVE-2026-143522 returned 404. | No page, so no released package was found. |
| Amazon Linux | The page for CVE-2026-143522, modified 2026-12-08, scores it CVSS 3.1 7.5 and lists the Amazon Linux 2 `kernel` and the Amazon Linux 2023 `kernel`, `kernel6.12`, and `kernel6.18` as Pending Fix, with no advisory. The vector Amazon quotes is availability only. | No package. |

## Verification

- After reboot, `uname -r` matches the build named in the advisory for the CVE you patched.
- A bookworm host still on 6.1.176-1, or a trixie host still on 6.12.117-1, has not picked up the security kernel.
- Do not use a proof of concept as the check.

## Compromise response

No compromise indicators were published for these three records. A kernel oops in the receive path, or in `bcm4908_enet` or `srpt`, is a reason to keep the crash dump, not proof of an attack. Rebooting into a fixed kernel does not remove persistence.

## Sources

- kernel.org CNA records, published 2026-12-07: [CVE-2026-143522](https://www.cve.org/CVERecord?id=CVE-2026-143522), [CVE-2026-143754](https://www.cve.org/CVERecord?id=CVE-2026-143754), [CVE-2026-143551](https://www.cve.org/CVERecord?id=CVE-2026-143551). Scores, prerequisites, and unaffected version lines are taken from those records.
- Debian security tracker, read 2026-12-10, for all three.
- Red Hat security-data API, read 2026-12-10, for all three. No erratum on any of them.
- [Amazon Linux CVE-2026-143522](https://explore.alas.aws.amazon.com/CVE-2026-143522.html), modified 2026-12-08.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.09, checked 2026-12-10.
