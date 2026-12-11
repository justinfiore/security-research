# Ivanti IT Service Management: December 2026 vulnerabilities

**Last updated:** 2026-12-11 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[Ivanti advisory 000110558][advisory] covers one Critical and three High vulnerabilities in Ivanti IT Service Management (ITSM). [CVE-2026-126124](https://www.cve.org/CVERecord?id=CVE-2026-126124) permits unauthenticated remote code execution through deserialization of untrusted data. [CVE-2026-126125](https://www.cve.org/CVERecord?id=CVE-2026-126125), [CVE-2026-126126](https://www.cve.org/CVERecord?id=CVE-2026-126126), and [CVE-2026-126127](https://www.cve.org/CVERecord?id=CVE-2026-126127) are authenticated SQL injections. Cloud services were updated on November 8, 2026; affected on-premises branches require their matching November 2026 Security Patch from the Ivanti License System (ILS).

| CVE | Vendor CVSS 3.0 | CWE | Condition and impact |
|---|---|---|---|
| [CVE-2026-126124](https://www.cve.org/CVERecord?id=CVE-2026-126124) | **Critical 10.0**, `CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H` | CWE-502, deserialization of untrusted data | A remote unauthenticated attacker can achieve remote code execution. |
| [CVE-2026-126125](https://www.cve.org/CVERecord?id=CVE-2026-126125) | **High 8.8**, `CVSS:3.0/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` | CWE-89, SQL injection | A remote authenticated attacker can execute arbitrary SQL statements. |
| [CVE-2026-126126](https://www.cve.org/CVERecord?id=CVE-2026-126126) | **High 8.8**, `CVSS:3.0/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` | CWE-89, SQL injection | A remote authenticated attacker can execute arbitrary SQL statements. |
| [CVE-2026-126127](https://www.cve.org/CVERecord?id=CVE-2026-126127) | **High 8.8**, `CVSS:3.0/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` | CWE-89, SQL injection | A remote authenticated attacker can execute arbitrary SQL statements. |

| Deployment | Affected versions | Resolved version / action |
|---|---|---|
| ITSM cloud | 2026.3 before 2026.3.1.3 | Ivanti states cloud services were automatically updated to 2026.3.1.3 on 2026-11-08; no customer action is required. |
| ITSM on-premises | 2025.3, 2025.4, 2026.1, or 2026.2 before the corresponding November 2026 Security Patch | Install the matching **2025.3, 2025.4, 2026.1, or 2026.2 Nov 2026 Security Patch** from [ILS][ils]. |

**CISA KEV:** None of these CVEs is listed in the CISA catalog (catalog 2026.12.10, checked 2026-12-11). Ivanti says it was not aware of customers exploited before public disclosure and does not publish CVE-specific indicators. Absence from KEV and the vendor's point-in-time statement are not proof that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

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
| Cloud services updated | 2026-11-08; time/TZ unknown | Ivanti says cloud ITSM was updated to 2026.3.1.3 automatically. |
| Public advisory and on-premises patches | 2026-12-08; time/TZ unknown | Ivanti published advisory 000110558 and made the matching November 2026 Security Patches available through ILS. |
| CVE publication | 2026-12-08; time/TZ unknown | Ivanti CNA records were published. |

## Detection

1. Inventory every ITSM deployment and determine whether it is Ivanti-hosted cloud or on-premises. For on-premises systems, record the installed **running** branch and patch level on every node; a branch label such as 2026.1 alone does not demonstrate that its November patch is installed.
2. For on-premises deployments, map Internet, VPN, reverse-proxy, integration, administrative, and database access paths. Prioritize the unauthenticated CVE-2026-126124 wherever an untrusted party can reach the application. Also inventory low-privilege accounts, service accounts, and integrations that could be relevant to the three authenticated SQL injections.
3. Preserve and review available application, web/proxy, authentication, database, endpoint, and network logs. Investigate unusual unauthenticated requests, unexpected account or role changes, anomalous application/database queries, errors, newly created jobs or integrations, unexpected child processes, and outbound connections. These are general investigation leads, not vendor-provided exploit signatures.
4. Ivanti says there is no known public exploitation from which to provide compromise indicators. Lack of a matching log event or missing log coverage does not rule out compromise; do not run exploit tests against production.

## Remediation

1. On an affected **on-premises** instance, install the November 2026 Security Patch matching its installed release branch: 2025.3, 2025.4, 2026.1, or 2026.2. Obtain it through [ILS][ils] and use Ivanti's supported maintenance procedure. The vendor identifies these branch-specific patches as the resolution for all four CVEs; do not substitute a patch for a different branch.
2. Ivanti says cloud ITSM was automatically updated on 2026-11-08 and requires no customer action. Confirm with Ivanti support if the deployment type or hosted version is unclear; this statement does not establish the status of a customer-managed on-premises instance.
3. Before updating on-premises systems, preserve relevant logs, back up the deployment and configuration, test the update and rollback plan, and coordinate any service impact. Apply the update to every affected node and restart or redeploy as required so that the patched code is actually running.
4. If a patch cannot be installed immediately, reduce exposure: remove unnecessary Internet access, restrict application and administration paths to trusted networks, enforce least privilege for accounts and integrations, and monitor closely. These are defense-in-depth measures, not vendor-verified fixes for these vulnerabilities.

## Verification

- On every on-premises node, confirm the installed **and running** patch level exactly matches the November 2026 Security Patch for its branch. Retain ILS package and deployment evidence. Do not treat a downloaded installer or a version from a different branch as verification.
- Confirm cloud tenants are on the vendor-managed service and document Ivanti's 2026-11-08 update statement. Escalate atypical, private-hosted, or uncertain deployments to Ivanti rather than inferring cloud coverage.
- In a controlled environment, test normal authenticated workflows, integrations, and approved administration after maintenance. Confirm expected access paths work and untrusted paths remain restricted. Do not use exploit payloads as a production verification method.
- Review logging and alert forwarding after the update. Successful patching does not establish that prior SQL statements or code execution did not occur.

## Compromise response

If suspicious activity is identified, preserve application, database, authentication, proxy, endpoint, and network evidence before altering it where feasible. Investigate account and role changes, integrations, automation, database activity, application files and processes, scheduled tasks, and possible downstream access. Contain affected hosts and accounts, revoke sessions and rotate credentials or secrets that may have been exposed, and recover systems and data from verified clean sources under the incident-response plan. Patching does not remove persistence or reverse unauthorized database changes or code execution.

## Sources

- [Ivanti Security Advisory 000110558][advisory] — primary vendor source; published 2026-12-08; vulnerability details, affected and resolved versions, cloud status, ILS availability, and exploitation/IOC statements.
- Ivanti CNA records: [CVE-2026-126124](https://www.cve.org/CVERecord?id=CVE-2026-126124), [CVE-2026-126125](https://www.cve.org/CVERecord?id=CVE-2026-126125), [CVE-2026-126126](https://www.cve.org/CVERecord?id=CVE-2026-126126), and [CVE-2026-126127](https://www.cve.org/CVERecord?id=CVE-2026-126127) — vulnerability descriptions, affected and unaffected versions, CWE, and CVSS data.
- [CISA KEV JSON feed][kev] — catalog 2026.12.10, checked 2026-12-11; none of the four CVEs listed.

[advisory]: https://hub.ivanti.com/s/article/Security-Advisory-Ivanti-ITSM-Multiple-CVEs
[ils]: https://forums.ivanti.com/s/article/How-to-access-software-downloads-in-the-Ivanti-License-System
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
