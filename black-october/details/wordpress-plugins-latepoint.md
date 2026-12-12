# WordPress plugins: LatePoint vulnerabilities

**Last updated:** 2026-12-12 (America/New_York)

[Main plugin summary](../black-october-2026.md#wordpress-plugins-latepoint-customer-account-takeover) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

One plugin, two CVEs. It is not the [November 7 upload and role-deletion pair](wordpress-plugins-nov7.md), the [four plugins from November 6](wordpress-plugins-nov6.md), or the [core upgrade-window](wordpress-upgrade-window.md) flaw. A site is affected only if LatePoint is installed.

**[CVE-2026-118066](https://www.cve.org/CVERecord?id=CVE-2026-118066): Wordfence rates LatePoint through 5.7.6 CVSS 3.1 7.3 High.** The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:L`. Wordfence is the CNA. NVD has not scored it. The query builder treats the literal strings `IS NULL` and `IS NOT NULL` as SQL operators and concatenates them, instead of binding them as a value. A logged-out caller can send `params[password_reset_token]=IS NOT NULL` to the public password-change route. That matches every customer who has a reset token and resolves to the lowest-id customer, then overwrites that customer's password. Wordfence says the same request pattern on the public booking route returns a name and email, and that the caller can start the password-reset window themselves. When the site uses WordPress users as customers, the linked subscriber or customer-role account is taken over too. That is a LatePoint customer, not a WordPress administrator.

**[CVE-2026-136052](https://www.cve.org/CVERecord?id=CVE-2026-136052): Wordfence rates LatePoint through 5.7.10 CVSS 3.1 7.2 High.** This unauthenticated stored cross-site scripting flaw allows an attacker to inject web script into pages that runs when a user views an injected page. Wordfence names **5.7.11** as the fixed version.

Wordfence's CVE-2026-118066 page was publicly published on 2026-11-06. The NVD record is 2026-11-07. Wordfence says the fix is **5.7.7**. The WordPress.org directory, read 2026-11-07, offered **5.7.8**, updated 2026-11-03, with 100,000+ active installs. The 5.7.7 changelog (November 2) says "Hardened the security of the plugin" and credits Wordfence. The 5.7.8 changelog (November 3) says "Addressed a security bug" and credits Wordfence again. Neither changelog names CVE-2026-118066, and neither says which note is this flaw. For CVE-2026-136052, Wordfence says **5.7.11** is fixed.

**CISA KEV:** Neither CVE is listed (checked 2026-12-12). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| 5.7.6 published | 2026-10-26; time/TZ unknown | Last affected version Wordfence names. Its own changelog says "Hardened the security of the plugin" and does not name this CVE. |
| 5.7.7 published | 2026-11-02; time/TZ unknown | Wordfence's patched version. Changelog: hardened, props to Wordfence. Does not name the CVE. |
| 5.7.8 published | 2026-11-03 11:47 GMT | Directory version at the 2026-11-07 check. Changelog: "Addressed a security bug. Props to WordFence." Does not say this is a second flaw. |
| Wordfence page: CVE-2026-118066 | 2026-11-06; time/TZ unknown | Publicly published. CVSS 3.1 7.3 High. [Wordfence][wf] |
| NVD record | 2026-11-07; time/TZ unknown | NVD says it is not prioritizing enrichment. The CVE.org page was still Reserved when read the same day. |
| Wordfence page: CVE-2026-136052 | 2026-12-03; time/TZ unknown | Publicly published. CVSS 3.1 7.2 High; fixed in 5.7.11. [Wordfence][wf-xss] |

## Detection

On a trusted copy of the site, read the installed version. Do not run this on a host you suspect is compromised; read the files from a snapshot instead.

```sh
wp plugin list --fields=name,status,version --format=csv
```

If WP-CLI is not available, read the `Version:` line in `wp-content/plugins/latepoint/latepoint.php`.

| Plugin | Slug | CVE | Affected | Fixed |
|---|---|---|---|---|
| LatePoint | `latepoint` | CVE-2026-118066 | through 5.7.6 | 5.7.7 or later |
| LatePoint | `latepoint` | CVE-2026-136052 | through 5.7.10 | 5.7.11 or later |

A plugin that is installed and inactive can still be reachable if its code loads. A site without LatePoint is outside this entry. An install on 5.7.7 is at the floor Wordfence names for CVE-2026-118066, but CVE-2026-136052 requires 5.7.11 or later.

## Remediation

1. Update LatePoint to **5.7.11 or later** to fix both CVEs. For CVE-2026-118066 alone, Wordfence's named floor remains **5.7.7 or later**.
2. The update does not restore a customer password already overwritten, and it does not restore a linked WordPress user's password.
3. Wordfence does not list a configuration workaround. Taking the public booking pages offline is a containment step, not a fix.

## Verification

- `wp plugin get latepoint --field=version` prints 5.7.11 or later.
- Load the site's front page and the booking page. Do not send the `IS NOT NULL` request the advisory describes.

## Compromise response

No source publishes an indicator or a confirmed compromise.

- Look for a LatePoint customer whose password changed without a matching reset email, and for a booking account you do not recognize.
- When the site uses WordPress users as customers, the linked account is a subscriber or a customer role, not an administrator. A new administrator is a different incident.
- Reset the password of any customer account that changed during the window the site was on 5.7.6 or earlier. The update does not do that.

## Sources

- [Wordfence, LatePoint][wf] — CVE-2026-118066, CVSS 3.1 7.3 High, through 5.7.6, fixed in 5.7.7. Publicly published 2026-11-06. Researcher Jakub Herman.
- [Wordfence, LatePoint stored XSS][wf-xss] — CVE-2026-136052, CVSS 3.1 7.2 High, through 5.7.10, fixed in 5.7.11. Publicly published 2026-12-03. Researcher Santh.
- [NVD, CVE-2026-118066](https://nvd.nist.gov/vuln/detail/CVE-2026-118066) — published 2026-11-07. NVD has not scored it and says enrichment is not scheduled. CNA is Wordfence.
- [LatePoint on WordPress.org](https://wordpress.org/plugins/latepoint/) — version 5.7.8, updated 2026-11-03 11:47 GMT, with 100,000+ active installs when read 2026-11-07. The 5.7.7 and 5.7.8 changelogs credit Wordfence and do not name CVE-2026-118066.
- [CVE-2026-118066](https://www.cve.org/CVERecord?id=CVE-2026-118066) and [CVE-2026-136052](https://www.cve.org/CVERecord?id=CVE-2026-136052) — published CVE records.

[wf]: https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/latepoint-2/appointment-booking-plugin-576-unauthenticated-authentication-bypass-via-account-takeover-via-is-not-null-sentinel-in-password-reset-token-parameter
[wf-xss]: https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/latepoint-2/appointment-booking-plugin-latepoint-calendar-scheduling-for-wordpress-5710-unauthenticated-stored-cross-site-scripting
