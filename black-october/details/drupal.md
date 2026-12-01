# Drupal core: Field UI remote code execution

**Last updated:** 2026-11-30 (America/New_York)

[Main Drupal summary](../black-october-2026.md#drupal-core-field-ui-remote-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**SA-CORE-2026-014 / [CVE-2026-108097](https://www.cve.org/CVERecord?id=CVE-2026-108097): the Drupal Security Team (the vendor and CNA) rates it Critical, 19/25 (`AC:Basic/A:None/CI:All/II:All/E:Theoretical/TD:Default`).** The CNA record still has no CVSS score, and NVD has not scored it. CISA-ADP scored it CVSS 3.1 8.1 High on 2026-11-06, vector `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`, with Exploitation none. That is lower than Drupal's Critical, and the ADP score is not Drupal's. **CVE-2026-108097 is not in CISA KEV.** A related contributed-module advisory, **SA-CONTRIB-2026-218 (Entity List, [CVE-2026-108099](https://www.cve.org/CVERecord?id=CVE-2026-108099))**, is also rated Critical 19/25 by Drupal, was published the same day, and likewise has no CNA CVSS score. CISA-ADP scored that one 8.1 High on the same day. [SA-CORE-2026-014][sa-core] [SA-CONTRIB-2026-218][sa-el] [CVE-2026-108097][cve] [KEV][kev]

**What it is:** A remote code execution flaw in the core **Field UI** module (`field_ui`). Drupal says:

- It is "not directly exploitable with core alone, but multiple serious exploit paths exist with contributed modules."
- "At least one known exploit path does not require authentication."
- "Custom code may also expose the vulnerable functionality."

The advisory does not name the contributed modules. [SA-CORE-2026-014][sa-core]

**Worst case:** Unauthenticated code execution on the web server, which gives full read and write access to site data. The risk vector's confidentiality and integrity values are both "All".

**Exploit status (Drupal's E field):** "Theoretical", which Drupal defines as no public exploit code or documentation. The PSA warned that "exploits might be developed within hours or days". [PSA-2026-10-12][psa] Fortbridge later published a lab reconstruction (2026-10-18) that reaches file disclosure and command execution on 11.4.9 and fails on 11.4.10. The writer module in that lab is synthetic. Fortbridge says the only public contributed module that used the pattern was Entity List, already fixed, and that it found no other public module that writes request data into a `field_ui_table` row. That is public exploit research, not observed exploitation, and it does not change Drupal's score. [Fortbridge][fortbridge]

| Component | Affected | Fixed | Notes |
|---|---|---|---|
| Drupal core 11.4.x | 11.4.0 up to but not including 11.4.10 | **11.4.10** | |
| Drupal core 11.3.x | 11.0.0 up to but not including 11.3.19 | **11.3.19** | 11.2.x and older are end-of-life: **no fix** |
| Drupal core 10.6.x | 8.9.0 up to but not including 10.6.19 | **10.6.19** | 10.5.x and older, Drupal 8 and Drupal 9 are end-of-life: **no fix** |
| Drupal core 12 pre-release | 12.0.0-alpha1 up to but not including 12.0.0-rc1 | **12.0.0-rc1** | Pre-release. 12.0.0-beta2 fixes only the October flaw. |

**A second flaw shipped on November 18 and is not this one.** [SA-CORE-2026-017](https://www.drupal.org/sa-core-2026-017) / [CVE-2026-132165](https://www.cve.org/CVERecord?id=CVE-2026-132165): Drupal now rates it **Highly critical, 20/25** (`AC:Complex/A:None/CI:All/II:All/E:Exploit/TD:Uncommon`). The advisory's update says the Security Team received a report that it was exploited on live sites as early as **2026-11-19 19:00 UTC**. The earlier text was Critical, 18/25, with `E:Proof`. The CVE record is still reserved, so there is no CNA CVSS score. Under specific conditions the installer can be used to reinstall Drupal, and Drupal says that can take over the site or run code. **CISA added CVE-2026-132165 on 2026-11-24, federal due date 2026-11-27.** Ransomware use Unknown. Forensic triage is required. A web server that cannot write `settings.php` blocks some of the paths and not all of them. Affected is before **10.6.22**, 11.0.0 before **11.3.22**, and 11.4.0 before **11.4.13**. Those floors do not close the November 25 follow-up.

**A third flaw shipped on November 25, and last week's floors leave it in place.** [SA-CORE-2026-019](https://www.drupal.org/sa-core-2026-019) / [CVE-2026-136716](https://www.cve.org/CVERecord?id=CVE-2026-136716): Drupal rates it **Highly critical, 21/25** (`AC:Basic/A:None/CI:All/II:All/E:Exploit/TD:Uncommon`) and says **this is being exploited in the wild**. Certain sites in unusual or incomplete install states, including production sites, remain open to site takeover after SA-CORE-2026-017. The user interface does not show that state, and a site that is already compromised may no longer be in it. A site that already [secured the installer](https://www.drupal.org/docs/administering-a-drupal-site/security-in-drupal/securing-the-installer-installphp) is not vulnerable. Affected is before **10.6.23**, 11.0.0 before **11.3.23**, and 11.4.0 before **11.4.14**. Drupal 11.2 and below, and 10.5 and below, are end of life and get no fix. The CVE record is now published and still has no CNA CVSS score. CISA-ADP scored it **CVSS 3.1 9.8 Critical** on 2026-11-27, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. That score is not Drupal's. **CISA added CVE-2026-136716 on 2026-11-27, federal due date 2026-11-30.** Ransomware use Unknown. Forensic triage is required. Installing the release is not enough: run `update.php`, because an update hook has to fix a site that is already in this state. Drupal Steward covers this flaw and SA-CORE-2026-017 for known attack vectors, and Drupal says to upgrade in case another vector is found. The upgrade does not undo a takeover that already happened. Drupal says to check logs for unexpected changes to or by the user 1 account, and to reset that account's password if the email is not one you control.
| Entity List (`entity_list`) | below 3.0.10 | **3.0.10** | SA-CONTRIB-2026-218 |

The affected range is the advisory's: `>= 8.9.0 < 10.6.19 || >= 11.0.0 < 11.3.19 || >= 11.4.0 < 11.4.10 || >= 12.0.0-alpha1 < 12.0.0-beta2`. [SA-CORE-2026-014][sa-core]

**CISA KEV:** Listed — [CVE-2026-132165](https://www.cve.org/CVERecord?id=CVE-2026-132165) added 2026-11-24, federal due date 2026-11-27, and [CVE-2026-136716](https://www.cve.org/CVERecord?id=CVE-2026-136716) added 2026-11-27, federal due date 2026-11-30. Ransomware use Unknown for both. Forensic triage is required for both. [CVE-2026-108097](https://www.cve.org/CVERecord?id=CVE-2026-108097) and [CVE-2026-108099](https://www.cve.org/CVERecord?id=CVE-2026-108099), the October Field UI flaws, are not listed. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory (read-only)](#inventory-read-only)
  - [Logs and site review](#logs-and-site-review)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private discovery or report | Unknown date | Reported by Drew Webber (Drupal Security Team) and Octavio Galland. Entity List was also reported by Lee Rowlands and Dave Long. [SA-CORE-2026-014][sa-core] [SA-CONTRIB-2026-218][sa-el] |
| PSA-2026-10-12 pre-announcement | 2026-10-12 (RSS pubDate 16:10:00 +0000) | Announced a core release window of **2026-10-14 16:00–21:00 UTC**, rated Critical 19/25. The PSA's vector (`AC:Complex/…/TD:All`) differs from the final advisory's (`AC:Basic/…/TD:Default`). [PSA][psa] [PSA RSS][psa-rss] |
| Entity List 3.0.10 released | 2026-10-14 15:59:07 UTC | Timestamp from Drupal's release-history feed. [Release history][rh-el] |
| **Public announcement:** SA-CORE-2026-014 | **2026-10-14** (page date). RSS pubDate 16:10:00 +0000 | The RSS timestamp may reflect when the page was created rather than when it was published. It falls inside the announced window. [SA-CORE-2026-014][sa-core] [Core RSS][core-rss] |
| Drupal 11.4.10, 10.6.19 and 11.3.19 released | 2026-10-14 16:16:25, 16:42:50 and 17:10:26 UTC | Labelled "Security update" in the release-history feed. [Release history][rh-core] |
| SA-CONTRIB-2026-218 (Entity List) published | 2026-10-14 (RSS pubDate 17:26:14 +0000) | Critical 19/25. [SA-CONTRIB-2026-218][sa-el] [Contrib RSS][contrib-rss] |
| Drupal 12.0.0-beta2 released | 2026-10-14 21:57:42 UTC | Fixes the 12.x pre-release line. [Release history][rh-core] |
| BleepingComputer coverage | 2026-10-17 | Secondary. [BleepingComputer][bc] |
| Follow-up bug-fix releases 11.4.11, 11.3.20 and 10.6.20 | 2026-10-21 | Not security releases. Being on these versions also includes the fix. [Release history][rh-core] |
| CVE records published | 2026-10-30 03:09:50 UTC (CVE-2026-108099) and 03:09:55 UTC (CVE-2026-108097) | Drupal CNA. Neither record includes a CVSS score. Affected bounds match the advisories. [CVE-2026-108097][cve] [CVE-2026-108099][cve099] |
| CISA-ADP score | 2026-11-06 | CVSS 3.1 8.1 High on both records. Exploitation none. Drupal's 19/25 Critical is unchanged. |
| CISA KEV, October flaws | Not listed | Catalog 2026.11.24 checked on 2026-11-24. CVE-2026-108097 and CVE-2026-108099 are not listed. [KEV][kev] |
| **CISA KEV, installer flaw** | **2026-11-24; catalog released 17:47:46 UTC** | CVE-2026-132165 added. Federal due date 2026-11-27. Ransomware use Unknown. Forensic triage required. |
| **Installer follow-up** | **2026-11-25; time/TZ unknown** | SA-CORE-2026-019. Highly critical, 21/25. Drupal says it is exploited. Fixed in 11.4.14, 11.3.23, and 10.6.23. Run `update.php`. [SA-CORE-2026-019][sa-019] |
| **CISA KEV, installer follow-up** | **2026-11-27; catalog released 18:03:12 UTC** | CVE-2026-136716 added. Federal due date 2026-11-30. Ransomware use Unknown. Forensic triage required. CISA-ADP scored it CVSS 3.1 9.8 the same day. [KEV][kev] |
| Drupal 12.0.0-rc1 | 2026-11-27 18:14 UTC | The release notes say it fixes the vulnerabilities in 12.0.0-beta2, including SA-CORE-2026-017, SA-CORE-2026-018, and SA-CORE-2026-019. Pre-release. [Release](https://www.drupal.org/project/drupal/releases/12.0.0-rc1) |
| **Last updated** | **2026-11-30 (America/New_York)** | The 12.x floor is now 12.0.0-rc1. |
| Exploitation evidence | Lab reconstruction published 2026-10-18; no in-the-wild exploitation reported | Fortbridge rebuilt the chain on 11.4.9 with a synthetic writer module and says it fails on 11.4.10. Drupal's E field remains "Theoretical". [Fortbridge][fortbridge] |

## Detection

### Inventory (read-only)

Run these from the Drupal project root, as the deploy user, against each environment (production, staging, and any multisite). They only read data. They were not run on a real site.

```sh
composer show drupal/core drupal/core-recommended 2>/dev/null | grep -E '^(name|versions)'
composer show drupal/entity_list 2>/dev/null | grep -E '^(name|versions)'
vendor/bin/drush status --field=drupal-version
vendor/bin/drush pm:list --status=enabled --filter=field_ui
vendor/bin/drush pm:list --status=enabled --filter=entity_list
```

- Core below the fixed version for its branch: vulnerable. An end-of-life branch is vulnerable and **has no fix**.
- If `field_ui` is **not** enabled, Drupal's mitigation is already in place for CVE-2026-108097. You still need to upgrade.
- If `entity_list` is enabled and below 3.0.10, the site is affected by CVE-2026-108099 **independently of core**.
- Drupal does not name the contributed modules that create exploit paths, so you cannot rule out exposure from your module list. Treat every affected core version as vulnerable.

### Logs and site review

Drupal has published no IOCs. These read-only checks look for signs of compromise rather than proving exploitation:

```sh
vendor/bin/drush watchdog:show --count=200 --severity=Error
vendor/bin/drush sql:query "SELECT name, created, access FROM users_field_data ORDER BY created DESC LIMIT 20"
```

- Review web server access logs from **2026-10-12** onward for unusual requests to Field UI admin routes (`/admin/structure/.../fields` and display pages), especially from anonymous clients.
- Look for new administrator accounts, changed field or display configuration, and new PHP files under `sites/*/files` or the web root.
- Finding nothing proves nothing. Fortbridge's lab uses a synthetic writer module; it is not a list of indicators for a real module.

## Remediation

1. **Update core** to **11.4.14**, **11.3.23**, or **10.6.23**, or to **12.0.0-rc1** on the pre-release line. 12.0.0-beta2 fixes only the October flaw. The November floors include the October Field UI fix, the November 18 installer fix, and the November 25 follow-up. Use your normal Composer workflow (`composer update drupal/core* --with-all-dependencies`). Then run `drush updatedb` (or `update.php`) and `drush cache:rebuild`. The November 25 hook does not run until that step, so a code-only deploy leaves a site in the affected install state open. [SA-CORE-2026-019][sa-019] [SA-CORE-2026-014][sa-core]
2. **Update Entity List** to **3.0.10** if it is installed. A core-only update leaves CVE-2026-108099 open. [SA-CONTRIB-2026-218][sa-el]
3. **Temporary mitigation:** uninstall Field UI (`drush pm:uninstall field_ui`) until you can update. Drupal says this "will provide protection while sites are updated". Field UI provides the admin screens for managing fields. Re-enable it after patching if your site builders need it. Uninstalling it is a state change, so do it in your normal change process. [SA-CORE-2026-014][sa-core]
4. **End-of-life sites** (Drupal 8 and 9, 10.5 and older, 11.2 and older) get no fix. Upgrade to a supported branch, and uninstall `field_ui` in the meantime.
5. Drupal Steward protects against "some known attack vectors" but not all. It does not replace the update. [SA-CORE-2026-014][sa-core]

**Rollback caution:** Restoring an older code base or container image reintroduces the flaw. Database backups taken before the update are fine to keep, but do not restore code older than the fixed release.

## Verification

- `composer show drupal/core` and `drush status --field=drupal-version` report a fixed version in **every** environment and multisite. `composer show drupal/entity_list` reports 3.0.10 or later where installed.
- `drush updatedb:status` shows no pending updates.
- If you used the mitigation, `drush pm:list --status=enabled --filter=field_ui` returns nothing.
- Benign functional check: log in as an administrator on a non-production copy and confirm that the field-management and display pages (if `field_ui` is re-enabled) and Entity List pages work. Do not attempt exploit paths.

## Compromise response

- If an affected, internet-facing site had `field_ui` enabled from 2026-10-14 until it was patched, review it for compromise. Assume that sites using unknown contributed or custom code may have been exposed.
- Look for webshells and modified PHP files: compare the code base with a clean Composer install. Also look for new users and roles, changed configuration (`drush config:status`), and unexpected cron or queue items.
- Rotate secrets that the web server can read, such as database credentials, `settings.php` hash salt, API keys and SMTP credentials. Invalidate sessions.
- If compromise is confirmed, rebuild from clean code and a known-good database backup.

## Sources

- [SA-CORE-2026-014][sa-core]: rating, affected and fixed versions, exploit paths, mitigation, credits.
- [SA-CONTRIB-2026-218][sa-el]: the Entity List rating and fix.
- [PSA-2026-10-12][psa]: release window and pre-announcement rating.
- Drupal release-history feeds for [core][rh-core] and [Entity List][rh-el], and Drupal.org RSS for [core][core-rss], [contrib][contrib-rss] and [PSA][psa-rss] advisories: release and publication timestamps.
- [CVE-2026-108097][cve] and [CVE-2026-108099][cve099]: Drupal CNA records, published 2026-10-30, no CNA CVSS score. CISA-ADP scored both CVSS 3.1 8.1 High on 2026-11-06, Exploitation none. NVD has not added its own score.
- [SA-CORE-2026-019][sa-019] — 2026-11-25. Highly critical, 21/25. CVE-2026-136716. Exploited. Fixed in 11.4.14, 11.3.23, and 10.6.23. Run `update.php`.
- [CISA KEV feed][kev] — catalog 2026.11.27, released 2026-11-27T18:03:12.5733Z, checked 2026-11-27. CVE-2026-132165 added 2026-11-24, due 2026-11-27. CVE-2026-136716 added 2026-11-27, due 2026-11-30. CVE-2026-108097 and CVE-2026-108099 are not listed.
- Secondary: [BleepingComputer][bc].

[sa-core]: https://www.drupal.org/sa-core-2026-014
[sa-019]: https://www.drupal.org/sa-core-2026-019
[sa-el]: https://www.drupal.org/sa-contrib-2026-218
[psa]: https://www.drupal.org/psa-2026-10-12
[fortbridge]: https://fortbridge.co.uk/research/cve-2026-108097-deep-dive-turning-a-drupal-field-ui-callback-into-rce/
[core-rss]: https://www.drupal.org/security/rss.xml
[contrib-rss]: https://www.drupal.org/security/contrib/rss.xml
[psa-rss]: https://www.drupal.org/security/psa/rss.xml
[rh-core]: https://updates.drupal.org/release-history/drupal/current
[rh-el]: https://updates.drupal.org/release-history/entity_list/current
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-108097
[cve099]: https://www.cve.org/CVERecord?id=CVE-2026-108099
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[bc]: https://www.bleepingcomputer.com/news/security/drupal-patches-critical-rce-flaws-warns-exploits-may-emerge-soon/
