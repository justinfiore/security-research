# OpenEMR: a one-time portal link stays valid, and a logged-in user can write a file

**Last updated:** 2026-12-07 (America/New_York)

[Main OpenEMR summary](../black-october-2026.md#openemr-a-one-time-portal-link-stays-valid-and-a-logged-in-user-can-write-a-file) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

OpenEMR is an electronic health record. This guide tracks nine CVEs: the four previously covered and five more from [VulnCheck's December 4 report][report]. The report describes attacks against eight of the nine, not the portal token flaw. Upgrade to **8.5.0 or later** to cover the full group; the original four had an 8.4.0 floor.

**The project rates [GHSA-xg3m-9pfq-c8r6](https://github.com/openemr/openemr/security/advisories/GHSA-xg3m-9pfq-c8r6) Critical.** VulnCheck assigned [CVE-2026-124445](https://www.cve.org/CVERecord?id=CVE-2026-124445) and scores it CVSS 4.0 9.3 and CVSS 3.1 9.8. The GitHub page does not print a numeric score. Versions before 8.4.0 store `enforce_onetime_use` and `max_access_count` on a patient-portal token and never read them. A captured `service_auth` token can be replayed for its whole lifetime, which the project says is up to 14 days for an invoice. The PIN check on the fax and SMS invoice flow has no rate limit, so a 6-digit PIN can be guessed inside that window. Each replay opens a patient-portal session. The project says that session can read the patient's record. The floor the project names is everything before 8.4.0. The CVE record says 7.0.1 before 8.4.0.

Three more are fixed in 8.3.0, and the project rates each Critical:

- [CVE-2026-124450](https://www.cve.org/CVERecord?id=CVE-2026-124450) is [GHSA-wf4w-mx2w-j4vv](https://github.com/openemr/openemr/security/advisories/GHSA-wf4w-mx2w-j4vv), published 2026-08-18. The project scores it CVSS 4.0 9.3. VulnCheck scores it CVSS 4.0 9.3 and CVSS 3.1 9.9. Before 8.3.0, the fax and SMS `disposeDocument` action takes a `file_path` and does not check it. A logged-in user with the `patients/demo` permission, which the project says most clinical and clerical roles have, can read `sites/default/sqlconf.php` and can write a file as the web user. The project says it confirmed both. The CVE record says before 8.3.0 with no floor. The advisory says the flaw arrived with the 8.2.0 fax and SMS refactor.
- [CVE-2026-124490](https://www.cve.org/CVERecord?id=CVE-2026-124490) is [GHSA-38jw-pwgq-9hpj](https://github.com/openemr/openemr/security/advisories/GHSA-38jw-pwgq-9hpj). VulnCheck scores it CVSS 4.0 9.4 and CVSS 3.1 9.1. It is the RingCentral client of the same module: `action=download` reads a file, and `action=setup` writes one. The vector sets Privileges Required to High. The other disposeDocument advisory sets it to Low. Both are before 8.3.0.
- [CVE-2026-124469](https://www.cve.org/CVERecord?id=CVE-2026-124469) is [GHSA-cg8c-2v5q-29g7](https://github.com/openemr/openemr/security/advisories/GHSA-cg8c-2v5q-29g7), published 2026-08-18. The project scores it CVSS 3.1 9.9, and also prints a read-only score of 7.7. VulnCheck scores it CVSS 4.0 9.4 and CVSS 3.1 9.9. Before 8.3.0, the Fee Sheet inventory lookup puts `prod[N][warehouse]` into an `ORDER BY`. A logged-in user can use that as a blind SQL oracle. The project says the comparable earlier flaw was rated 9.9 by OpenEMR as CNA.

Five additional issues in the report:

- [CVE-2026-124446](https://www.cve.org/CVERecord?id=CVE-2026-124446): before 8.3.0, fixed in 8.3.0. Authenticated users with `patients/demo` can read files and overwrite web-writable files via RingCentral or SignalWire FaxSMS `disposeDocument`. VulnCheck rates it High: CVSS 4.0 8.7, 3.1 8.8. The [project advisory][gh446] says this particular write path produces ciphertext, not a webshell; other fax CVEs and the canary report describe executable writes.
- [CVE-2026-124488](https://www.cve.org/CVERecord?id=CVE-2026-124488): before 8.3.0, fixed in 8.3.0. A clinician with form access but without high-sensitivity permission can read and alter restricted Clinical Notes and Care Plan forms through direct loaders and save handlers. VulnCheck rates it High: CVSS 4.0 8.6, 3.1 8.1. [Project advisory][gh488].
- [CVE-2026-126443](https://www.cve.org/CVERecord?id=CVE-2026-126443): before 8.5.0, fixed in 8.5.0. An authenticated core user without `patients/demo` can enumerate demographics through `dynamic_finder_ajax.php`. VulnCheck rates it CVSS 4.0 7.1 High and 3.1 6.5 Medium. The [project advisory][gh443] is High and says source history indicates 4.1.1 through 8.4.1; its affected-version field and CNA record say before 8.5.0.
- [CVE-2026-24849](https://www.cve.org/CVERecord?id=CVE-2026-24849): before 7.0.4, fixed in 7.0.4. An authenticated user can read files through EtherFax `disposeDocument` with the fax module and EtherFax configured. The GitHub CNA record says CVSS 3.1 10.0 Critical; the [project advisory][gh849] displays 9.9 Critical, while its narrative also says 7.5 High and describes 7.0.4 as affected. Its structured affected range and CNA record instead say fixed in 7.0.4.
- [CVE-2026-32238](https://www.cve.org/CVERecord?id=CVE-2026-32238): before 8.0.0.2, fixed in 8.0.0.2. An authenticated attacker with administrative backup access can inject operating-system commands through backup functionality. GitHub CNA and the [project advisory][gh238] rate it CVSS 3.1 9.1 Critical; the advisory's narrative says <8.0.0.1, but its structured range and CNA record say <8.0.0.2.

VulnCheck observed 1,053 attacks against vulnerable canaries from November 9–27, including credential reads, webshell writes and implant activity. These are real compromises of deliberately vulnerable research instances, **not evidence that production patient systems were compromised**. The report does not establish production victim counts or exploitation of the token CVE. Its CVE-2026-124469 table link mistakenly points to 124490; the SQLi campaign text identifies 124469.

**CISA KEV:** Not listed (catalog 2026.12.04, checked 2026-12-07). VulnCheck reports attacks against eight CVEs on its canaries. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery | Unknown for the group | The EtherFax advisory reports discovery on 2025-11-22. [Advisory][gh849] |
| Earlier fixes | 7.0.4 and 8.0.0.2; release dates not established here | EtherFax read and backup command injection, respectively. [EtherFax][gh849]; [backup][gh238] |
| OpenEMR 8.3.0 | 2026-08-18; time/TZ unknown | Fixes the file read and write and the Fee Sheet SQL injection. [File advisory][file] |
| **Public announcement** | **2026-08-18; time/TZ unknown** | The project published those two Critical advisories. |
| OpenEMR 8.4.0 | 2026-09-13; time/TZ unknown | Fixes the one-time token replay and the PIN guess. [Token advisory][token] |
| OpenEMR 8.5.0 | 2026-10-27 18:44 UTC | Release covering Patient Finder. [Release][release85]; [advisory][gh443] |
| CVE records | 2026-11-08 13:15–13:16 UTC | VulnCheck published CVE-2026-124445, CVE-2026-124446, CVE-2026-124450, CVE-2026-124469, CVE-2026-124488 and CVE-2026-124490. [CVE-2026-124445][cve445]; [CVE-2026-124490][cve490] |
| Patient Finder CVE | 2026-11-13 09:35 UTC | VulnCheck published CVE-2026-126443. [Record][cve443] |
| Canary attacks | 2026-11-09 to 2026-11-27; time/TZ unknown | Eight CVEs targeted; report published 2026-12-04. [VulnCheck][report] |
| CISA KEV | Not listed (catalog 2026.12.04, checked 2026-12-07) | [KEV][kev] |

## Detection

This reads the version you are running. It does not replay a token or request a file.

The version is in `version.php` at the top of the install, the `v_database` value, and on the Administration, About page. A container tag is not the running version until the container was recreated from it.

- **8.5.0 or later** includes the stated fixes for all nine.
- **8.4.0 through 8.4.1** fix the original four but remain affected by Patient Finder.
- **8.3.0** fixes the file and SQL flaws and encounter bypass, but not token replay or Patient Finder.
- **Before 8.3.0**, assess each range and configuration separately. The token record's floor is 7.0.1. The file advisory says that flaw arrived in 8.2.0; older versions are not necessarily affected by every issue.

A portal that is not enabled is outside the token replay only while it stays off. The Fee Sheet and the fax module are separate.

## Remediation

1. Upgrade to **8.5.0 or later**. Follow the project's upgrade path for the version you are on, and back up the database and `sites/` first. 8.4.0 still leaves Patient Finder exposed. Recreate containers from the updated image and restart services; test backups and plan rollback without returning a vulnerable instance to exposure.
2. Restrict network access and accounts while upgrading. Turning the patient portal off removes the token path, and disabling the fax module limits its file paths; neither addresses Patient Finder, Fee Sheet, encounter forms or backup. These are exposure reductions, not a substitute for upgrading.
3. The upgrade does not expire a token that was already issued, and it does not delete a file that was already written. Revoke outstanding portal tokens after the upgrade, and rotate the database password in `sites/default/sqlconf.php` if a version before 8.3.0 was reachable by a logged-in user.

## Verification

- The running `version.php` reports 8.5.0 or later, after the process or container was restarted; confirm the actual image and upgrade completed.
- A patient who already uses the portal can still open it with a fresh link. Do not replay an old `service_auth` value to test the check.

## Compromise response

Review available access, application, authentication and host logs: repeated `service_auth` or PIN attempts; fax `disposeDocument` paths outside its directory, especially `sqlconf.php`; anomalous Fee Sheet `warehouse` values; unexpected Patient Finder `sColumns` requests by accounts lacking `patients/demo`; direct high-sensitivity form loads or saves; and unusual backup activity or child processes. These are leads, not proof, and POST bodies and application events may not be logged. Missing indicators do not rule out compromise. Protect logs containing tokens or PHI.

The [report][report] also identifies suspicious PHP files such as `probe.php`, unusual Smarty cache files, `/tmp/p`, `systemd-cache.service`, `/etc/profile.d/sysd-cache.sh`, cron persistence and unauthorized SSH keys. Correlate with deployment history; names alone are not conclusive.

If a vulnerable system was reachable before its fix, investigate according to the affected component and exposure:

- Revoke one-time portal tokens and end portal sessions.
- Rotate the database password and any credential that was in `sqlconf.php`.
- Look for PHP files written under the web root that the project did not ship, and for Fee Sheet requests whose warehouse value is not a warehouse id.
- Preserve evidence, isolate affected systems, investigate host persistence and possible patient-data access or alteration, and follow incident and applicable breach-response procedures. Patching alone does not remove an implant or restore altered records.

## Sources

- [GHSA-xg3m-9pfq-c8r6][token] — the project, published 2026-09-13. Critical. Before 8.4.0, patched in 8.4.0. Token replay and PIN guessing.
- [CVE-2026-124445][cve445] — VulnCheck, published 2026-11-08 13:15 UTC. CVSS 4.0 9.3 and CVSS 3.1 9.8. Says 7.0.1 before 8.4.0.
- [GHSA-wf4w-mx2w-j4vv][file] — the project, published 2026-08-18. Critical, CVSS 4.0 9.3. Before 8.3.0. File read and write. The project says it confirmed both.
- [CVE-2026-124450][cve450] — VulnCheck, published 2026-11-08. CVSS 4.0 9.3 and CVSS 3.1 9.9.
- [GHSA-38jw-pwgq-9hpj][fax] — the RingCentral client of the same module. Before 8.3.0.
- [CVE-2026-124490][cve490] — VulnCheck, published 2026-11-08. CVSS 4.0 9.4 and CVSS 3.1 9.1. Privileges Required is High on this record.
- [GHSA-cg8c-2v5q-29g7][sql] — the project, published 2026-08-18. Critical. The project scores CVSS 3.1 9.9 and also prints 7.7 for a read-only reading. Before 8.3.0.
- [CVE-2026-124469][cve469] — VulnCheck, published 2026-11-08. CVSS 4.0 9.4 and CVSS 3.1 9.9.
- [VulnCheck report][report] — December 4 canary observations and indicators, not a production victim survey.
- [CVE-2026-124446][cve446], [CVE-2026-124488][cve488], [CVE-2026-126443][cve443], [CVE-2026-24849][cve849], [CVE-2026-32238][cve238] — CNA records; see also the linked project advisories above.
- [OpenEMR 8.5.0 release][release85] and [Patient Finder advisory][gh443] — release and fixed-version evidence.
- [CISA KEV JSON][kev] — catalog 2026.12.04, checked 2026-12-07. None of these nine CVEs is listed.

[token]: https://github.com/openemr/openemr/security/advisories/GHSA-xg3m-9pfq-c8r6
[file]: https://github.com/openemr/openemr/security/advisories/GHSA-wf4w-mx2w-j4vv
[fax]: https://github.com/openemr/openemr/security/advisories/GHSA-38jw-pwgq-9hpj
[sql]: https://github.com/openemr/openemr/security/advisories/GHSA-cg8c-2v5q-29g7
[cve445]: https://www.cve.org/CVERecord?id=CVE-2026-124445
[cve450]: https://www.cve.org/CVERecord?id=CVE-2026-124450
[cve490]: https://www.cve.org/CVERecord?id=CVE-2026-124490
[cve469]: https://www.cve.org/CVERecord?id=CVE-2026-124469
[cve446]: https://www.cve.org/CVERecord?id=CVE-2026-124446
[cve488]: https://www.cve.org/CVERecord?id=CVE-2026-124488
[cve443]: https://www.cve.org/CVERecord?id=CVE-2026-126443
[cve849]: https://www.cve.org/CVERecord?id=CVE-2026-24849
[cve238]: https://www.cve.org/CVERecord?id=CVE-2026-32238
[gh446]: https://github.com/openemr/openemr/security/advisories/GHSA-x2vr-jgg8-c57c
[gh488]: https://github.com/openemr/openemr/security/advisories/GHSA-v58f-jcq4-pc4w
[gh443]: https://github.com/openemr/openemr/security/advisories/GHSA-79g8-hm7q-xrh4
[gh849]: https://github.com/openemr/openemr/security/advisories/GHSA-w6vc-hx2x-48pc
[gh238]: https://github.com/openemr/openemr/security/advisories/GHSA-6pmc-3xm7-pm86
[release85]: https://github.com/openemr/openemr/releases/tag/v8_5_0
[report]: https://www.vulncheck.com/blog/openemr-under-siege
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
