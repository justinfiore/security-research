# Databasement: a toast icon runs PHP

**Last updated:** 2026-12-09 (America/New_York)

[Main guide](../black-october-2026.md#databasement-a-toast-icon-runs-php)

**GitHub rates [GHSA-76f6-wp5v-23c2](https://github.com/David-Crty/databasement/security/advisories/GHSA-76f6-wp5v-23c2) Critical, CVSS 3.1 9.8.** The vector on that page is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The prose on the same page says High. The weaknesses it lists are CWE-94, CWE-862, and CWE-1336. The toast helper concatenated the icon into a Blade template and compiled it. The helper was public, so Livewire treated it as a client action. On one public page the caller needs no login. Elsewhere any role can reach it. The result is PHP as the application user. Databasement holds the key for the credentials it manages, so that reaches database passwords, SSH keys, and object-store secrets.

The advisory's own text disagrees with itself about the floor. The package box says affected **through 1.7.12** and patched in **1.7.13**. The summary says before **1.7.14**, and the patched-versions section says **1.7.14**. The release notes settle it. **v1.7.13**, published 2026-09-06, contains pull 605, which moves the helpers off the public API. **v1.7.14**, published 2026-09-07, is a second fix: it re-checks the invitation. Keep **1.7.14** as the security floor. The current release is **v1.12.0**, released 2026-12-09. [GitHub release][current-release]

VulDB's record for the same flaw, [CVE-2026-138223](https://www.cve.org/CVERecord?id=CVE-2026-138223), was published 2026-11-29 and scores CVSS 4.0 10.0 and CVSS 3.1 10.0, vector `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:X`. It says versions 1.7.0 through 1.7.12 are affected and 1.7.13 is unaffected, and it points at the same advisory and the same commit. It does not mention 1.7.14. The GitHub page says "No known CVE." Both refer to commit `713f71f`, which is inside the 1.7.13 tag. This guide treats **1.7.13** as the floor for the toast injection and **1.7.14** as the release the project tells you to install.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-11-30). The advisory does not say the flaw has been exploited. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Advisory published | 2026-09-07; time unknown | GitHub. Critical, CVSS 3.1 9.8. The page disagrees on 1.7.13 versus 1.7.14. [GHSA][ghsa] |
| v1.7.13 | 2026-09-06 22:39:41 UTC | Contains the toast-helper fix, pull 605, commit `713f71f`. [v1.7.13][v13] |
| v1.7.14 | 2026-09-07 08:29:03 UTC | Re-checks the invitation. The advisory's prose names this as the floor. [v1.7.14][v14] |
| **Public announcement of the CVE** | **2026-11-29 12:15:20 UTC** | VulDB. CVSS 4.0 10.0. Names 1.7.13 as unaffected. [CVE][cve] |
| Current release | 2026-12-09; time not stated | v1.12.0. Past the 1.7.14 security floor. [GitHub release][current-release] |
| **Last updated** | **2026-12-09 (America/New_York)** | New item. Install 1.7.14 or later. |

## Detection

1. Read the running version. **1.7.12 and earlier** is inside both accounts. **1.7.13** contains the toast fix and not the invitation re-check. **1.7.14 and later** is what the advisory's prose names.
2. The advisory says one public page needs no login, and that an outstanding invitation is a path on the affected versions. An instance that is not reachable from a network you do not trust is a smaller path. It is not outside the flaw.
3. The project publishes no indicators. A new invitation, a changed backup target, or a PHP error that mentions the toast helper is a lead, not proof.

## Remediation

1. Upgrade to **1.7.14 or later** and restart. The current release is [v1.12.0][current-release]. The advisory says no configuration change makes an older version safe.
2. Until that build is running, the advisory says to revoke outstanding invitations and to limit the instance to operators you trust. Invitation tokens on the affected versions do not expire.
3. After the upgrade, rotate a secret the instance could decrypt: database passwords, SSH keys, and object-store secrets. The upgrade does not do that.

## Verification

- The running version is 1.7.14 or later.
- Outstanding invitations from before the upgrade are revoked.
- Do not send a crafted icon value to a production instance.

## Compromise response

If the instance was reachable while a version before 1.7.13 was running, treat the credentials it manages as exposed. Preserve the application log before it rotates. Look for Livewire requests that name the toast helper. Upgrading closes the template path. It does not show whether PHP already ran, and it does not expire a key that was copied. Rotate those secrets, and review backup jobs and server records for a change you did not make.

## Sources

- [GHSA-76f6-wp5v-23c2][ghsa] — published 2026-09-07. Critical, CVSS 3.1 9.8. The package box says 1.7.13. The prose says 1.7.14. No CVE printed on the page.
- [v1.7.13][v13] — 2026-09-06. Contains the toast-helper fix.
- [v1.7.14][v14] — 2026-09-07. Re-checks the invitation.
- [v1.12.0][current-release] — GitHub release, 2026-12-09. Current release.
- [CVE-2026-138223][cve] — VulDB, published 2026-11-29. CVSS 4.0 10.0. Says 1.7.13 is unaffected.
- [CISA KEV JSON][kev] — catalog 2026.11.30, checked 2026-11-30. Not listed.

[ghsa]: https://github.com/David-Crty/databasement/security/advisories/GHSA-76f6-wp5v-23c2
[v13]: https://github.com/David-Crty/databasement/releases/tag/v1.7.13
[v14]: https://github.com/David-Crty/databasement/releases/tag/v1.7.14
[current-release]: https://github.com/David-Crty/databasement/releases/tag/v1.12.0
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-138223
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
