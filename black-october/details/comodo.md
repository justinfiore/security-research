# Comodo: the Kill Switch driver hands out any process

**Last updated:** 2026-12-01 (America/New_York)

[Main Comodo summary](../black-october-2026.md#comodo-the-kill-switch-driver-hands-out-any-process) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 VulnCheck published [CVE-2026-135485](https://www.cve.org/CVERecord?id=CVE-2026-135485). VulnCheck, the CNA, rates it **CVSS 4.0 8.5 High** and **CVSS 3.1 7.8 High**. The 4.0 vector is `CVSS:4.0/AV:L/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`. The 3.1 vector is `CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`. NVD has not scored it.

Comodo Internet Security through **13.0.0.8190**, with Cleaning Essentials or Kill Switch installed, loads `ccekrnl.sys` (shipped as `ccekrnl.dat`) before **13.0.1.8194**. The driver creates `\Device\CCEKrnl` with no security descriptor and exposes IOCTL `0x22e01f`, which calls `ZwOpenProcess` with a process ID and an access mask the caller supplies and returns the handle. A local user who is already logged in opens the device and gets a `PROCESS_ALL_ACCESS` handle to any process, including ones protected by Protected Process Light. The record says that handle can end any process, and can also reach SYSTEM, for example by spoofing a parent process. The fix is Comodo Internet Security **13.0.1.8194**. The same component shipped in Xcitium Client Security, and the record says it was removed from that product by 2026-11-05. The signed vulnerable driver can be loaded on other Windows hosts. Amey Pathak reported it.

Xcitium's own forum post, from 2026-09-28, says the Kill Switch feature, available through Comodo Cleaning Essentials and within CIS, is vulnerable, tells users not to use Kill Switch until a permanent fix exists, and says the updated installer removes Kill Switch and Cleaning Essentials from new downloads only. That post does not name the CVE, the IOCTL, or version 13.0.1.8194. The record does not report exploitation.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). The record does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Vendor notice | 2026-09-28 09:30; timezone not stated | Kill Switch is vulnerable. Do not use it. [Forum][forum] |
| Removed from Xcitium Client Security | by 2026-11-05; time unknown | The record's date. |
| **Public announcement** | **2026-12-01; time/TZ unknown** | CVE-2026-135485. CVSS 4.0 8.5, CVSS 3.1 7.8. Fixed in 13.0.1.8194. [Record][cve] |
| **Last updated** | **2026-12-01 (America/New_York)** | New item. |

## Detection

The product is Comodo Internet Security through **13.0.0.8190** with Cleaning Essentials or Kill Switch installed, or a Windows host that has loaded `ccekrnl.sys` before **13.0.1.8194**. A host that never installed those components is outside the record's range. Reading the installed version changes no state. A version you cannot read is unknown, not safe.

## Remediation

1. Update Comodo Internet Security to **13.0.1.8194 or later**. The record says that release ships `ccekrnl.sys` 13.0.1.8194.
2. Until then, do not use Kill Switch. Xcitium's September notice says the updated installer removes Kill Switch and Cleaning Essentials from new downloads, and that it does not change a version already installed. The same notice says a removal script would be provided for existing installs; this guide did not find that script linked from the notice.
3. Xcitium Client Security removed the component by 2026-11-05. A host that loaded the signed driver from somewhere else still needs the driver gone.
4. The update does not show whether a handle was already taken.

## Verification

- The installed Comodo Internet Security reports 13.0.1.8194 or later, and `ccekrnl.sys` is 13.0.1.8194.
- Do not send the IOCTL to test it.

## Compromise response

The record does not report exploitation. Updating does not show whether a process was already opened. Review security software that stopped unexpectedly, and accounts created locally that the owner cannot account for.

## Sources

- [CVE-2026-135485][cve] — published 2026-12-01. VulnCheck is the CNA. CVSS 4.0 8.5 and CVSS 3.1 7.8. Comodo Internet Security through 13.0.0.8190 with Cleaning Essentials or Kill Switch. Fixed in 13.0.1.8194. Credit Amey Pathak.
- [VulnCheck advisory](https://www.vulncheck.com/advisories/comodo-internet-security-ccekrnl-sys-privilege-escalation-via-ioctl-0x22e01f) — dated 2026-12-01. The same description and scores.
- [Xcitium forum notice][forum] — 2026-09-28 09:30. Kill Switch, through Comodo Cleaning Essentials and CIS, is vulnerable. Do not use it until a permanent fix. The updated installer removes the component from new downloads only. It does not name the CVE or 13.0.1.8194.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-135485
[forum]: https://forums.comodo.com/t/important-security-update-cis-kill-switch-and-cleaning-essentials/364775
