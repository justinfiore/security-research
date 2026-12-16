# ONLYOFFICE Workspace: Mono ViewState integrity remote code execution

**Last updated:** 2026-12-16 (America/New_York)

[Main ONLYOFFICE Workspace summary](../black-october-2026.md#onlyoffice-workspace-mono-viewstate-integrity-remote-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-142119](https://www.cve.org/CVERecord?id=CVE-2026-142119): Airbus CNA CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). ONLYOFFICE Workspace 12.8 and earlier, when running on Mono on Linux, do not validate ViewState integrity on the affected authentication page. An unauthenticated remote attacker can execute arbitrary commands with the privileges of the ONLYOFFICE service account. The CVE record identifies 12.9.0 as unaffected. [CVE record][cve]

ONLYOFFICE Workspace 12.9.0 says it enables ViewState MAC validation for portals running on Mono and creates a unique key automatically when the portal first starts. [ONLYOFFICE release notes][release]

**CISA KEV:** Listed — [CVE-2026-142119](https://www.cve.org/CVERecord?id=CVE-2026-142119) added 2026-12-15, federal due date 2026-12-18. CISA added it based on evidence of active exploitation. The live feed marks known ransomware-campaign use **Unknown** and forensic triage **Yes**. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery or report | Unknown | The reviewed primary sources do not establish a private-discovery or report date. |
| Workspace 12.9.0 release notes | 2026-11-18; time/TZ unknown | ONLYOFFICE published the release notes that describe enabled ViewState MAC validation for Mono portals and automatic first-start key creation. [Release notes][release] |
| CVE record published | 2026-12-07 08:32:33 UTC | Airbus published the CVE record. [CVE record][cve-json] |
| Added to CISA KEV | 2026-12-15; time/TZ unknown | CISA added the CVE based on evidence of active exploitation. [CISA alert][cisa-alert] |
| Federal remediation due date | 2026-12-18; time/TZ unknown | The due date in the live KEV feed applies to U.S. federal civilian executive-branch agencies. [KEV feed][kev] |

## Detection

1. Inventory ONLYOFFICE Workspace deployments and determine their installed, running version and whether they run on Linux with Mono. The CVE record covers versions 12.8 and earlier in that deployment type; 12.9.0 is listed as unaffected. A deployment whose version or Mono/Linux status cannot be established is unknown, not confirmed unaffected. [CVE record][cve]
2. Identify whether the affected authentication page is reachable by untrusted users. The CNA describes an unauthenticated remote path, and CISA directs stakeholders to evaluate each asset's internet exposure. [CVE record][cve] [KEV feed][kev]
3. The reviewed primary sources do not publish a CVE-specific log signature, indicator of compromise, or safe exploit-detection query. Preserve available portal, web-server, proxy, host, and service-account activity records for the period a deployment ran an affected version; absence of an indicator cannot establish that exploitation did not occur.

## Remediation

1. Upgrade affected ONLYOFFICE Workspace deployments to **12.9.0 or later**. The CVE record lists 12.9.0 as unaffected and gives that upgrade as the solution. [CVE record][cve-json]
2. On a Linux/Mono portal, 12.9.0 enables ViewState MAC validation. ONLYOFFICE says a unique key is created automatically when the portal first starts; the release notes say there is nothing to configure for that check. [Release notes][release]
3. Follow ONLYOFFICE's supported update procedure. CISA's KEV action calls for vendor mitigations, evaluation of internet exposure, and applicable BOD 26-04 guidance; if mitigations are unavailable, it says to discontinue use of the product. The 2026-12-18 due date binds U.S. federal civilian executive-branch agencies and is an urgency signal for other organizations. [KEV feed][kev]

## Verification

- Confirm the deployment's installed and running ONLYOFFICE Workspace version is 12.9.0 or later, not only that an update was downloaded or staged. For a Linux/Mono deployment, confirm the updated portal has started so the documented first-start key creation can occur. [CVE record][cve] [Release notes][release]
- Use normal, authorized portal authentication and workflow checks after the update. Do not send modified ViewState data or other exploit probes to validate the change.
- The reviewed primary sources do not publish a more specific customer-side validation procedure. A normal functional check does not establish whether a pre-update deployment was exploited.

## Compromise response

CISA marks forensic triage as required and links its Forensics Triage Requirements from the KEV entry. For a deployment that was exposed while affected, preserve relevant evidence before cleanup and follow incident-response and forensic-triage procedures to determine scope. The CVE states that successful exploitation runs commands with the ONLYOFFICE service account's privileges; assess the account's access and investigate for unauthorized activity in that context. The cited sources do not publish CVE-specific indicators or a product-specific recovery procedure. [KEV feed][kev] [CVE record][cve]

## Sources

- [CVE-2026-142119][cve] — Airbus CNA description, CVSS 3.1 9.8, affected Linux/Mono deployments through 12.8.0, 12.9.0 unaffected, and update solution.
- [CVE record JSON][cve-json] — publication timestamp and CISA ADP active-exploitation and KEV enrichment.
- [CISA alert, 2026-12-15][cisa-alert] — CISA added the CVE to KEV based on evidence of active exploitation.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, checked 2026-12-16; listing date, federal due date, required action, ransomware-use status, and forensic-triage flag.
- [ONLYOFFICE Workspace 12.9.0 release notes][release] — enabled ViewState MAC validation for Mono portals and automatic first-start key creation.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-142119
[cve-json]: https://cveawg.mitre.org/api/cve/CVE-2026-142119
[cisa-alert]: https://www.cisa.gov/news-events/alerts/2026/12/15/cisa-adds-two-known-exploited-vulnerabilities-catalog
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[release]: https://www.onlyoffice.com/blog/2026/11/onlyoffice-workspace-12-9
