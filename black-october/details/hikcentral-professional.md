# HikCentral Professional: access control, command injection, and local privilege escalation flaws

**Last updated:** 2026-12-14 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[Hikvision advisory HSRC-202612-01][advisory] identifies three Critical vulnerabilities and one Medium vulnerability in affected HikCentral Professional versions V2.0 through V3.1.1. [CVE-2026-57592](https://www.cve.org/CVERecord?id=CVE-2026-57592) is an unauthenticated access-control flaw that can grant application administrator permission. [CVE-2026-57593](https://www.cve.org/CVERecord?id=CVE-2026-57593) is an unauthenticated command injection in the backup function. [CVE-2026-57591](https://www.cve.org/CVERecord?id=CVE-2026-57591) is command injection in ISAPI that requires valid credentials with high privileges. [CVE-2026-57594](https://www.cve.org/CVERecord?id=CVE-2026-57594) is a local privilege-escalation flaw: an attacker who logs into the server with administrator privileges could obtain SYSTEM privileges through file hijacking. The advisory does not name a fixed build number, but Hikvision's V3.1.1 download page supplies a **Security patch for V3.1.1** that explicitly fixes all four CVEs. Install that package on V3.1.1; obtain the appropriate patch for other installed releases from Hikvision or regional technical support.

| CVE | Vendor CVSS 3.1 | Affected versions | Condition and impact |
|---|---|---|---|
| [CVE-2026-57591](https://www.cve.org/CVERecord?id=CVE-2026-57591) | **Critical 9.1**, `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:H/A:H` | V2.0–V3.1.1 | Insufficient validation in the ISAPI protocol allows an attacker with valid credentials to send malicious commands and achieve arbitrary command execution. |
| [CVE-2026-57592](https://www.cve.org/CVERecord?id=CVE-2026-57592) | **Critical 9.1**, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N` | V2.6.0–V3.1.1 | An unauthenticated user can access unauthorized resources and obtain HikCentral administrator permission. |
| [CVE-2026-57593](https://www.cve.org/CVERecord?id=CVE-2026-57593) | **Critical 9.0**, `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H` | V2.3.0–V3.1.1 | Insufficient validation in the backup function allows an attacker to send malicious commands and achieve arbitrary command execution. |
| [CVE-2026-57594](https://www.cve.org/CVERecord?id=CVE-2026-57594) | **Medium 6.4**, `CVSS:3.1/AV:L/AC:H/PR:H/UI:N/S:U/C:H/I:H/A:H` | V2.0–V3.1.1 | An attacker who logs into the server with administrator privileges could obtain SYSTEM privileges through file hijacking. |

**CISA KEV:** None of these four CVEs is listed in the CISA catalog (catalog 2026.12.10, checked 2026-12-11). Hikvision's advisory does not make an exploitation claim or provide compromise indicators. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Public advisory | 2026-12-09; time/TZ unknown | Hikvision published HSRC-202612-01. |
| CVE publication | 2026-12-11; time/TZ unknown | The Hikvision CNA records for all four vulnerabilities are published. |
| V3.1.1 security-patch listing checked | 2026-12-14; time/TZ unknown | Hikvision's V3.1.1 download page lists a **Security patch for V3.1.1** whose description says it fixes CVE-2026-57591, CVE-2026-57592, CVE-2026-57593, and CVE-2026-57594. |

## Detection

1. Inventory every server running HikCentral Professional, including systems managed by physical-security teams. Record the installed and running version, reachable management and ISAPI paths, administrator accounts, backup jobs, and network exposure. The affected ranges are inclusive; a V3.1.1 deployment is in scope for all four issues.
2. Prioritize systems reachable from the Internet or untrusted networks. CVE-2026-57592 and CVE-2026-57593 require no authentication. Do not assume that a deployment is safe solely because it is not Internet-facing: access from a compromised trusted network can still matter.
3. Assess local server-administrator access separately: CVE-2026-57594 requires an attacker to log into the server with administrator privileges. The advisory identifies file hijacking but does not identify affected files or provide compromise indicators.
4. Preserve and review available HikCentral audit logs, web/proxy logs, Windows event logs, endpoint telemetry, and network records. Investigate unexpected HikCentral administrator accounts or role changes, unusual backup requests, unexpected ISAPI activity, or command interpreters and other anomalous child processes from the HikCentral service context. These are triage leads, not CVE-specific indicators.
5. The vendor does not publish an exploit signature, IOC list, or validated detection query. Missing logs or no matching events cannot establish that a server is uncompromised. Do not send crafted requests to production systems.

## Remediation

1. For V3.1.1, obtain and install Hikvision's [**Security patch for V3.1.1**][v311-download], which explicitly lists CVE-2026-57591, CVE-2026-57592, CVE-2026-57593, and CVE-2026-57594 as fixed. For another installed release, obtain the appropriate patch from Hikvision's [official download page][download] or [regional technical support][support]. The advisory does **not** state a fixed version number; do not treat a newer-looking build as proof of remediation.
2. Patch all affected servers, prioritizing externally reachable and untrusted-network-reachable deployments because two vulnerabilities are unauthenticated. Coordinate the update with video surveillance and access-control owners, back up configuration and ensure a supported recovery plan before maintenance.
3. Until the patch is installed, restrict HikCentral management, ISAPI, and backup-related access to explicitly trusted administration networks and hosts. Remove direct Internet exposure, require secure remote access, and limit privileged application and server-administrator accounts. These are defense-in-depth measures, not vendor-confirmed fixes.
4. Restart services or servers as required by Hikvision's update procedure and verify the patched build is running. Do not roll back to an affected build; rollback restores exposure.

## Verification

- On every V3.1.1 server, retain the vendor confirmation that the installed **Security patch for V3.1.1** covers each of CVE-2026-57591, CVE-2026-57592, CVE-2026-57593, and CVE-2026-57594. For another release, retain confirmation that its installed patch covers all applicable CVEs. Confirm the installed and running version or patch level rather than only the downloaded installer.
- From authorized administration hosts, perform normal video-management, access-control, backup, and approved ISAPI workflows. Confirm access restrictions permit intended management paths and block untrusted paths without using exploit requests.
- Review services and audit forwarding after the maintenance window. A patch or successful functional test does not determine whether an earlier unauthorized account, command, or configuration change occurred.

## Compromise response

If suspicious activity is found, preserve relevant HikCentral, web/proxy, endpoint, Windows, and network evidence before changing it where feasible. Investigate application administrators, privileges, backup configuration and history, ISAPI activity, service child processes, persistence, and changes affecting video or physical-access operations. Contain affected hosts with the physical-security owner, recover systems and configurations from known-good sources, and rotate credentials or secrets that may have been exposed. Patching alone does not remove an attacker or reverse access-control changes.

## Sources

- [Hikvision Security Advisory HSRC-202612-01][advisory] — primary vendor source; published 2026-12-09; descriptions, CVSS vectors, affected ranges, and patch acquisition instructions.
- [HikCentral Professional V3.1.1 download page][v311-download] — primary vendor source, checked 2026-12-14; lists **Security patch for V3.1.1** and states that it fixes all four CVEs.
- Hikvision CNA records: [CVE-2026-57591](https://www.cve.org/CVERecord?id=CVE-2026-57591), [CVE-2026-57592](https://www.cve.org/CVERecord?id=CVE-2026-57592), [CVE-2026-57593](https://www.cve.org/CVERecord?id=CVE-2026-57593), and [CVE-2026-57594](https://www.cve.org/CVERecord?id=CVE-2026-57594) — affected products, descriptions, and CVSS data.
- [CISA KEV JSON feed][kev] — catalog 2026.12.10, checked 2026-12-11; none of the four CVEs listed.

[advisory]: https://www.hikvision.com/en/support/cybersecurity/security-advisory/security-vulnerabilities-in-hikcentral-professional-20261209/
[download]: https://www.hikvision.com/en/support/download/software/?filtergroup=VMS%20Type&filter=HikCentral%20Professional
[v311-download]: https://www.hikvision.com/en/support/download/software/hikcentral-professional-v3-1-1
[support]: https://www.hikvision.com/en/about-us/contact-us/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
