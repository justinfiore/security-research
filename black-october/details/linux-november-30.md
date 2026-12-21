# Linux kernel: November 30 Critical fixes

**Last updated:** 2026-12-21 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-fifteen-critical-fixes-from-november-30) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

kernel.org published fifteen Linux kernel CVE records on 2026-11-30 and scored each one CVSS 3.1 Critical, 9.1 or 9.8. NVD has not added a score of its own. Four are reachable from the network on a service that is not on by default: RDS, an NVMe target that requires authentication, an NVMe-oF/RDMA target, and conntrack's IPv6 fragment reassembly. Three more need an RNBD device server. The rest need a Ceph or NILFS2 mount, a DLM cluster, or a block queue being set up. None of the records reports exploitation in the wild. This is not the [November 20 set](linux-november-20.md) and not [NFS2ROOT](linux-nfs2root.md).

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). None of the fifteen is in the catalog. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| [CVE-2026-100051](https://www.cve.org/CVERecord?id=CVE-2026-100051) | 9.8 | An RDS peer sends handshake extension headers. A connection that is not multipath walks past its one path slot. Present since 4.10. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.118, 6.18.64, 7.3.4, and 7.4-rc1. |
| [CVE-2026-100100](https://www.cve.org/CVERecord?id=CVE-2026-100100) | 9.8 | An NVMe target is configured to require DH-HMAC-CHAP. A peer sets a property and reads a namespace before that handshake. Present since 6.16. A target with no authentication key is unchanged. | 6.18.63, 7.3.4, and 7.4-rc1. No 6.12 tag. |
| [CVE-2026-99858](https://www.cve.org/CVERecord?id=CVE-2026-99858) | 9.8 | An NVMe-oF/RDMA peer sends an in-capsule SGL offset near 2^64. The CNA says the expected result is a fault of the target. Present since 4.19. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.118, 6.18.64, 7.3.4, and 7.4-rc1. |
| [CVE-2026-138816](https://www.cve.org/CVERecord?id=CVE-2026-138816) | 9.8 | An NVMe/RDMA controller names an rkey it was not given. The client then completes the request while the old rkey still maps the pages. Present since 4.15. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, 7.3.4, and 7.4-rc1. |
| [CVE-2026-139112](https://www.cve.org/CVERecord?id=CVE-2026-139112) | 9.8 | A host that can open a device on an RNBD server sends I/O for an ID that is not finished opening. Present since 5.8. | 5.15.226, 6.1.193, 6.6.163, 6.12.119, 6.18.65, 7.3.6, and 7.4-rc1. No 5.10 tag. |
| [CVE-2026-139113](https://www.cve.org/CVERecord?id=CVE-2026-139113) | 9.8 | That same host sends two CLOSE messages for one ID. Present since 5.8. | 6.1.193, 6.6.163, 6.12.119, 6.18.65, 7.3.6, and 7.4-rc1. No 5.10 or 5.15 tag. |
| [CVE-2026-139115](https://www.cve.org/CVERecord?id=CVE-2026-139115) | 9.8 | A client opens a device while its last mapping goes away. Present since 5.8. | Same floors as CVE-2026-139112. |
| [CVE-2026-139120](https://www.cve.org/CVERecord?id=CVE-2026-139120) | 9.8 | A block multiqueue set changes while a new queue is being set up. The CNA names an NVMe reset during a namespace scan. Present since 4.6. | 6.18.65, 7.3.6, and 7.4-rc1. No 6.12 tag. |
| [CVE-2026-139121](https://www.cve.org/CVERecord?id=CVE-2026-139121) | 9.8 | A queue leaves a multiqueue set while that set is changing its hardware queues. Present from 5.13, and on the 4.14 through 5.12 stable points the record lists. | 6.6.163, 6.12.119, 6.18.65, 7.3.6, and 7.4-rc1. |
| [CVE-2026-139768](https://www.cve.org/CVERecord?id=CVE-2026-139768) | 9.8 | A DLM caller passes a negative name length. The record gives no version floor. | 6.12.119, 6.18.65, 7.3.6, and 7.4-rc1. |
| [CVE-2026-99894](https://www.cve.org/CVERecord?id=CVE-2026-99894) | 9.8 | A Ceph client decodes a CRUSH map whose choose-argument weights are not initialized. Present since 4.13. The record does not say what the uninitialized weights let an attacker do. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.119, 6.18.65, 7.3.4, and 7.4-rc1. |
| [CVE-2026-99895](https://www.cve.org/CVERecord?id=CVE-2026-99895) | 9.1 | A Ceph monitor sends an OSDMap with a repeated CRUSH bucket. The client reads before the weight array. Present since 4.13. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, 7.3.4, and 7.4-rc1. |
| [CVE-2026-99891](https://www.cve.org/CVERecord?id=CVE-2026-99891) | 9.1 | A 32-bit Ceph client decodes an MDS map whose name length wraps the parser. Present since 2.6.34. The record's test was on i386. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, 7.3.4, and 7.4-rc1. |
| [CVE-2026-139281](https://www.cve.org/CVERecord?id=CVE-2026-139281) | 9.1 | A host reassembles an IPv6 fragment whose extension headers put the next-header field past byte 255. Conntrack can then record a different port than the one that receives the packet. Present since 2.6.15. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.119, 6.18.65, 7.3.6, and 7.4-rc1. |
| [CVE-2026-138871](https://www.cve.org/CVERecord?id=CVE-2026-138871) | 9.1 | A local user seeks to an arbitrary offset in a NILFS2 directory and reads past the page. Present since 2.6.30. | 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.117, 6.18.63, 7.3.4, and 7.4-rc1. |

Red Hat's security-data API returns all fifteen. The four scores already recorded are unchanged: CVE-2026-100051 is 7.5 with RHEL 6 through 10 Not affected, CVE-2026-100100 is 8.8 with RHEL 9 and 10 Affected, CVE-2026-99858 is 7.5 with RHEL 7 through 10 Affected, and CVE-2026-138816 is 8.1 with RHEL 7 through 10 Affected. Those are Red Hat's scores. They do not replace the CNA score.

Of the eleven the earlier read could not open, Red Hat scores two more Critical: CVE-2026-139281 is 9.1 on RHEL 6 through 10, and CVE-2026-139120 is 9.8 on RHEL 7 through 10, with RHEL 6 Not affected. Red Hat has now published the listed kernel advisories for those two CVEs; they establish coverage only for their named product streams. CVE-2026-99895 is Important, 7.5, on RHEL 7 through 10. Red Hat marks CVE-2026-139112, CVE-2026-139113, CVE-2026-139115, and CVE-2026-138871 Not affected on RHEL 6 through 10. CVE-2026-139768, CVE-2026-99894, CVE-2026-139121, and CVE-2026-99891 are Fix deferred on the lines Red Hat still supports. Not affected on one record does not clear the set.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| **Records published** | **2026-11-30 13:17–13:37 UTC** | kernel.org CNA. Fifteen records. |
| Upstream stable tags | The CNA unaffected lines name 6.12.117 through 6.12.119, 6.18.63 through 6.18.65, and 7.3.4 or 7.3.6 | kernel.org released 6.12.119, 6.18.65, and 7.3.6 on 2026-11-23. A tag is not a distribution package. |
| Debian security kernel | Tracker read 2026-12-01 | forky and sid `linux` 7.3.6-1 are fixed for all fifteen. trixie security 6.12.118-1 is fixed for six and vulnerable for nine. bookworm security 6.1.192-3 is vulnerable except for CVE-2026-100100, which Debian marks not affected. |
| Rocky Linux advisory | 2026-12-07 | Rocky Linux 10 [RLSA-2026:109164](https://errata.rockylinux.org/RLSA-2026:109164) fixes CVE-2026-139281 in `kernel-6.12.0-264.24.1.el10_3`. |
| Red Hat advisories | 2026-12-12 | [RHSA-2026:113827](https://access.redhat.com/errata/RHSA-2026:113827) fixes CVE-2026-139120 for RHEL 9.2, and [RHSA-2026:113830](https://access.redhat.com/errata/RHSA-2026:113830) fixes it for RHEL 9.6 EUS. |
| **Last updated** | **2026-12-21 (America/New_York)** | Added the verified Red Hat and Rocky Linux packages below. This sweep does not establish full distribution coverage for the fifteen-CVE set. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. Match that build to a vendor advisory that names the CVE. The upstream floors above are not a verdict for a distribution kernel.
3. Decide which rows can fire. Missing one service does not clear the others:
   - `lsmod` showing `rds` or `rds_tcp`, or a listener on UDP or TCP 16385, is the path for CVE-2026-100051.
   - An `nvmet` configfs target with a DH-HMAC-CHAP key is the path for CVE-2026-100100. A target with no key is outside it.
   - An NVMe-oF/RDMA target (`nvmet-rdma`) is the path for CVE-2026-99858. An NVMe/RDMA client is the path for CVE-2026-138816.
   - `lsmod` showing `rnbd_server` is the path for the three RNBD rows.
   - A Ceph client (`ceph` or `rbd` mounts) is the path for CVE-2026-99894, CVE-2026-99895, and, on a 32-bit kernel, CVE-2026-99891.
   - Conntrack on a host that forwards or filters IPv6 is the path for CVE-2026-139281. A NILFS2 mount is the path for CVE-2026-138871. A DLM cluster (`dlm_controld`) is the path for CVE-2026-139768.
4. A kernel changelog that names one CVE in this table does not prove the other fourteen are present.

The CNA describes a localhost reproducer for CVE-2026-100100 and a page fault on a test i386 client for CVE-2026-99891. Do not run either against a target you do not own.

## Remediation

Install a distribution kernel that names the CVE and reboot into it. Installing the package does not fix a running host. Do not copy an upstream commit into a production kernel.

| Distribution | Status | What to install |
|---|---|---|
| Debian | forky and sid `linux` 7.3.6-1 are fixed for all fifteen. trixie security 6.12.118-1 is fixed for CVE-2026-100051, CVE-2026-99858, CVE-2026-138816, CVE-2026-99895, CVE-2026-99891, and CVE-2026-138871. It is vulnerable for CVE-2026-139112, CVE-2026-139113, CVE-2026-139115, CVE-2026-139120, CVE-2026-139121, CVE-2026-139768, CVE-2026-99894, and CVE-2026-139281. trixie 6.12.117-1 is already fixed for CVE-2026-138816, CVE-2026-99895, CVE-2026-99891, and CVE-2026-138871. bookworm and bookworm security 6.1.192-3 are vulnerable for the rows bookworm contains. Debian marks bookworm and trixie not affected by CVE-2026-100100, which the CNA says is present from 6.16. | forky and sid: 7.3.6-1, then reboot. trixie: 6.12.118-1 covers six of the fifteen. bookworm: no security kernel yet. |
| Ubuntu | The page for CVE-2026-139281, updated 2026-12-01, rates the priority Medium and marks 14.04 through 26.10 Needs evaluation. Needs evaluation is not a released package and not "not affected." The other fourteen were not each opened. | No package found for CVE-2026-139281. |
| Red Hat | The verified sweep found fixes for two CVEs: CVE-2026-139120: RHEL 8.4 AUS/EUS Long-Life `kernel-4.18.0-305.224.1.el8_4` ([RHSA-2026:112703](https://access.redhat.com/errata/RHSA-2026:112703)); RHEL 9.2 `kernel-5.14.0-284.210.1.el9_2` ([RHSA-2026:113827](https://access.redhat.com/errata/RHSA-2026:113827), 2026-12-12); RHEL 9.4 E4S `kernel-5.14.0-427.168.1.el9_4` ([RHSA-2026:111509](https://access.redhat.com/errata/RHSA-2026:111509)); and RHEL 9.6 EUS `kernel-5.14.0-570.165.1.el9_6` ([RHSA-2026:113830](https://access.redhat.com/errata/RHSA-2026:113830), 2026-12-12). CVE-2026-139281: RHEL 8 `kernel-4.18.0-553.193.1.el8_10` ([RHSA-2026:107608](https://access.redhat.com/errata/RHSA-2026:107608)), RHEL 9 `kernel-5.14.0-741.31.1.el9_9` ([RHSA-2026:109533](https://access.redhat.com/errata/RHSA-2026:109533)), and RHEL 10 `kernel-6.12.0-264.24.1.el10_3` ([RHSA-2026:109164](https://access.redhat.com/errata/RHSA-2026:109164)). The sweep did not re-verify erratum coverage for the other thirteen CVEs or every RHEL stream. | For a named product stream, install the listed kernel and reboot. Do not treat either advisory as coverage for another CVE, minor stream, or kernel flavor. |
| Rocky Linux | Rocky Linux 10 [RLSA-2026:109164](https://errata.rockylinux.org/RLSA-2026:109164), published 2026-12-07, fixes CVE-2026-139281 in `kernel-6.12.0-264.24.1.el10_3`. | Install the listed Rocky Linux 10 kernel and reboot. This advisory does not establish coverage for the other fourteen CVEs. |
| SUSE | CVE-2026-100051 and CVE-2026-138816 now have pages, both Pending: SLES 15 SP7, 16.0, and 16.1 `kernel-default` are Affected, with no fixed package. CVE-2026-100100 is Resolved because every listed product is Not affected. The pages for CVE-2026-99858, CVE-2026-139112, and CVE-2026-139281 now exist, created 2026-12-02, and are Pending with no package. | No released package. |
| Amazon Linux | The new pages list Pending Fix for several packages, including the Amazon Linux 2 `kernel` on CVE-2026-139281, and name no ALAS. | No package. |

## Verification

- After reboot, `uname -r` matches the build named in the advisory for the CVE you patched.
- The service you use still passes the checks you already run. Do not use a proof of concept as the check.
- A trixie host on 6.12.118-1 is fixed for six of these and not for the RNBD rows, CVE-2026-139281, CVE-2026-139768, CVE-2026-99894, or the two blk-mq rows.

## Compromise response

No compromise indicators were published for these fifteen records. A kernel oops that names `rds_conn_path_connect_if_down`, `nvmet_rdma_map_sgl_inline`, or `ceph_mdsmap_decode` is a reason to keep the crash dump, not proof of an attack. Rebooting into a fixed kernel does not remove persistence.

## Sources

- kernel.org CNA records, published 2026-11-30: [CVE-2026-100051](https://www.cve.org/CVERecord?id=CVE-2026-100051), [CVE-2026-100100](https://www.cve.org/CVERecord?id=CVE-2026-100100), [CVE-2026-99858](https://www.cve.org/CVERecord?id=CVE-2026-99858), [CVE-2026-138816](https://www.cve.org/CVERecord?id=CVE-2026-138816), [CVE-2026-139112](https://www.cve.org/CVERecord?id=CVE-2026-139112), [CVE-2026-139113](https://www.cve.org/CVERecord?id=CVE-2026-139113), [CVE-2026-139115](https://www.cve.org/CVERecord?id=CVE-2026-139115), [CVE-2026-139120](https://www.cve.org/CVERecord?id=CVE-2026-139120), [CVE-2026-139121](https://www.cve.org/CVERecord?id=CVE-2026-139121), [CVE-2026-139768](https://www.cve.org/CVERecord?id=CVE-2026-139768), [CVE-2026-99894](https://www.cve.org/CVERecord?id=CVE-2026-99894), [CVE-2026-99895](https://www.cve.org/CVERecord?id=CVE-2026-99895), [CVE-2026-99891](https://www.cve.org/CVERecord?id=CVE-2026-99891), [CVE-2026-139281](https://www.cve.org/CVERecord?id=CVE-2026-139281), [CVE-2026-138871](https://www.cve.org/CVERecord?id=CVE-2026-138871). Scores, prerequisites, and unaffected version lines are taken from those records.
- Debian security tracker, read 2026-12-01, for each of the fifteen.
- [Ubuntu CVE-2026-139281](https://ubuntu.com/security/CVE-2026-139281), page updated 2026-12-01.
- Red Hat security-data API and CVE pages, read 2026-12-21: [CVE-2026-139120](https://access.redhat.com/security/cve/CVE-2026-139120) and [CVE-2026-139281](https://access.redhat.com/security/cve/CVE-2026-139281). The verified affected-release entries are [RHSA-2026:112703](https://access.redhat.com/errata/RHSA-2026:112703), [RHSA-2026:111509](https://access.redhat.com/errata/RHSA-2026:111509), [RHSA-2026:113827](https://access.redhat.com/errata/RHSA-2026:113827), [RHSA-2026:113830](https://access.redhat.com/errata/RHSA-2026:113830), [RHSA-2026:107608](https://access.redhat.com/errata/RHSA-2026:107608), [RHSA-2026:109533](https://access.redhat.com/errata/RHSA-2026:109533), and [RHSA-2026:109164](https://access.redhat.com/errata/RHSA-2026:109164). RHSA-2026:113827 applies to RHEL 9.2, not RHEL 10. The sweep is limited to the named CVEs and product streams.
- [Rocky Linux RLSA-2026:109164](https://errata.rockylinux.org/RLSA-2026:109164), read 2026-12-21. The 2026-12-07 Rocky Linux 10 advisory lists CVE-2026-139281 and `kernel-6.12.0-264.24.1.el10_3`.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.11.30, checked 2026-12-01.
