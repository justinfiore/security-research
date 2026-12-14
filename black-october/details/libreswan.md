# Libreswan: an empty certificate crashes the VPN daemon

**Last updated:** 2026-12-15 (America/New_York)

[Main Libreswan summary](../black-october-2026.md#libreswan-an-empty-certificate-crashes-the-vpn-daemon) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Libreswan is an IKE implementation used to build IPsec VPNs. [CVE-2026-110339](https://www.cve.org/CVERecord?id=CVE-2026-110339) crashes the `pluto` daemon. The Libreswan Project is the CNA and rates it **CVSS 3.1 7.5 High**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`. The project's own advisory calls the same flaw **Medium**. NVD has not scored it.

A CERT payload whose PKCS#7 content is an empty certificate list is not caught by the emptiness check, and `pluto` dereferences NULL, crashes, and restarts. Repeating it is a denial of service. The advisory says remote code execution is not possible and that no authentication is required. There is no workaround.

The CNA says **3.24 through 5.4.1** are affected and **5.4.2** is not. The advisory also says 3.0 through 3.23 are not vulnerable. The project was notified on October 6, gave distributors advance notice on November 10, and published the advisory and **5.4.2** on November 16. The tarball `libreswan-5.4.2.tar.gz` is dated 16-Nov-2026 17:39 on the download index. The same release fixes [CVE-2026-115846](https://www.cve.org/CVERecord?id=CVE-2026-115846), which the CNA scores CVSS 3.1 3.7 Low: an IKEv2 peer can skip the `IKE_INTERMEDIATE` exchange and drop a configured post-quantum algorithm. It is not the reason for this entry. [RHSA-2026:104955][rhsa], issued 2026-11-30, fixes both CVEs on RHEL 10 in `libreswan-5.4.2-1.el10_3`. [ELSA-2026-111605][oracle], issued 2026-12-10, fixes CVE-2026-110339 on Oracle Linux 9 in `libreswan-4.15-12.0.1.el9_9` for aarch64 and x86_64. [RLSA-2026:111605][rlsa], published 2026-12-10, fixes Rocky Linux 9 in `libreswan-4.15-12.el9_9`.

**CISA KEV:** Not listed (catalog 2026.12.10, checked 2026-12-11) for either CVE. The project does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Distribution tracking](#distribution-tracking)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Vendor notified | 2026-10-06; time/TZ unknown | The advisory writes the date as 06-10-2026. [Advisory][adv] |
| Advance notice | 2026-11-10; time/TZ unknown | Given to supported customers and distributions. Written 10-11-2026. |
| **Public announcement** | **2026-11-16; time unknown** | Advisory and libreswan 5.4.2. The CVE record's published time is 2026-11-16; the clock time was not copied from the record page. |
| Tarball posted | 2026-11-16 17:39; TZ unknown | `libreswan-5.4.2.tar.gz` on the download index. The directory listing does not name the timezone. |
| RHEL 10 advisory issued | 2026-11-30; time/TZ unknown | [RHSA-2026:104955][rhsa] fixes both CVEs in `libreswan-5.4.2-1.el10_3`. |
| Oracle Linux 9 advisory issued | 2026-12-10; time/TZ unknown | [ELSA-2026-111605][oracle] fixes CVE-2026-110339 in `libreswan-4.15-12.0.1.el9_9` for aarch64 and x86_64. |
| Rocky Linux 9 advisory published | 2026-12-10; time/TZ unknown | [RLSA-2026:111605][rlsa] fixes CVE-2026-110339 in `libreswan-4.15-12.el9_9`. |
| **Last updated** | **2026-12-15 (America/New_York)** | Oracle Linux 9 and Rocky Linux 9 packages confirmed; Ubuntu supported releases remain unresolved. |

## Distribution tracking

Status checked 2026-12-15. Oracle Linux 9 is fixed: [ELSA-2026-111605][oracle] supplies `libreswan-4.15-12.0.1.el9_9` for aarch64 and x86_64 through the respective AppStream channels, and explicitly lists CVE-2026-110339. This is a vendor backport: the Oracle package's upstream-looking 4.15 version does not make it vulnerable. Rocky Linux 9 is also fixed: [RLSA-2026:111605][rlsa] supplies `libreswan-4.15-12.el9_9` and names CVE-2026-110339; it is the same kind of vendor backport. Each advisory establishes status only for its listed packages; do not infer the same status for RHEL 9, other rebuilds, or other releases.

## Detection

Run `ipsec --version`. A line that reports 3.24 through 5.4.1 is inside the advisory. 5.4.2 or later is the fix. On RHEL 10, `rpm -q libreswan` should report `libreswan-5.4.2-1.el10_3` or later. On Oracle Linux 9, it should report `libreswan-4.15-12.0.1.el9_9` or later from [ELSA-2026-111605][oracle]; compare that vendor build rather than its upstream-looking 4.15 version. On Rocky Linux 9, it should report `libreswan-4.15-12.el9_9` or later from [RLSA-2026:111605][rlsa]. A host that does not run Libreswan is outside this entry. Debian's tracker, read 2026-11-21, still lists bookworm `4.10-2+deb12u1`, trixie `5.2-2.2`, and sid `5.2-2.5` as vulnerable. Ubuntu's page, last updated 2026-11-18, says Needs evaluation on every listed release, including current 26.10 and supported LTS releases 26.04, 24.04, and 22.04. The cross-distribution status remains **awaiting-distros** until Ubuntu publishes a CVE-specific disposition and package. A package that does not name this CVE is not the fix.

## Remediation

1. Upgrade to **libreswan 5.4.2 or later** and restart `pluto`. The advisory says there is no workaround. On RHEL 10, install `libreswan-5.4.2-1.el10_3` or a later vendor build from [RHSA-2026:104955][rhsa].
2. On Oracle Linux 9, install `libreswan-4.15-12.0.1.el9_9` or later from [ELSA-2026-111605][oracle], then restart `pluto`. The erratum covers aarch64 and x86_64. Do not reject this fixed vendor backport because its 4.15 version is below the upstream 5.4.2 release.
3. On Rocky Linux 9, install `libreswan-4.15-12.el9_9` or later from [RLSA-2026:111605][rlsa], then restart `pluto`. It is also a fixed vendor backport.
4. Ubuntu has no fixed package yet. Keep the cross-distribution status **awaiting-distros**: Ubuntu lists every supported release as Needs evaluation, so a distribution install of 5.2 or 4.10 is still inside the flaw until the package changelog names CVE-2026-110339.
5. If you cannot upgrade, apply the patch from the project's [patch directory](https://libreswan.org/security/CVE-2026-110339/) and restart. The patch file is dated 16-Nov-2026 18:06.

## Verification

- `ipsec --version` reports 5.4.2 or later, and the running daemon was restarted after the install. On RHEL 10, `rpm -q libreswan` reports `libreswan-5.4.2-1.el10_3` or later. On Oracle Linux 9, it reports `libreswan-4.15-12.0.1.el9_9` or later from [ELSA-2026-111605][oracle]. On Rocky Linux 9, it reports `libreswan-4.15-12.el9_9` or later from [RLSA-2026:111605][rlsa].
- Do not send a crafted CERT payload to confirm the crash.

## Compromise response

The project publishes no indicator and does not report exploitation. The flaw crashes the daemon; it does not run code. A restart loop in `pluto` before the upgrade is a lead, not proof.

## Sources

- [CVE-2026-110339](https://www.cve.org/CVERecord?id=CVE-2026-110339) — Libreswan Project, published 2026-11-16. CVSS 3.1 7.5. Affected 3.24 through 5.4.1. Unaffected at 5.4.2.
- [Libreswan advisory][adv] — release date Monday, Nov 16, 2026. Severity Medium. No workaround. Notified 06-10-2026, advance notice 10-11-2026.
- [CHANGES](https://download.libreswan.org/CHANGES) — v5.4.2 (Nov 16, 2026) names both CVEs.
- [Download index](https://download.libreswan.org/) — `libreswan-5.4.2.tar.gz`, 16-Nov-2026 17:39.
- [CVE-2026-115846](https://www.cve.org/CVERecord?id=CVE-2026-115846) — same release. CVSS 3.1 3.7 Low. Affected 5.4, unaffected at 5.4.2.
- [RHSA-2026:104955][rhsa] — issued 2026-11-30 for RHEL 10; `libreswan-5.4.2-1.el10_3` fixes both CVEs.
- [ELSA-2026-111605][oracle] — issued 2026-12-10 for Oracle Linux 9; `libreswan-4.15-12.0.1.el9_9` fixes CVE-2026-110339 on aarch64 and x86_64.
- [RLSA-2026:111605][rlsa] — published 2026-12-10 for Rocky Linux 9; `libreswan-4.15-12.el9_9` fixes CVE-2026-110339.
- [Ubuntu CVE tracker][ubuntu] — last updated 2026-11-18; every listed release, including supported 26.10, 26.04 LTS, 24.04 LTS, and 22.04 LTS, is Needs evaluation.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.10, released 2026-12-10T20:48:33.5411Z, checked 2026-12-11. Neither CVE is listed.

[adv]: https://libreswan.org/security/CVE-2026-110339/CVE-2026-110339.txt
[rhsa]: https://access.redhat.com/errata/RHSA-2026:104955
[oracle]: https://linux.oracle.com/errata/ELSA-2026-111605.html
[rlsa]: https://errata.rockylinux.org/RLSA-2026:111605
[ubuntu]: https://ubuntu.com/security/CVE-2026-110339
