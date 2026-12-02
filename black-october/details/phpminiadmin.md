# phpMiniAdmin: a numeric password accepts a different string

**Last updated:** 2026-12-02 (America/New_York)

[Main phpMiniAdmin summary](../black-october-2026.md#phpminiadmin-a-numeric-password-accepts-a-different-string) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 INCIBE published [INCIBE-2026-966](https://www.incibe.es/en/incibe-cert/notices/aviso/authentication-bypass-osalabs-phpminiadmin). INCIBE is the CNA for [CVE-2026-129715](https://www.cve.org/CVERecord?id=CVE-2026-129715) and rates it **CVSS 4.0 9.5 Critical**. The vector is `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:N`. Attack requirements are Present. The record was published 2026-12-01 at 09:45 UTC. NVD has not scored it.

phpMiniAdmin compares the password it receives with the configured one using a comparison that is not strict. When PHP reads the configured password as a number, a different string that PHP treats as the same number logs in. The session reaches the administrative interface and can run SQL, or import and export data, within what the database account can do. **1.9.150108 through 1.9.240801** are affected, both ends included. A password that PHP does not read as a number is outside the condition the notice describes.

INCIBE says no solution has been reported. The notice lists the project's GitHub and SourceForge pages and names no fixed release. It says exploitation has not been reported.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-12-01; time/TZ unknown** | INCIBE-2026-966. CVSS 4.0 9.5. No fix. [Notice][incibe] |
| CVE record | 2026-12-01 09:45:30 UTC | INCIBE is the CNA. Updated 15:25 UTC the same day. [CVE-2026-129715][cve] |

## Detection

The host runs phpMiniAdmin **1.9.150108 through 1.9.240801**. Reading the file changes no state. A copy whose version you cannot read is unknown, not safe. The condition also needs the configured password to be one PHP reads as a number. The notice does not say how to tell that from outside.

## Remediation

1. There is no fixed release. Take phpMiniAdmin off any address that is not needed, and do not leave it on the internet.
2. Set the password to one PHP does not read as a number. The notice does not publish that as a workaround, so it is a reduction, not a fix.
3. Give the database account only the rights the tool needs.

## Verification

- Confirm the page is no longer reachable from where it should not be.
- Do not send a guessed password to test the comparison.

## Compromise response

The notice does not report exploitation. Removing the page does not show whether a session already ran a query. Review the database account's history for queries and imports you cannot account for, and rotate that account's password.

## Sources

- [INCIBE-2026-966][incibe] — posted 2026-12-01. INCIBE rates CVE-2026-129715 CVSS 4.0 9.5 Critical, CWE-1024. 1.9.150108 through 1.9.240801. No solution reported. Exploitation: no. Credit Hector Ruiz Ruiz and @NaxusAI.
- [CVE-2026-129715][cve] — published 2026-12-01 09:45:30 UTC, updated 15:25:25 UTC. INCIBE is the CNA. CVSS 4.0 9.5. NVD has not scored it.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Not listed.

[incibe]: https://www.incibe.es/en/incibe-cert/notices/aviso/authentication-bypass-osalabs-phpminiadmin
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-129715
