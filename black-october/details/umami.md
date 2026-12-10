# Umami: a report filter runs SQL

**Last updated:** 2026-12-09 (America/New_York)

[Main guide](../black-october-2026.md#umami-a-report-filter-runs-sql)

**VulnCheck (CNA) rates [CVE-2026-138445](https://www.cve.org/CVERecord?id=CVE-2026-138445) CVSS 4.0 9.4 Critical and CVSS 3.1 9.9 Critical.** The CVSS 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`. The weakness is CWE-89. A report share token, or a signed-in user, sends a filter object to `/api/reports/`. Through **3.5.0**, the conversion copied the client's object into the query and then overwrote only some fields. `prefix` and `column` are concatenated into the SQL text. A crafted value reads or changes rows beyond the website that token was meant to see. NVD has not scored it.

The fix is commit `98937e7`, committed 2026-11-25 by Francis Cao. It keeps only `operator` and `value` from the client and takes `prefix` from the server. The [maintainer advisory][advisory] identifies **v3.5.1** as fixed. A deploy of the 3.5.0 tag is not fixed.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-11-30). The record does not say the flaw has been exploited. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Fix committed | 2026-11-25 18:54:31 UTC | Commit `98937e7`. Not in the v3.5.0 tag. [Commit][commit] |
| Latest release | 2026-11-12 02:57:20 UTC | v3.5.0. Still the latest tag on 2026-11-30. [Release][rel] |
| **Public announcement** | **2026-11-29 22:54:54 UTC** | VulnCheck published the record. CVSS 4.0 9.4. [CVE][cve] |
| Fixed release | 2026-12-02 23:12:08 UTC | v3.5.1. The maintainer advisory identifies it as fixed. [Advisory][advisory] · [Release][rel351] |
| **Last updated** | **2026-12-09 (America/New_York)** | Added the fixed release. |

## Detection

1. Read the running version. A deploy of **v3.5.0 or earlier** is inside the record's range. A build from commit `98937e7` or later is past it, even when the package still reports 3.5.0. Compare the deployed `src/lib/params.ts` with that commit if the version string is 3.5.0.
2. The record requires a report share token or a signed-in account. An instance with no share links and no accounts you do not trust is a smaller path. It is not outside the flaw.
3. Umami Cloud is the vendor's service. This guide covers a copy you run. The record does not say whether the hosted service was affected.
4. A report request that fails or returns rows from another website is a lead, not proof. The record publishes no indicators.

## Remediation

1. Upgrade to **v3.5.1 or later** and restart the process. The maintainer identifies v3.5.1 as fixed; v3.5.0 is affected.
2. Until that build is running, remove report share links you do not need and limit who can open reports. That reduces the path. It does not fix the query.
3. The database is PostgreSQL in the record's description. A different database does not make the concatenation safe, and this guide did not test one.

## Verification

- The running build is v3.5.1 or later, or a verified build containing commit `98937e7`.
- Report share links you removed stay removed.
- A normal report still returns the website it should. Do not send a crafted filter to a production instance.

## Compromise response

If a share token or an account you do not trust could reach reports while a vulnerable build was running, preserve the web and database logs before they rotate. Look for report requests whose filter objects contain a `prefix` or `column` value. A query that read another website's rows is the outcome the record describes. Deploying the fix stops that path. It does not show whether a query already ran, and it does not undo a row that was changed. Rotate a credential that lived in the database.

## Sources

- [CVE-2026-138445][cve] — VulnCheck, published 2026-11-29. CVSS 4.0 9.4 and CVSS 3.1 9.9. Through 3.5.0. No fixed release named.
- [Commit `98937e7`][commit] — 2026-11-25. Object filters keep only operator and value.
- [Maintainer advisory][advisory] — published 2026-12-03; identifies v3.5.1 as fixed.
- [Umami v3.5.1][rel351] — published 2026-12-02.
- [Umami v3.5.0][rel] — published 2026-11-12. Still the latest tag on 2026-11-30, and it does not contain the commit.
- [CISA KEV JSON][kev] — catalog 2026.11.30, checked 2026-11-30. Not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-138445
[commit]: https://github.com/umami-software/umami/commit/98937e71bd776a44c58190051a58cdac811a5daf
[advisory]: https://github.com/umami-software/umami/security/advisories/GHSA-4c59-5rxv-66rp
[rel351]: https://github.com/umami-software/umami/releases/tag/v3.5.1
[rel]: https://github.com/umami-software/umami/releases/tag/v3.5.0
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
