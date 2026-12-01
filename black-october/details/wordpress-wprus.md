# WordPress: WP Remote Users Sync overwrites a password

**Last updated:** 2026-12-01 (America/New_York)

[Main WP Remote Users Sync summary](../black-october-2026.md#wordpress-wp-remote-users-sync-overwrites-a-password) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 Wordfence published [CVE-2026-124997](https://www.cve.org/CVERecord?id=CVE-2026-124997). Wordfence is the CNA and rates it **CVSS 3.1 9.8 Critical**. The vector on the record is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. NVD's description says the Password sync action's `handle_notification()` finds the target user by login name only and then calls `wp_set_password()`. It does not check that the account on the sending site is the same person, or what role it has. A Subscriber on one site in the sync group can push a password change and overwrite the password of an Administrator on a connected site who has the same login name.

The plugin's own 2.4.0 notes, released before this record, describe the same check. 2.4.0 rejects an incoming action for an existing user when the sender's username or identifying email address does not match, and it says that covers passwords. The current release is **2.4.1**, last updated 2026-11-29 04:09 GMT. Its notes do not name the CVE. 2.4.1's notes are cookie handling, settings sanitization, and the translation domain. The record says through **2.3.0** is affected and does not name the fixed version. This guide uses 2.4.0 as the floor because that is the release whose notes add the check the record says was missing.

The plugin only does this between sites an administrator has already connected. A site that does not run WP Remote Users Sync, or that does not enable the Password action, is outside the path the record describes. This is not [Give Peer-to-Peer](give-peer-to-peer.md).

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). Wordfence does not report exploitation on the record this guide read. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| 2.4.0 released | 2026-11-29 04:09 GMT is the plugin's last-updated time for 2.4.1; the 2.4.0 tag date is not separately printed | The notes add the username-and-email check on incoming actions, including passwords. [Plugin][plugin] |
| **Public announcement** | **2026-12-01 06:17 UTC** | NVD published CVE-2026-124997. Wordfence is the CNA. CVSS 3.1 9.8. Through 2.3.0. |

## Detection

Read the installed version of `wp-remote-users-sync`. **2.3.0 and earlier** is the range the record names. **2.4.0 and later** is the release whose notes add the check. The wordpress.org directory lists **2.4.1** as the current stable tag. A site that has the plugin installed and has not connected another site has the code and not the path. Reading the version changes no state.

## Remediation

1. Update WP Remote Users Sync to **2.4.0 or later** on every connected site. The current release is **2.4.1**. The plugin says every connected site has to run the same version.
2. Until that version is running, turn off the Password action between sites, or close public registration on a site that can send a Password action. A Subscriber has to exist on the sending site with the same login name as the account being overwritten.

## Verification

- Every connected site reports **2.4.0 or later**.
- Do not send a Password action to test it.

## Compromise response

The record does not report exploitation. The update does not show whether a password was already overwritten, and it does not put the old password back. If a connected site ran 2.3.0 or earlier with Password sync on, reset the password of any account whose login name also exists on another site in the group, and review sessions for that account.

## Sources

- [CVE-2026-124997](https://www.cve.org/CVERecord?id=CVE-2026-124997) — NVD published 2026-12-01. Wordfence is the CNA. CVSS 3.1 9.8. Through 2.3.0. `handle_notification()` in the Password sync action.
- [WP Remote Users Sync on wordpress.org][plugin] — stable tag 2.4.1, last updated 2026-11-29 04:09 GMT. 2.4.0 notes reject an incoming action when the username or identifying email does not match, and name passwords.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, checked 2026-12-01. Not listed.

[plugin]: https://wordpress.org/plugins/wp-remote-users-sync/
