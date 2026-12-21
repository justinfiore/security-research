# Inductive Automation Ignition: Vision permission bypass permits database writes

**Last updated:** 2026-12-21 (America/New_York)

[Main Inductive Automation Ignition summary](../black-october-2026.md#inductive-automation-ignition-vision-permission-bypass-permits-database-writes) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-146833][cve] is an incorrect-authorization flaw (CWE-863) in Inductive Automation Ignition Gateway. Ignition does not correctly enforce the Legacy Database Access client permission for some database operations. An authenticated Vision client user who lacks that permission can perform unauthorized operations, including database writes, through connections available to the project. The result is limited by the permissions of the datasource account used for the connection; it does not establish database-server or Gateway-host code execution.

**Severity and attribution:** CISA's ICSA-26-351-03 lists **CVSS 4.0 7.1 High** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:H/VA:N/SC:N/SI:N/SA:N`). The CISA ICS CNA ([`icscert` in the CVE record][cve]) assigns that score and also assigns **CVSS 3.1 6.5 Medium** (`CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:N`); CISA's CSAF records the v3.1 assessment. The scores require a network-reachable, low-privileged authenticated Vision user and have high integrity impact, with no scored confidentiality or availability impact.

The confirmed affected Gateway range is **8.3.0 through 8.3.10**. CISA's rendered advisory summary also lists **8.1**, but its CSAF marks the 8.1 product as `known_not_affected` with `vulnerable_code_not_present`. Neither source specifies an 8.1 fixed build. Treat 8.1 applicability and remediation as requiring confirmation from Inductive Automation rather than assuming that an 8.3.11 update or an arbitrary 8.1 build resolves it.

CISA says Inductive Automation fixed the confirmed 8.3 range in **Ignition 8.3.11 or later**. The official 8.3.11 release notes, released 2026-11-30, describe the corresponding fix: Vision Client users without Legacy Database Access permissions could still run database write queries.

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-21) for [CVE-2026-146833][cve]. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | CISA credits Tağmaç but does not publish a report or discovery date. [CISA][cisa] |
| **Fixed release for confirmed 8.3 range** | **2026-11-30; time/TZ unknown** | Ignition **8.3.11** release notes identify the Vision database-write permission fix. [Release notes][release-notes] |
| **Public announcement** | **2026-12-17 06:00 UTC** | CISA ICSA-26-351-03 initial publication. [CISA CSAF][csaf] |
| CVE record published | 2026-12-18 00:11:19 UTC | CISA ICS CNA record published for [CVE-2026-146833][cve]. [CVE record][cve-record] |
| **Last updated** | **2026-12-21 (America/New_York)** | New guide; KEV catalog 2026.12.18 checked. |

## Detection

1. Inventory each Ignition Gateway's running version and branch from its authorized administration interface or deployment inventory. **8.3.0 through 8.3.10** are in the confirmed affected range; **8.3.11 or later** is the vendor-supported fixed target. Record every 8.1 Gateway separately: CISA's rendered advisory lists it, while the CSAF says its vulnerable code is not present, so an 8.1 inventory result is not enough to establish either exposure or a fix.
2. Identify projects that have both Vision clients and configured database connections. For each, review which Vision users can authenticate, which users have the Legacy Database Access client permission, and which database connections are available to that project. The described path needs an authenticated Vision client user; a Gateway without the affected version, a Vision client, or a project database connection does not meet the stated conditions.
3. Review the privileges granted to each datasource account. The advisory limits unauthorized changes to records within that account's permissions. Broad write, delete, schema, or stored-procedure rights increase the potential consequence, but their presence does not prove that this CVE was used.
4. No exploit-specific indicators or detection tool are published in the reviewed CISA advisory, CSAF, or release notes. Preserve and review available Gateway audit logs, Vision-client authentication records, database audit logs, and database change history for writes by datasource accounts that do not match an approved client action or change record. Missing logs or no anomalous records cannot prove that an affected Gateway was not used.

## Remediation

1. For the confirmed affected 8.3 range, upgrade the Gateway to **8.3.11 or later** using Inductive Automation's supported process. The official 8.3.11 notes document the correction for Vision users without Legacy Database Access permissions running database write queries.
2. Do not claim a fixed 8.1 build: CISA lists 8.1 in the rendered advisory but specifies no 8.1 remediation, while its CSAF lists that product as known not affected. Obtain written applicability and fixed-version guidance from [Inductive Automation's Trust Center][trust-center] before changing an 8.1 deployment for this CVE.
3. Until a confirmed 8.3 Gateway is updated, limit Vision access to authorized users, remove unnecessary project database connections, and restrict datasource accounts to the minimum database privileges required for normal operation. These controls reduce who can reach the path and what a successful unauthorized operation can change; they do not correct the permission check.
4. CISA's general ICS guidance is to minimize exposure, keep control-system devices off the internet, separate control and business networks with firewalls, and use maintained VPNs where remote access is required. Perform operational impact analysis before changing a control-system deployment. These are defense-in-depth measures, not a product fix.
5. Back up the Gateway and relevant project/database material under the site's change-control process, test the upgrade where feasible, and plan for its operational effect. Do not roll back a remediated 8.3 Gateway into the known affected range simply to restore service; use the validated rollback plan and vendor support instead.

## Verification

- Confirm the running Gateway artifact—not only downloaded media or a planned change—is **8.3.11 or later** for every previously affected 8.3 instance.
- Review the configured Legacy Database Access permissions, the Vision users assigned to the project, and the datasource accounts' grants. Confirm authorized normal operations continue after the update without expanding user or database-account privileges.
- Do not submit a database write from a Vision user who lacks Legacy Database Access permission to test the flaw. Version, configuration, and benign normal-operation checks verify remediation without deliberately attempting unauthorized data modification.
- For 8.1, retain the vendor's written applicability/fixed-build determination with the asset record. Neither an 8.3.11 release note nor the CISA remediation identifies an 8.1 fixed build.

## Compromise response

If database records, Gateway audit entries, or Vision-client activity indicate an unauthorized operation, coordinate containment with OT safety and operations before disconnecting, restarting, or restoring a Gateway. Preserve Gateway and Vision logs, authentication records, database audit trails, connection configurations, and relevant backups. Identify the authenticated client user and datasource account involved; compare database changes with approved project activity and known-good records.

Restrict the suspected user's access and datasource-account privileges as appropriate, update confirmed affected 8.3 Gateways, and restore or correct unauthorized records through the site's validated recovery process. Review for related project, user, connection, and database-account changes, then rotate credentials if the investigation shows they may have been exposed or misused. Updating prevents the documented permission bypass on the confirmed 8.3 range; it does not establish that prior database changes were authorized.

## Sources

- [CISA ICSA-26-351-03][cisa] — released 2026-12-17. Vulnerability description, rendered affected-product line, CVSS 4.0 and 3.1 scores, 8.3.11 remediation, general ICS practices, and acknowledgment.
- [CISA CSAF for ICSA-26-351-03][csaf] — initial release 2026-12-17 06:00 UTC. Machine-readable affected range, conflicting 8.1 `known_not_affected` status, remediation product scope, and CVSS 3.1 assessment.
- [Inductive Automation Ignition 8.3.11 release notes][release-notes] — released 2026-11-30. Official release note for the Vision database-write permission fix.
- [CVE-2026-146833 record][cve-record] — CISA ICS CNA (`icscert`) scoring, confirmed 8.3.0–8.3.10 affected range, 8.3.11 unaffected status, and publication timestamp.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, released 2026-12-18T19:46:51.5617Z, checked 2026-12-21. CVE-2026-146833 is not listed.

[cisa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-03
[csaf]: https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-351-03.json
[release-notes]: https://inductiveautomation.com/downloads/releasenotes/8.3.11
[trust-center]: https://security.inductiveautomation.com/
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-146833
[cve-record]: https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/146xxx/CVE-2026-146833.json
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
