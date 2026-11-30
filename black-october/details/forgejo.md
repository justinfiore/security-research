# Forgejo: an unverified address becomes the primary email

**Last updated:** 2026-11-29 (America/New_York)

[Main Forgejo summary](../black-october-2026.md#forgejo-an-unverified-address-becomes-the-primary-email) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**MITRE rates [CVE-2026-138408](https://www.cve.org/CVERecord?id=CVE-2026-138408) CVSS 3.1 7.7 High.** The vector is `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:N/I:H/A:N`. A signed-in user sets an unverified secondary address as the primary email when `[service] REGISTER_EMAIL_CONFIRM` is on. The web UI hides the button for an unverified address. The backend `POST /user/settings/account/email` handler and `MakeEmailAddressPrimary` did not check that the address was activated. Forgejo's OpenID Connect provider then sets `email_verified` from whether the user account is active, not from whether the primary address was confirmed. A relying party that matches accounts by a verified email can grant that account to the wrong person. The record says 9.0.0 before 15.0.12 and 16.0.0 before 17.0.2 are affected. The fixes are **15.0.12** and **17.0.2**, both released 2026-11-18. Forgejo says v16 reached end of life on 2026-10-29 and gets no patch, so a v16 install moves to 17.0.2.

The same two builds fix four more issues that have no CVE and no score. The one with the widest reach is the SSH key check. When Forgejo's own SSH server is on (`[server].START_SSH_SERVER = true`) and the database is SQLite, the public key was matched with a case-insensitive `LIKE`. Forgejo's release notes say someone who has a target user's public key can build another key that matches it that way in under a minute on a desktop, and that a crafted client can then log in as that user. OpenSSH itself rejects that key. The fix matches the fingerprint exactly and then checks the key text. The other three are narrower: a crafted commit could be shown with the wrong diff, `/tree-list` listed files to a user without code-reader access, and `/activities/feeds` and `/heatmap` returned data outside a token's scope. None of the four has a published score, so this guide does not assign one.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-29). The release notes do not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| v16 end of life | 2026-10-29; time/TZ unknown | No security patch for v16. Move to v17. [Security announcement][ann] |
| **Fix released** | **2026-11-18 18:28:10 UTC** | v15.0.12 at 18:28:10 UTC. v17.0.2 at 18:33:02 UTC. [Releases][rel] |
| **Public announcement** | **2026-11-29 17:55:09 UTC** | MITRE published [CVE-2026-138408][cve]. CVSS 3.1 7.7. The release notes are November 18. |
| **Last updated** | **2026-11-29 (America/New_York)** | New item. |

## Detection

Read the running version. **15.0.12 or later** on the 15 line, and **17.0.2 or later** on the 17 line, contain the fix. Anything on v16 is inside it, because that line gets no patch. An install below 9.0.0 is outside the record's range.

The email flaw needs `[service] REGISTER_EMAIL_CONFIRM` on, and it matters where another service trusts Forgejo's `email_verified` claim. The SSH flaw needs Forgejo's own SSH server on and a SQLite database. An install that uses OpenSSH and PostgreSQL or MariaDB is outside that second one. A version you cannot read is unknown, not safe.

## Remediation

1. Upgrade the 15 line to **15.0.12 or later**, and the 17 line to **17.0.2 or later**. Move a v16 install to **17.0.2**. Forgejo says v16 gets no patch.
2. Restart Forgejo after the upgrade.
3. On a service that logs users in through Forgejo, review accounts whose email changed to an address that was never confirmed.

## Verification

The running binary reports **15.0.12 or later**, or **17.0.2 or later**. A v16 version is not fixed. Do not send a forged login to a production instance to test it.

## Compromise response

An account whose primary email was changed to an unverified address may already have been accepted by a relying party. The upgrade does not undo that. Check the relying party's accounts for an email that was never confirmed, and sign those sessions out. Where Forgejo's own SSH server is on and the database is SQLite, review SSH logins from before the upgrade. The release notes do not name a log line for either flaw.

## Sources

- [CVE-2026-138408][cve] — MITRE, published 2026-11-29 17:55:09 UTC. CVSS 3.1 7.7 High (`CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:N/I:H/A:N`). 9.0.0 before 15.0.12, and 16.0.0 before 17.0.2. CWE-602.
- [v17.0.2 release notes][rn17] and [v15.0.12 release notes][rn15] — the email check, the SSH key match, the commit parser, `/tree-list`, and the feed and heatmap APIs. The SSH, commit, file-list, and feed fixes have no CVE and no score.
- [Forgejo releases][rel] — v15.0.12 published 2026-11-18 19:28:10 +01:00. v17.0.2 published 2026-11-18 19:33:02 +01:00.
- [Security announcement #63][ann] — patches for v15 LTS and v17 on November 18. v16 end of life 2026-10-29, no patch.
- [CISA KEV JSON feed][kev] — not listed (catalog 2026.11.27, checked 2026-11-29).

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-138408
[rn17]: https://codeberg.org/forgejo/forgejo/src/branch/forgejo/release-notes-published/17.0.2.md
[rn15]: https://codeberg.org/forgejo/forgejo/src/branch/forgejo/release-notes-published/15.0.12.md
[rel]: https://codeberg.org/forgejo/forgejo/releases
[ann]: https://codeberg.org/forgejo/security-announcements/issues/63
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
