# Django: Django4Shell - a raster field writes a file, and a lookup runs SQL

**Last updated:** 2026-12-02 (America/New_York)

[Main Django summary](../black-october-2026.md#django-django4shell---a-raster-field-writes-a-file-and-a-lookup-runs-sql) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-02 the Django project issued [security releases 6.1.4, 6.0.11, and 5.2.20](https://www.djangoproject.com/weblog/2026/dec/02/security-releases/). The announcement is by Jacob Walls. Django rates two of the seven issues **high** under its own policy, one moderate, and four low. The CVE record, whose CNA is the Django Software Foundation, scores the two high issues differently from that policy word.

[CVE-2026-132092](https://www.cve.org/CVERecord?id=CVE-2026-132092) is the SQL injection. The record scores it **CVSS 3.1 9.8 Critical** and **CVSS 4.0 9.3 Critical**. The 3.1 vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. Django's release notes still call it high. The two ratings disagree, and both stay visible. The `range` and `in` lookups inject SQL when a query uses an alias or a key transform that contains a percent sign. The `range` case also needs more than two right-hand values, which the lookup should not have been given. The `in` case needs a bilateral transform. The record was published 2026-12-02 at 13:21 UTC, and its timeline says the security release was issued 2026-12-02 at 07:00 UTC. NVD has not scored it.

[CVE-2026-124827](https://www.cve.org/CVERecord?id=CVE-2026-124827) is the file write. The record scores it **CVSS 3.1 8.8 High** and **CVSS 4.0 8.7 High**. The 3.1 vector is `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`. The researcher who reported it, Mohammed Fathy, calls it Django4Shell. The Hacker News printed a 9.0 score for it. That number is not the record's score, and Django's own word is high. Assigning a raster data definition to `RasterField` with a user-controlled `name` and a non-default driver makes GDAL write a file where the caller chooses. Depending on the driver, that write can run code. `RasterField` is only implemented on PostGIS, and it falls back to a `CharField` form field, so a model that puts the field in the admin, a `ModelForm`, or a writable serializer reaches it by default. Geometry fields are not affected. The record was published 2026-12-02 at 13:20 UTC. NVD has not scored it.

Both affect **6.1 before 6.1.4, 6.0 before 6.0.11, and 5.2 before 5.2.20**. Django says the unsupported 5.1, 5.0, and 4.2 series were not evaluated and may also be affected, and it issued no release for them. The other five issues in the same releases are below the line this collection adds for: [CVE-2026-115868](https://www.cve.org/CVERecord?id=CVE-2026-115868) is moderate, and [CVE-2026-125673](https://www.cve.org/CVERecord?id=CVE-2026-125673), [CVE-2026-119642](https://www.cve.org/CVERecord?id=CVE-2026-119642), [CVE-2026-127929](https://www.cve.org/CVERecord?id=CVE-2026-127929), and [CVE-2026-132809](https://www.cve.org/CVERecord?id=CVE-2026-132809) are low. The same three releases fix all seven.

The file write follows two earlier GeoDjango fixes. [CVE-2026-15307](https://www.cve.org/CVERecord?id=CVE-2026-15307), fixed August 4 in 6.0.8 and 5.2.17, covered spatial lookups. [CVE-2026-87890](https://www.cve.org/CVERecord?id=CVE-2026-87890), fixed October 6, was an incomplete fix for that one. Those versions are still affected by both December issues. Django does not present December's file write as a follow-up to the August fix. The Hacker News does.

The advisory does not report exploitation. Upwind, writing the same day, says it found no public proof of concept and no KEV listing for either CVE.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02) for either CVE. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| August GeoDjango fix | 2026-08-04; time/TZ unknown | CVE-2026-15307, fixed in 6.0.8 and 5.2.17. Those versions are still affected by the December issues. |
| October incomplete fix | 2026-10-06; time/TZ unknown | CVE-2026-87890. |
| **Public announcement and fix** | **2026-12-02 07:00 UTC** | The CVE record's timeline says the security release was issued at 07:00 UTC. 6.1.4, 6.0.11, 5.2.20. [Advisory][advisory] |
| CVE records | 2026-12-02 13:20 and 13:21 UTC | Django Software Foundation is the CNA. [CVE-2026-124827][filewrite], [CVE-2026-132092][sqli] |

## Detection

The running application is Django **6.1 before 6.1.4, 6.0 before 6.0.11, or 5.2 before 5.2.20**. Read the installed version. Do not infer it from the image tag. A container that bundles Django is still affected until the image is rebuilt. A version you cannot read is unknown, not safe.

The SQL injection is in core Django, and it still needs an alias or a key transform that contains a percent sign. The file write needs GeoDjango on PostGIS, a `RasterField`, and untrusted input that reaches it. A site with neither condition is still on a version Django says to upgrade.

## Remediation

1. Upgrade to **6.1.4, 6.0.11, or 5.2.20**, whichever matches the series you run, and restart the processes that imported Django. Rebuild any image that bundles it.
2. After the upgrade, `RasterField` defaults to not editable, so a `ModelForm` drops it unless you add it back. A `dict` or JSON string that names a non-default driver now raises `GDALException`. Wrap a trusted value in `GDALRaster`. The exception stops the file write. It does not stop a server-side request if untrusted input still reaches the field.
3. The `range` lookup now requires exactly two values. Code that passed more will error.
4. The cache fix does not clear responses already stored. Clear caches that used `UpdateCacheMiddleware` or `cache_page()` after the upgrade.
5. Django issued no release for 5.1, 5.0, or 4.2. Those series are unsupported.

## Verification

- Confirm the installed version is 6.1.4, 6.0.11, or 5.2.20, including inside images.
- Do not send a crafted raster definition or a percent-sign alias to test the fixes.

## Compromise response

The advisory does not report exploitation. The upgrade does not show whether a query already ran or a file was already written. Review web and application logs for raster assignments and for lookups whose aliases contain a percent sign, and check the filesystem for files you cannot account for where a raster driver can write.

## Sources

- [Django security releases, December 2, 2026][advisory] — Jacob Walls. 6.1.4, 6.0.11, and 5.2.20. Two high, one moderate, four low. CVE-2026-124827 and CVE-2026-132092 are the high issues.
- [Django 6.1.4 release notes](https://docs.djangoproject.com/en/6.1/releases/6.1.4/) — December 2, 2026. Same seven issues.
- [CVE-2026-132092][sqli] — published 2026-12-02 13:21:23 UTC. Django Software Foundation is the CNA. CVSS 3.1 9.8 and CVSS 4.0 9.3. The record's timeline says the release was issued 2026-12-02 07:00 UTC. NVD has not scored it.
- [CVE-2026-124827][filewrite] — published 2026-12-02 13:20:46 UTC. Django Software Foundation is the CNA. CVSS 3.1 8.8 and CVSS 4.0 8.7. NVD has not scored it.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Neither CVE is listed.

[advisory]: https://www.djangoproject.com/weblog/2026/dec/02/security-releases/
[sqli]: https://www.cve.org/CVERecord?id=CVE-2026-132092
[filewrite]: https://www.cve.org/CVERecord?id=CVE-2026-124827
