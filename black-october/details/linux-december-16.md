# Linux kernel: December 16 Critical fixes

**Last updated:** 2026-12-19 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-five-critical-fixes-from-december-16) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

kernel.org published five Linux kernel CVE records on 2026-12-16 and scored each one CVSS 3.1 Critical, from 9.1 to 9.8. NVD has not added a score of its own. Two are in the SMB and NFS clients and need a server the client talks to. One is in the NVMe fabrics client. One is in the USB/IP virtual host and needs a USB/IP peer. One is in IPsec and changes which policy a fragmented packet matches. None of the records reports exploitation in the wild. The same day kernel.org also published 66 High records. Those are not in this page. This is not the [GRO and NFS callback item](linux-gro-nfsd.md) and not [Dirty Wrap](linux-dirty-wrap.md).

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-19). None of the five is in the catalog. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| [CVE-2026-146045](https://www.cve.org/CVERecord?id=CVE-2026-146045) | 9.8 | An NVMe fabrics client reconnects, and the controller reports a different controller type than it did the first time. The CNA says the client keeps the new type. Present since 6.17. | 6.18.68 and 7.3.9. No 6.12 tag. |
| [CVE-2026-146174](https://www.cve.org/CVERecord?id=CVE-2026-146174) | 9.4 | A USB/IP peer sends a transfer whose reported length is larger than the buffer. The CNA says the virtual host returns that length to the driver after the receive fails. Present from the 4.19.92 and 5.4.7 stable points, and from 5.5. | 6.1.195, 6.6.165, 6.12.122, 6.18.68, and 7.3.9. |
| [CVE-2026-145952](https://www.cve.org/CVERecord?id=CVE-2026-145952) | 9.1 | An NFS client uses the flexfiles layout, and a server notification moves the device node while layout statistics are being encoded. The CNA says the encode then uses the node with no reference of its own. | 7.3.7 only. No 6.12 or 6.18 tag. |
| [CVE-2026-145989](https://www.cve.org/CVERecord?id=CVE-2026-145989) | 9.1 | An SMB client is writing back data, and the server becomes unreachable long enough that the client reports the host is down. The CNA says the client then drops the data instead of retrying. Present since 6.10. | 6.18.68 and 7.3.8. No 6.12 tag. |
| [CVE-2026-146029](https://www.cve.org/CVERecord?id=CVE-2026-146029) | 9.1 | The host matches an IPsec policy against an IPv6 atomic fragment. The CNA says the port and protocol fields are left unset, so the packet misses the policy that should have matched it. Present since 2.6.29. | 6.18.68 and 7.3.9. No 6.12 tag. |

Red Hat scores all five below the CNA and has published no erratum. CVE-2026-146045 is 7.5, with RHEL 10 Affected and RHEL 6 through 9 Not affected. CVE-2026-146174 is 8.2, with RHEL 9 and 10 Affected. CVE-2026-145989 is 7.1, with only RHEL 10 Affected. CVE-2026-145952 is 5.9 and CVE-2026-146029 is 5.3, both Fix deferred on the lines Red Hat still supports. Those are Red Hat's scores. They do not replace the CNA score.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| **Records published** | **2026-12-16; time unknown** | kernel.org CNA. NVD's published timestamp for all five is 2026-12-16. |
| Upstream stable tags | The CNA unaffected lines name 6.18.68 and 7.3.7 through 7.3.9 | A tag is not a distribution package. Only CVE-2026-146174 names a 6.12 tag. |
| Debian security kernel | Tracker read 2026-12-19 | bookworm security 6.1.195-1 and trixie security 6.12.122-1 are fixed for two of the five. forky and sid 7.3.9-1 are fixed for all five. |
| **Last updated** | **2026-12-19 (America/New_York)** | New item. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. Match that build to a vendor advisory that names the CVE. The upstream floors above are not a verdict for a distribution kernel.
3. Decide which rows can fire:
   - An NVMe client that connects to a fabrics target (`nvme-tcp`, `nvme-rdma`, or `nvme-fc`) is the path for CVE-2026-146045. A local NVMe disk is outside it.
   - A host running `usbip` as a virtual USB host, with a peer it does not fully trust, is the path for CVE-2026-146174.
   - An NFS client using the flexfiles layout (pNFS) is the path for CVE-2026-145952. The record names no fixed tag below 7.3.7.
   - An SMB client (`cifs`) mounting a server it does not fully trust is the path for CVE-2026-145989.
   - A host that applies an IPsec policy to IPv6 traffic is the path for CVE-2026-146029.
4. A kernel changelog that names one CVE in this table does not prove the other four are present.

No public proof of concept was found for these five records. Do not send packets to test them.

## Remediation

Install a distribution kernel that names the CVE and reboot into it. Installing the package does not fix a running host. Do not copy an upstream commit into a production kernel.

| Distribution | Status checked 2026-12-19 | What to install |
|---|---|---|
| Debian | forky and sid `linux` 7.3.9-1 are fixed for all five. bookworm security 6.1.195-1 and trixie security 6.12.122-1 are fixed for CVE-2026-146045 and CVE-2026-146174, and trixie security is still vulnerable for CVE-2026-145952, CVE-2026-145989, and CVE-2026-146029. Debian marks bookworm not affected by CVE-2026-146045 and CVE-2026-145989, which the CNA says are present from 6.17 and 6.10. bookworm security 6.1.195-1 is still vulnerable for CVE-2026-145952 and CVE-2026-146029. | forky and sid: 7.3.9-1, then reboot. trixie: 6.12.122-1 covers two of the five. |
| Ubuntu | Not opened. | Unknown. |
| Red Hat | No erratum for any of the five. CVE-2026-146045: RHEL 10 Affected, scored 7.5. CVE-2026-146174: RHEL 9 and 10 Affected, scored 8.2. CVE-2026-145989: RHEL 10 Affected, scored 7.1. CVE-2026-145952 and CVE-2026-146029 are Fix deferred, scored 5.9 and 5.3. | No package. Not affected on one record does not clear the set. |
| SUSE | Not opened. | Unknown. |
| Amazon Linux | Not opened. | Unknown. |

## Verification

- After reboot, `uname -r` matches the build named in the advisory for the CVE you patched.
- A trixie host on 6.12.122-1 is fixed for the NVMe and USB/IP rows and not for the flexfiles, SMB, or IPsec rows.
- Do not use a proof of concept as the check.

## Compromise response

No compromise indicators were published for these five records. A kernel oops in `nvme_init_identify`, `vhci_recv_ret_submit`, or the flexfiles layout encode is a reason to keep the crash dump, not proof of an attack. Rebooting into a fixed kernel does not remove persistence.

## Sources

- kernel.org CNA records, published 2026-12-16: [CVE-2026-146045](https://www.cve.org/CVERecord?id=CVE-2026-146045), [CVE-2026-146174](https://www.cve.org/CVERecord?id=CVE-2026-146174), [CVE-2026-145952](https://www.cve.org/CVERecord?id=CVE-2026-145952), [CVE-2026-145989](https://www.cve.org/CVERecord?id=CVE-2026-145989), [CVE-2026-146029](https://www.cve.org/CVERecord?id=CVE-2026-146029). Scores, prerequisites, and unaffected version lines are taken from those records.
- Debian security tracker, read 2026-12-19, for all five.
- Red Hat security-data API, read 2026-12-19, for all five. No erratum on any of them.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.18, checked 2026-12-19.
