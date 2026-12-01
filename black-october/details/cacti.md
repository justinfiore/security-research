# Cacti: a profile setting runs SQL, then a command

**Last updated:** 2026-12-01 (America/New_York)

[Main guide](../black-october-2026.md#cacti-a-profile-setting-runs-sql-then-a-command)

**Cacti rates [GHSA-5x85-g4vc-gq53](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53) CVSS 3.1 8.8 High.** The vector is `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`. No CVE is assigned. The advisory says a logged-in user with realm 7, View Graphs, and realm 20, Update Profile, stores an unvalidated profile value. That value later reaches the `LIMIT` clause of an unprepared query, and the database connection allows a second statement. Cacti says the default Normal User set includes both realms, and that the result is administrator access and then a command through features that already run commands. Versions through **1.2.31** are affected. The patched version named in the advisory is **1.2.32**, which is not a release yet. The GitHub releases page, read November 29, still lists **1.2.31**, released June 15, 2026, as the latest. The same advisory says the fix is already on the 1.2.31 maintenance branch as commit `8910e2a`, on 1.2.x as `49fd19b`, and on develop as `e23470d`.

A public chain published November 26, called 4HTTP2ROOT and 4HTTP2SHELL, uses the same setting through the guest account, which needs no login. Cacti's documentation says the guest account is off by default from 0.8.7. Turning it off blocks that chain. It does not fix the Normal User path the advisory scores 8.8. Cacti credits a private report on November 19, and says the public chain came later.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. [What KEV means](../black-october-2026.md#what-cisa-kev-means). Cacti does not report confirmed compromises. Previdian's sensor page, updated November 30, counts 1,684 attempts from 58 addresses in 20 countries, first seen November 27 and last seen November 30. It says the counts do not show that a target was vulnerable or that a command ran. The Hacker News, updated after publication, quotes a higher count, 1,841 from 111 addresses, and the same caveat from Previdian's Ryan Dewhurst. The page this guide read on December 1 showed 1,684. The Hacker News also says watchTowr confirmed exploitation in the wild on November 27 and publishes no victim.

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
| Private report | 2026-11-19; time/TZ unknown | Cacti credits amdadulbari. [GHSA-5x85-g4vc-gq53][ghsa] |
| Public chain | 2026-11-26; time/TZ unknown | 4HTTP2ROOT / 4HTTP2SHELL, with the guest account on. Not reported to Cacti first. [The Hacker News][thn] |
| **Maintenance patches** | **2026-11-28; time/TZ unknown** | Commits on 1.2.31, 1.2.x, and develop. 1.2.32 is named and not released. [GHSA-5x85-g4vc-gq53][ghsa] |
| **Public announcement** | **2026-11-29; time/TZ unknown** | GHSA-5x85-g4vc-gq53, CVSS 3.1 8.8. No CVE. [GHSA-5x85-g4vc-gq53][ghsa] |
| Honeypot attempts | 2026-11-27 through 2026-11-30 | Previdian: 1,684 attempts, 58 addresses. First seen November 27. No confirmed command execution. [VULN-2026-0010][prev] |
| **Last updated** | **2026-12-01 (America/New_York)** | Previdian's attempt count. 1.2.32 is still not released. |

## Detection

1. Read the installed Cacti version. A host that does not run Cacti is outside this. The releases page still says 1.2.31 is current, so a banner of 1.2.31 does not say whether commit `8910e2a` is applied. A version you cannot read is unknown, not safe.
2. Under Console, Configuration, Settings, Authentication, read Guest User. **No User** means the public chain has no session. Any other value means an anonymous visitor can hold one. Cacti says that setting is off by default.
3. Cacti says to look in `settings_user` for a non-numeric value in `preview_graphs_per_page`, `treeview_graphs_per_page`, `realtime_interval`, `min_tree_width`, `max_tree_width`, or `page_refresh`. Those fields are integers on a legitimate save. A string there is a write through the unvalidated path. A table you cannot read is unknown, not clear.
4. The advisory's score is for a Normal User, not only for the guest. Disabling the guest does not show that no account used Update Profile.

## Remediation

1. When **1.2.32** is released, install it. Until then, a deployment built from the 1.2.31 tag can apply the patch the advisory names:

```sh
curl -fsSLO https://github.com/Cacti/cacti/commit/8910e2aa42bf30d313bdce91c562cb377f3442eb.patch
cd /path/to/cacti
patch -p1 < /path/to/8910e2aa42bf30d313bdce91c562cb377f3442eb.patch
```

The 1.2.x line uses commit `49fd19b`, and develop uses `e23470d`. A packaged install should wait for the distribution build that includes the same commit. Applying an unreleased patch is a change you own.

2. Set Guest User to **No User**. That blocks the public chain. It does not close the Normal User path.
3. Until the patch is in, do not give Update Profile (realm 20) to an account you do not trust with the administrator, and keep the web interface on a network you already restrict.
4. The patch does not revert an administrator realm or a poller command that was already written.

## Verification

- Guest User is **No User**, or the installed tree contains commit `8910e2a` (1.2.31), `49fd19b` (1.2.x), or `e23470d` (develop), or the version is 1.2.32 or later once that release exists.
- The six numeric preferences named above hold only digits.
- Do not send the public chain to test it.

## Compromise response

If the guest account was enabled, or a Normal User could update a profile, while the server ran 1.2.31 or earlier without the maintenance commit, treat the Cacti database user as having been writable. Look for a console realm the owner did not grant, a data input method or a path setting the owner did not add, and a non-numeric value in the preferences above. Cacti stores device credentials. Rotate a credential the application could read if that review finds a change you did not make. Removing the guest account does not undo a command already stored for the poller.

## Sources

- [GHSA-5x85-g4vc-gq53][ghsa] — published November 29, 2026. CVSS 3.1 8.8, vector `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`. Through 1.2.31. Patched version 1.2.32. No CVE. CWE-20 and CWE-89. Private report November 19. Maintenance commits listed November 28.
- [Cacti releases](https://github.com/Cacti/cacti/releases) — read November 29, 2026. Latest is still 1.2.31, released June 15, 2026. 1.2.32 is not there.
- [The Hacker News][thn] — November 27, 2026, updated with the Cacti team's statement that the fixes are merged and 1.2.32 is still to come, and later with Previdian's count of 1,841 attempts from 111 addresses and watchTowr's confirmation of exploitation on November 27. Ryan Dewhurst: successful remote command execution has not been confirmed from these observations. Guest account off by default from 0.8.7.
- [Cacti user management](https://docs.cacti.net/User-Management.md) — guest access is disabled by default.
- [Previdian VULN-2026-0010][prev] — updated November 30, 2026. 1,684 attempts, 58 addresses, 20 countries, one sensor. Daily counts on the chart: 193, 349, 1,004, and 138 from November 27 through November 30. The page says these do not show a vulnerable target or a successful command. It still says no official patch has been identified.
- [CISA KEV JSON][kev] — catalog 2026.11.30, checked 2026-12-01. No CVE to match.

[ghsa]: https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53
[thn]: https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html
[prev]: https://previdian.com/VULN-2026-0010
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
