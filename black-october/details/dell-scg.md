# Dell Secure Connect Gateway: a local user runs a command

**Last updated:** 2026-12-11 (America/New_York)

[Main Dell summary](../black-october-2026.md#dell-secure-connect-gateway-a-local-user-runs-a-command) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-18 Dell published [DSA-2026-507](https://www.dell.com/support/kbdoc/en-us/000534756/dsa-2026-507-security-update-for-dell-secure-connect-gateway-virtual-edition-multiple-vulnerabilities-version-2), revision 1.0. Dell is the CNA. The highest score in it is [CVE-2026-81135](https://www.cve.org/CVERecord?id=CVE-2026-81135), **CVSS 3.1 8.8 High**. The vector is `CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`. A low-privileged local user reaches a command injection that Dell describes as script injection. **Secure Connect Gateway - Virtual Edition before 5.36.00.16** is affected, and **5.36.00.16** is the fix for every flaw in the bulletin.

The same release fixes more that Dell rates 7.0 or higher. The scores below are Dell's, from the bulletin:

| CVE | Score | Who | Dell's result |
|---|---|---|---|
| [CVE-2026-81135](https://www.cve.org/CVERecord?id=CVE-2026-81135) | 8.8 | low-privileged local | script injection |
| [CVE-2026-81216](https://www.cve.org/CVERecord?id=CVE-2026-81216) | 8.6 | unauthenticated local | unauthorized access |
| [CVE-2026-81137](https://www.cve.org/CVERecord?id=CVE-2026-81137) | 8.4 | unauthenticated local | command execution |
| [CVE-2026-81219](https://www.cve.org/CVERecord?id=CVE-2026-81219) | 8.1 | low-privileged remote | command execution |
| [CVE-2026-80268](https://www.cve.org/CVERecord?id=CVE-2026-80268) | 7.8 | low-privileged local | remote execution |
| [CVE-2026-81057](https://www.cve.org/CVERecord?id=CVE-2026-81057) | 7.8 | low-privileged local | elevation of privileges |
| [CVE-2026-80448](https://www.cve.org/CVERecord?id=CVE-2026-80448) | 7.7 | unauthenticated local | unauthorized access |
| [CVE-2026-80450](https://www.cve.org/CVERecord?id=CVE-2026-80450) | 7.7 | unauthenticated local | elevation of privileges and remote execution |
| [CVE-2026-80500](https://www.cve.org/CVERecord?id=CVE-2026-80500) | 7.7 | unauthenticated local | unauthorized access |
| [CVE-2026-81068](https://www.cve.org/CVERecord?id=CVE-2026-81068) | 7.7 | unauthenticated | denial of service and information exposure. The vector rates this one network. |
| [CVE-2026-81077](https://www.cve.org/CVERecord?id=CVE-2026-81077) | 7.7 | unauthenticated local | unauthorized access |
| [CVE-2026-80505](https://www.cve.org/CVERecord?id=CVE-2026-80505) | 7.3 | low-privileged local | information disclosure |
| [CVE-2026-81075](https://www.cve.org/CVERecord?id=CVE-2026-81075) | 7.1 | low-privileged local | server-side request forgery |
| [CVE-2026-81086](https://www.cve.org/CVERecord?id=CVE-2026-81086) | 7.1 | low-privileged local | elevation of privileges |
| [CVE-2026-81143](https://www.cve.org/CVERecord?id=CVE-2026-81143) | 7.1 | low-privileged local | remote execution |
| [CVE-2026-81106](https://www.cve.org/CVERecord?id=CVE-2026-81106) | 7.1 | unauthenticated local | information disclosure |
| [CVE-2026-81136](https://www.cve.org/CVERecord?id=CVE-2026-81136) | 7.1 | unauthenticated local | information disclosure |
| [CVE-2026-80508](https://www.cve.org/CVERecord?id=CVE-2026-80508) | 7.1 | unauthenticated local | filesystem access |

The bulletin lists more below 7.0, and those are not repeated here. [CVE-2026-81075](https://www.cve.org/CVERecord?id=CVE-2026-81075) was published 2026-12-01 and updated 2026-12-02. The others in the table were checked through the bulletin, not each record. NVD has not scored CVE-2026-81075. The bulletin does not report exploitation.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02) for CVE-2026-81135 or CVE-2026-81075. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement and fix** | **2026-11-18; time/TZ unknown** | DSA-2026-507, revision 1.0. Fixed in 5.36.00.16. [Bulletin][dsa] |
| CVE-2026-81075 published | 2026-12-01 11:15 UTC | Dell is the CNA. CVSS 3.1 7.1. Updated 2026-12-02. [Record][cve81075] |

## Detection

The appliance runs Secure Connect Gateway - Virtual Edition **before 5.36.00.16**. Reading the version changes no state. A version you cannot read is unknown, not safe. Every flaw in the table except CVE-2026-81068 needs a local user, and several of them need no account.

## Remediation

1. Update Secure Connect Gateway - Virtual Edition to **5.36.00.16 or later**.
2. The bulletin names no workaround. Limit who can reach the appliance's console until the update is installed.

## Verification

- The appliance reports 5.36.00.16 or later.
- Do not attempt the injection to test it.

## Compromise response

The bulletin does not report exploitation. The update does not show whether a command already ran. Review accounts and changes on the appliance that you cannot account for.

## Sources

- [DSA-2026-507][dsa] — revision 1.0, dated 2026-11-18. Dell rates CVE-2026-81135 CVSS 3.1 8.8 and the rest of the table 7.0 or higher. Fixed in 5.36.00.16.
- [CVE-2026-81075][cve81075] — published 2026-12-01 11:15:37 UTC, updated 2026-12-02. Dell is the CNA. CVSS 3.1 7.1.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Not listed.

[dsa]: https://www.dell.com/support/kbdoc/en-us/000534756/dsa-2026-507-security-update-for-dell-secure-connect-gateway-virtual-edition-multiple-vulnerabilities-version-2
[cve81075]: https://www.cve.org/CVERecord?id=CVE-2026-81075
