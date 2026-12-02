# WordPress: three plugins, a script in a page and a query with no login

**Last updated:** 2026-12-02 (America/New_York)

[Main WordPress summary](../black-october-2026.md#wordpress-three-plugins-a-script-in-a-page-and-a-query-with-no-login) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Three plugin flaws were published on 2026-12-01 and 2026-12-02. None has a fixed release. None is the [WP Rocket](wordpress-wp-rocket.md) flaw or the [WP Remote Users Sync](wordpress-wprus.md) flaw.

**Patchstack rates [CVE-2026-141091](https://www.cve.org/CVERecord?id=CVE-2026-141091) CVSS 3.1 9.3 Critical.** Patchstack is the CNA. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:L`. Seamless Donations, through **5.3**, has a blind SQL injection that needs no login. Patchstack's page says no official patch is available. The record was published 2026-12-01 at 10:04 UTC. NVD has not scored it.

**Wordfence rates [CVE-2026-111319](https://www.cve.org/CVERecord?id=CVE-2026-111319) and [CVE-2026-136486](https://www.cve.org/CVERecord?id=CVE-2026-136486) CVSS 3.1 7.2 High.** Wordfence is the CNA for both. The vector on both is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N`. AForms through **2.2.8** stores a script from the order form, and the nonce the check wants is printed on any page that contains the form, so a visitor who is not logged in can read it. Widgetize Pages Light through **3.0** stores a script from `sbm_title`, and Wordfence says it runs in an administrator's browser when that dialog opens. Both records were published 2026-12-02 at 03:27 UTC. Neither record names a fixed version. NVD has not scored them.

A fourth Wordfence record the same morning, [CVE-2026-116526](https://www.cve.org/CVERecord?id=CVE-2026-116526), is also 7.2, in Open Links In New Tab through 1.2.0. Wordfence says the first comment from a new commenter waits for approval on a default site, so this guide does not treat it as the same case.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02) for any of the three. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Seamless Donations reported | 2026-11-27; time unknown | Patchstack credits Erdem Özyol. [Page][ps] |
| **Seamless Donations published** | **2026-12-01; time/TZ unknown** | CVE-2026-141091. CVSS 3.1 9.3. No patch. |
| **AForms and Widgetize Pages Light** | **2026-12-02 03:27 UTC** | CVE-2026-111319 and CVE-2026-136486. Both CVSS 3.1 7.2. No fixed version named. |

## Detection

The site runs Seamless Donations **5.3 or earlier**, AForms **2.2.8 or earlier**, or Widgetize Pages Light **3.0 or earlier**. Reading the installed version changes no state. A plugin whose version you cannot read is unknown, not safe. A plugin that is installed and not active is still there.

## Remediation

1. No fixed release is available for any of the three. Deactivate and delete the plugin until one is.
2. Seamless Donations is the one to remove first: the query needs no login.
3. For the two script flaws, removing the plugin removes the stored path. It does not remove a script already stored.

## Verification

- The plugin no longer appears under installed plugins.
- Do not submit the form or the parameter to test it.

## Compromise response

None of the three sources reports exploitation. Removing the plugin does not show whether a query already ran or a script was already stored. Review the database for rows you cannot account for, and review administrator sessions.

## Sources

- [Patchstack, Seamless Donations][ps] — published 2026-12-01. CVSS 3.1 9.3. Through 5.3. No official patch. CVE-2026-141091. Credit Erdem Özyol, reported 2026-11-27.
- [CVE-2026-141091](https://www.cve.org/CVERecord?id=CVE-2026-141091) — published 2026-12-01 10:04:19 UTC. Patchstack is the CNA. CVSS 3.1 9.3.
- [CVE-2026-111319](https://www.cve.org/CVERecord?id=CVE-2026-111319) — published 2026-12-02 03:27:47 UTC. Wordfence is the CNA. CVSS 3.1 7.2. AForms through 2.2.8.
- [CVE-2026-136486](https://www.cve.org/CVERecord?id=CVE-2026-136486) — published 2026-12-02 03:27:48 UTC. Wordfence is the CNA. CVSS 3.1 7.2. Widgetize Pages Light through 3.0.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. None of the three is listed.

[ps]: https://patchstack.com/database/wordpress/plugin/seamless-donations/vulnerability/wordpress-seamless-donations-plugin-5-3-sql-injection-vulnerability
