# Linux kernel: December 3 Critical fixes

**Last updated:** 2026-12-11 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-three-critical-fixes-from-december-3) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

kernel.org published three Linux kernel CVE records on 2026-12-03 and scored each one CVSS 3.1 Critical. NVD has not added a score of its own. One is a TCP flaw any peer can reach. One is an NFS-over-RDMA client flaw. One is a confidential-guest flaw that needs a host the guest does not trust. None of the records reports exploitation in the wild. The same day kernel.org also published 99 High records, mostly local; those are not in this page. This is not the [November 30 set](linux-november-30.md) and not [USB2Shell](linux-usb2shell.md).

**CISA KEV:** Not listed (catalog 2026.12.03, checked 2026-12-04). None of the three is in the catalog. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| [CVE-2026-143152](https://www.cve.org/CVERecord?id=CVE-2026-143152) | 9.8 | A TCP peer sends a second FIN that the stack coalesces into a segment that already carries FIN. The CNA says the stack then walks the out-of-order queue with the wrong end sequence. Present since 3.18. | 6.1.194, 6.6.164, 6.12.121, 6.18.66, and 7.3.7. |
| [CVE-2026-143156](https://www.cve.org/CVERecord?id=CVE-2026-143156) | 9.8 | An NFS client using RDMA unmaps memory while the transport disconnects. The CNA says the unmap posts work to a queue the disconnect has already drained. Present since 5.7. | 6.1.194, 6.6.164, 6.12.121, 6.18.67, and 7.3.7. |
| [CVE-2026-143211](https://www.cve.org/CVERecord?id=CVE-2026-143211) | 9.3 | A confidential guest uses the KVM PTP clock, and the host makes the page-encryption change fail. The CNA says the guest then frees a page that is still shared with the host. Present from the 5.15.175 and 6.1.121 stable points, and from 6.4. | 5.15.227, 6.1.194, 6.6.164, 6.12.120, 6.18.66, and 7.3.7. |

Red Hat scores all three below the CNA and has published no erratum. CVE-2026-143152 is CVSS 3.1 7.5, with RHEL 6 through 10 `kernel` Affected. CVE-2026-143156 is 7.5, with RHEL 6, 8, 9, and 10 Affected and RHEL 7 Not affected. CVE-2026-143211 is 8.2, with only RHEL 10 Affected and RHEL 6 through 9 Not affected. Those are Red Hat's scores. They do not replace the CNA score.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| **Records published** | **2026-12-03; time unknown** | kernel.org CNA. NVD's published timestamp for all three is 2026-12-03. |
| Upstream stable tags | CNA records updated 2026-12-06 | All three name 6.1.194, 6.6.164, and 7.3.7; CVE-2026-143152 and CVE-2026-143156 name 6.12.121, while CVE-2026-143211 names 6.12.120. CVE-2026-143156 additionally names 6.18.67. A tag is not a distribution package. |
| Debian security kernel | Tracker read 2026-12-11 | bookworm-security 6.1.194-1, trixie-security 6.12.121-1, and forky/sid 7.3.8-1 are fixed for all three; the regular bookworm and trixie versions remain vulnerable. |
| **Last updated** | **2026-12-11 (America/New_York)** | Debian published fixes; other distribution status is unchanged. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. Match that build to a vendor advisory that names the CVE. The upstream floors above are not a verdict for a distribution kernel. Debian has published fixes; status for the other distributions remains as listed below.
3. Decide which rows can fire:
   - Any host that accepts TCP connections is on the path for CVE-2026-143152. There is no config switch in the record.
   - An NFS client that mounts with `rdma` or `proto=rdma` is the path for CVE-2026-143156. An NFS client on TCP is outside it.
   - A confidential guest (AMD SEV or Intel TDX) that loads `ptp_kvm` is the path for CVE-2026-143211. The host is the attacker the record describes, not the vulnerable side. A guest that is not confidential is outside it.
4. A kernel changelog that names one CVE in this table does not prove the other two are present.

No public proof of concept was found for these three records. Do not send packets to test them.

## Remediation

Install a distribution kernel that names the CVE and reboot into it. Debian has published fixes for all three; the availability and applicability of other distribution fixes remains as listed below. Do not copy an upstream commit into a production kernel.

| Distribution | Status checked 2026-12-11 | What to install |
|---|---|---|
| Debian | The tracker marks all three fixed in bookworm-security `linux` 6.1.194-1 and trixie-security `linux` 6.12.121-1, and marks forky and sid fixed at 7.3.8-1. Regular bookworm 6.1.176-1 and trixie 6.12.117-1 remain vulnerable. | Install the security-suite kernel for bookworm or trixie, or `linux` 7.3.8-1 or later for forky/sid, then reboot. |
| Ubuntu | Not opened. | Unknown. |
| Red Hat | No erratum. CVE-2026-143152: RHEL 6 through 10 Affected, scored 7.5. CVE-2026-143156: RHEL 6, 8, 9, and 10 Affected, RHEL 7 Not affected, scored 7.5. CVE-2026-143211: RHEL 10 Affected, RHEL 6 through 9 Not affected, scored 8.2. | No package. Not affected on one record does not clear the set. |
| SUSE | The page for CVE-2026-143152 exists and rates no severity. SUSE's overall state is New, and `kernel-default` on SLES 15 SP7, 16.0, and 16.1 is Analysis. Analysis is not a released package. The pages for the other two were not read line by line. | No released package. |
| Amazon Linux | The pages for all three returned 404. | No page. |

## Verification

- After reboot, verify that the running kernel is the one installed from the Debian suite/version listed above, or that it matches a vendor advisory for the CVE you patched.
- Do not use a proof of concept as the check.

## Compromise response

No compromise indicators were published for these three records. A kernel oops during TCP receive, or in `frwr_unmap_sync`, is a reason to keep the crash dump, not proof of an attack. Rebooting into a fixed kernel does not remove persistence.

## Sources

- kernel.org CNA records, published 2026-12-03: [CVE-2026-143152](https://www.cve.org/CVERecord?id=CVE-2026-143152), [CVE-2026-143156](https://www.cve.org/CVERecord?id=CVE-2026-143156), [CVE-2026-143211](https://www.cve.org/CVERecord?id=CVE-2026-143211). Scores, prerequisites, and unaffected version lines are taken from those records.
- Debian security tracker, read 2026-12-11: [CVE-2026-143152](https://security-tracker.debian.org/tracker/CVE-2026-143152), [CVE-2026-143156](https://security-tracker.debian.org/tracker/CVE-2026-143156), and [CVE-2026-143211](https://security-tracker.debian.org/tracker/CVE-2026-143211). The bookworm-security fix is [DLA-4974-1](https://security-tracker.debian.org/tracker/DLA-4974-1); the trixie-security fix is [DSA-6688-1](https://security-tracker.debian.org/tracker/DSA-6688-1).
- Red Hat security-data API, read 2026-12-04, for all three. No erratum on any of them.
- [SUSE CVE-2026-143152](https://www.suse.com/security/cve/CVE-2026-143152.html), read 2026-12-04. Overall state New. `kernel-default` Analysis.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.03, checked 2026-12-04.
