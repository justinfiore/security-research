# Joomla: the file cache removes its own guard

**Last updated:** 2026-12-01 (America/New_York)

[Main Joomla summary](../black-october-2026.md#joomla-the-file-cache-removes-its-own-guard) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 the Joomla! Project published [20261201](https://developer.joomla.org/security-centre/1158-20261201-core-php-object-injection-through-file-cache-guard-handling.html) and released Joomla **5.4.12** and **6.2.2**. The project, the CNA, rates [CVE-2026-133347](https://www.cve.org/CVERecord?id=CVE-2026-133347) **CVSS 4.0 9.4 Critical**. The vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`. The record was published 2026-12-01. NVD has not scored it.

The file cache storage stripped every occurrence of its protection header out of cached data, instead of only the leading one. The advisory says that leads to PHP object injection. The exploit type on the advisory is PHP Object Injection / RCE. The project's own ratings are Impact Critical, Severity Moderate, and Probability Moderate. Affected versions are **1.5.0 through 5.4.11** and **6.0.0 through 6.2.1**. The fixes are **5.4.12** and **6.2.2**. Joomla 3 and Joomla 4 are inside the affected range and get no release of their own. Nicolas Markitanis reported it on 2026-11-25.

The advisory does not say whether the attacker needs a login beyond the score's High privileges, or which cached value has to be reached. The vector's privileges are High. The workaround is to use a cache handler other than File, in Global Configuration. The advisory does not report exploitation.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). The advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Reported | 2026-11-25; time/TZ unknown | Nicolas Markitanis. [Advisory][sa] |
| **Public announcement** | **2026-12-01; time/TZ unknown** | Advisory 20261201. CVSS 4.0 9.4. Fixed in 5.4.12 and 6.2.2. [Release][rel] |
| **Last updated** | **2026-12-01 (America/New_York)** | New item. |

## Detection

Read the Joomla version from System, Maintenance, then the Joomla version line. **5.4.12** and **6.2.2** are the fixed releases. Anything from **1.5.0 through 5.4.11**, or **6.0.0 through 6.2.1**, is inside the range, including Joomla 3 and Joomla 4, which have no fixed release of their own. Reading the version changes no state. A version you cannot read is unknown, not safe.

The workaround is the cache handler, not the cache switch. A site that still uses the File cache handler is inside the advisory's workaround condition. A site that has switched System Cache off has not taken the workaround the advisory names.

## Remediation

1. Update Joomla 5 to **5.4.12** and Joomla 6 to **6.2.2**. In the backend, System, Update, Joomla. Make a backup first. The release announcement says to update immediately.
2. A Joomla 4 site goes to 4.4 first and then to 5.4.12. Joomla 3 and Joomla 4 have no release of their own for this flaw.
3. If the site cannot be updated yet, change the Cache Handler to something other than File, in Global Configuration. That is the workaround the advisory gives. Turning System Cache off is not that workaround.
4. The update does not show whether an object was already injected.

## Verification

- The backend reports 5.4.12 or 6.2.2.
- If the site is still below that, the Cache Handler is not File.
- Do not write a crafted cache entry to test the flaw.

## Compromise response

The advisory does not report exploitation. Updating does not show whether cached data was already rewritten. Review administrator accounts and unexpected PHP files under the site root if the site ran an affected version with the File cache handler.

## Sources

- [Joomla advisory 20261201][sa] — published 2026-12-01. Impact Critical, Severity Moderate, Probability Moderate. Versions 1.5.0–5.4.11 and 6.0.0–6.2.1. Fixed in 5.4.12 and 6.2.2. Workaround: a cache handler other than File. Reported 2026-11-25 by Nicolas Markitanis.
- [Joomla 6.2.2 and 5.4.12 release][rel] — created 2026-12-01. "This is an important security release and you should update immediately."
- [CVE-2026-133347](https://www.cve.org/CVERecord?id=CVE-2026-133347) — published 2026-12-01. The Joomla! Project is the CNA. CVSS 4.0 9.4, vector `CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`. CWE-502. NVD has not scored it.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Not listed.

[sa]: https://developer.joomla.org/security-centre/1158-20261201-core-php-object-injection-through-file-cache-guard-handling.html
[rel]: https://www.joomla.org/announcements/release-news/joomla-6-2-2-5-4-12-security-release.html
