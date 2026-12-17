# Claris FileMaker Server: XML Web Publishing authorization bypass

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-86934](https://www.cve.org/CVERecord?id=CVE-2026-86934) is an authorization bypass in FileMaker Server's Web Publishing Engine. A request containing an extended-privilege header can access the XML Web Publishing interface even when Custom Web Publishing with XML is disabled. Claris fixed it in **FileMaker Server 26.0.3**. Claris did not publish a CVSS score; CISA's ADP record rates it **CVSS 3.1 9.1 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N`). [Claris advisory][claris] [CVE record][cve]

**CISA KEV:** [CVE-2026-86934](https://www.cve.org/CVERecord?id=CVE-2026-86934) Listed — added 2026-12-16, federal due date 2026-12-19. CISA marks forensic triage as required and ransomware campaign use as unknown. The due date applies to U.S. federal civilian agencies and is an urgency signal for other organizations. [What KEV means](../black-october-2026.md#what-cisa-kev-means). [KEV feed][kev]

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
| Public advisory and fix | 2026-09-23; time/TZ unknown | Claris says the issue is fully addressed in FileMaker Server 26.0.3. The Apple CNA record was published the same date. [Claris][claris] [CVE][cve] |
| CISA KEV addition | 2026-12-16; time/TZ unknown | CISA lists known exploitation; this is not the date exploitation began. Federal due date: 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory every FileMaker Server installation and record its exact running version, including standby or disaster-recovery servers. Treat versions before 26.0.3 as affected; the CNA record does not establish that an unlisted version is safe.
2. Identify deployments that expose Web Publishing Engine services or permit access to them across untrusted networks. Record whether Custom Web Publishing with XML is configured as disabled; that setting alone is not a control for an unpatched server.
3. Preserve and review available FileMaker Server, Web Publishing Engine, reverse-proxy and network logs for unexpected XML Web Publishing interface access, unusual web-publishing requests, account activity, exports, or configuration changes. Claris has not published CVE-specific indicators or an exploit signature in the advisory.

Missing logs or indicators do not establish that the server was not exploited. CISA's KEV listing establishes known exploitation, not the source, time, or scope of activity at a particular deployment.

## Remediation

Update every affected FileMaker Server to **26.0.3 or later** using Claris's supported installation process. Preserve a tested backup and recovery plan, schedule any required service interruption, and do not treat a downloaded installer as proof that the running server has changed.

Until the update is complete, restrict Web Publishing Engine access and any reverse-proxy path to trusted networks and users where this is operationally feasible. Confirm that XML Web Publishing is disabled where it is not needed, but do not rely on that setting as a substitute for the update: bypassing that disabled setting is the reported vulnerability. Federal agencies must follow CISA's required action and forensic-triage guidance. [Claris][claris] [KEV feed][kev]

## Verification

After the supported update and any required restart, verify that every active and standby server reports 26.0.3 or later. Confirm normal authorized database and web-publishing workflows, intended access restrictions, and the required XML Web Publishing configuration without sending malformed or exploit-style requests. Functional success does not prove that prior access did not occur.

## Compromise response

Treat exposed, affected systems as potentially compromised. Preserve relevant FileMaker, Web Publishing Engine, proxy, identity, and network evidence before disruptive changes where feasible. Review database access, exports, accounts, privilege changes, credentials, and connected systems for unauthorized activity. If compromise is suspected, contain the server as appropriate, investigate from known-good systems, recover or rebuild affected components, and rotate credentials and secrets that could have been exposed. Patching removes this path but does not remove an intruder or prove prior activity did not occur.

## Sources

- [Claris advisory 000049217][claris] — vendor description and FileMaker Server 26.0.3 fix; accessed 2026-12-17.
- [CVE-2026-86934 CNA and CISA ADP record][cve] — affected range, publication date, CISA ADP CVSS 3.1 9.1, and CISA enrichment; accessed 2026-12-17.
- [CISA KEV JSON feed][kev] — catalog `2026.12.16`, checked 2026-12-17; listing, due date, required action, forensic-triage, and ransomware fields.

[claris]: https://support.claris.com/s/article/Authorization-Bypass-in-FileMaker-Server-CVE-2026-86934?language=en_US
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-86934
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
