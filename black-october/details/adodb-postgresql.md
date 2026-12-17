# ADOdb: PostgreSQL pg_insert_id SQL injection

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2025-46337](https://www.cve.org/CVERecord?id=CVE-2025-46337) affects ADOdb's PostgreSQL drivers (`postgres64`, `postgres7`, `postgres8`, and `postgres9`) when application code passes user-supplied data to `pg_insert_id()`'s `$fieldname` parameter. Improper escaping can then execute arbitrary SQL statements. The ADOdb maintainers rate the worst-case scenario **CVSS 3.1 10.0 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:L`). ADOdb **5.22.9** fixes the issue. [ADOdb advisory][adodb] [CVE record][cve]

**CISA KEV:** [CVE-2025-46337](https://www.cve.org/CVERecord?id=CVE-2025-46337) Listed — added 2026-12-16, federal due date 2026-12-19. CISA marks forensic triage as required and ransomware campaign use as unknown. The due date applies to U.S. federal civilian agencies and is an urgency signal for other organizations. [What KEV means](../black-october-2026.md#what-cisa-kev-means). [KEV feed][kev]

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
| Public advisory and fix | 2025-05-01 13:59 UTC | ADOdb published the advisory and 5.22.9 patch. [ADOdb][adodb] |
| CVE published | 2025-05-01 17:20 UTC | GitHub CNA CVE-record publication time. [CVE][cve] |
| CISA KEV addition | 2026-12-16; time/TZ unknown | CISA lists known exploitation; this is not the date exploitation began. Federal due date: 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory applications that install Composer package `adodb/adodb-php`, including vendor directories embedded in application releases. Versions **5.22.8 and earlier** are affected; version presence alone does not establish that the vulnerable PostgreSQL path is reachable.
2. Identify applications using the `postgres64`, `postgres7`, `postgres8`, or `postgres9` ADOdb drivers. Review code and deployed configuration for calls to `pg_insert_id()` and determine whether the `$fieldname` argument can contain user-controlled data. Do not introduce test input into production to make that determination.
3. Preserve and review application, web, PostgreSQL audit, error, and query logs for unexpected SQL errors, identifiers, query shapes, account use, schema changes, data access, or database-side command activity. The maintainers publish no CVE-specific indicators; these are investigation leads, not proof of exploitation.

Missing logs or indicators do not show that no compromise occurred. CISA's KEV listing establishes known exploitation, not the scope or timing of activity at a particular application.

## Remediation

Update `adodb/adodb-php` to **5.22.9 or later**, rebuild each application artifact or dependency lockfile as appropriate, deploy it through the supported release process, and restart or redeploy PHP workers so the new library is loaded. The maintainer advisory identifies commit `11107d6d6e5160b62e05dff8a3a2678cf0e3a426` as the 5.22.9 fix. [ADOdb][adodb]

If an immediate update is impossible, ADOdb's temporary workaround is to pass only controlled data to `pg_insert_id()`'s `$fieldname` parameter or first escape it with PostgreSQL's `pg_escape_identifier()`. Treat that as temporary: verify the complete data flow and deploy the library update. Do not use application-level filtering as evidence that an unpatched dependency is safe. Federal agencies must follow CISA's required action and forensic-triage guidance. [ADOdb][adodb] [KEV feed][kev]

## Verification

After deployment, verify the runtime artifact and dependency metadata report ADOdb 5.22.9 or later, then exercise ordinary authorized PostgreSQL-backed insert workflows in staging or controlled production controls. Confirm the updated library is loaded by long-running PHP processes. Do not send SQL-injection payloads to production. Successful functional testing does not establish that historical exploitation did not occur.

## Compromise response

Treat an exposed application that meets the driver and user-controlled-parameter condition as potentially compromised. Preserve application, web, PHP, PostgreSQL, audit, backup, and identity evidence before disruptive cleanup where feasible. Investigate database roles, query/audit history, schema and data changes, functions, extensions, jobs, application deployment changes, and credentials accessible to the application. If compromise is suspected, contain affected applications and databases, recover from known-good artifacts and data where needed, rotate database and application secrets, and assess downstream systems reachable by the database account. Patching alone does not remove injected changes or prove data was not accessed.

## Sources

- [ADOdb GHSA-8x27-jwjr-8545][adodb] — affected drivers and versions, CVSS, attack condition, patch commit, and temporary workaround; accessed 2026-12-17.
- [CVE-2025-46337 CNA record][cve] — CVE publication and maintainer-provided severity and affected range; accessed 2026-12-17.
- [CISA KEV JSON feed][kev] — catalog `2026.12.16`, checked 2026-12-17; listing, due date, required action, forensic-triage, and ransomware fields.

[adodb]: https://github.com/ADOdb/ADOdb/security/advisories/GHSA-8x27-jwjr-8545
[cve]: https://www.cve.org/CVERecord?id=CVE-2025-46337
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
