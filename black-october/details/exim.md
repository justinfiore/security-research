# Exim: a header write runs as root

**Last updated:** 2026-11-30 (America/New_York)

[Main guide](../black-october-2026.md#exim-a-header-write-runs-as-root)

**MITRE rates [CVE-2026-137702](https://www.cve.org/CVERecord?id=CVE-2026-137702) CVSS 3.1 8.1 High.** The vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`. Exim's own advisory gives no number and calls it High. The record says Exim before 4.100.2 lets a sender trigger a heap write in expansion code that runs as root. Exim's advisory is narrower: it names **4.100 and 4.100.1** only, in SMTP reception, and says there is no mitigation. cPanel says it reproduced unauthenticated code execution and has seen no exploitation. Debian's tracker lists older packages fixed too, so a packaged build below those versions is not outside the record's range.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-28). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Report received | 2026-11-12 12:25 UTC | Exim's timeline. [Advisory][adv] |
| **Public announcement and fix** | **2026-11-25 13:00 UTC** | Exim 4.100.2. Advisory EXIM-Security-2026-11-19.1. Severity High, no score. |
| Debian 13 | 2026-11-25 15:03:02 UTC | DSA-6659-1. `exim4` 4.98.2-1+deb13u6. The advisory says a CVE was not yet available. [DSA][dsa] |
| Debian 12 | 2026-11-26; time unknown | DLA-4940-1. `exim4` 4.96-15+deb12u11. It also fixes five older CVEs, and names this flaw as GCVE-25-2026-11-82-1. [DLA][dla] |
| CVE record | 2026-11-27 01:32:54 UTC | MITRE. CVSS 3.1 8.1. The record says before 4.100.2. [CVE][cve] |
| cPanel | 2026-11-27 19:22 UTC | Builds 11.138.0.29, 11.136.0.55, 11.134.0.78, 11.110.0.165, and WP Squared 11.138.1.23 ship Exim 4.100.2. [cPanel][cpanel] |
| Ubuntu | 2026-11-30; page last updated that day | `exim4` is Not affected on every release Ubuntu lists. [Ubuntu](https://ubuntu.com/security/CVE-2026-137702) |
| **Last updated** | **2026-11-30 (America/New_York)** | Ubuntu says it is not affected. |

## Detection

Read the Exim version the host is running, not the one a package list shows until the daemon has been restarted.

```sh
exim -bV | head -1
```

On Debian, also read the package:

```sh
dpkg-query -W exim4
```

On cPanel:

```sh
/usr/local/cpanel/cpanel -V
rpm -q cpanel-exim
```

Exim's advisory names 4.100 and 4.100.1. The CVE record says anything before 4.100.2. Debian's tracker treats bookworm before 4.96-15+deb12u11 and trixie before 4.98.2-1+deb13u6 as vulnerable, and lists forky and sid fixed at 4.100.1-5. A version you cannot read is unknown, not safe. A host that does not run Exim is outside this flaw.

## Remediation

1. Install **Exim 4.100.2** or later and restart the daemon. There is no mitigation in the advisory.
2. On Debian 13, install `exim4` **4.98.2-1+deb13u6** or later from trixie-security. On Debian 12, install **4.96-15+deb12u11** or later. On Debian testing and unstable, **4.100.1-5** is the version the tracker lists as fixed.
3. On cPanel, run `/scripts/upcp --security` and confirm `cpanel-exim` is **4.100.2-2** or later. The patched builds are 11.138.0.29, 11.136.0.55, 11.134.0.78, and 11.110.0.165. WP Squared is 11.138.1.23. cPanel 132 had no such build as of November 28; move that host to a supported branch.
4. Ubuntu's page, published November 27 and last updated November 30, marks `exim4` Not affected on every release it lists, from 14.04 through 26.10. SUSE's page, last modified November 27, says this issue does not affect SUSE products and lists no advisory.

## Verification

- `exim -bV` reports 4.100.2 or later, or the Debian package is at or above the version in the table above, and the daemon was restarted after the install.
- Do not send a crafted header to test it.

## Compromise response

The advisory describes a write in code that runs as root, during SMTP reception. A host that accepted mail from the internet while it ran 4.100 or 4.100.1 should be treated as a host where a remote sender could have reached that code. The sources publish no indicator and do not report exploitation. Restarting onto the fixed build does not show whether a message already did.

## Sources

- [EXIM-Security-2026-11-19.1][adv] — announced 2026-11-25 13:00 UTC. Affects 4.100 and 4.100.1. Fixed in 4.100.2. Severity High. No mitigation.
- [CVE-2026-137702][cve] — published by MITRE 2026-11-27. CVSS 3.1 8.1. Says before 4.100.2.
- [DSA-6659-1][dsa] — 2026-11-25 15:03:02 UTC. Debian 13 `exim4` 4.98.2-1+deb13u6.
- [DLA-4940-1][dla] — November 26, 2026. Debian 12 `exim4` 4.96-15+deb12u11. Also names GCVE-25-2026-11-82-1.
- [Debian security tracker](https://security-tracker.debian.org/tracker/CVE-2026-137702) — read 2026-11-28. bookworm security and trixie security fixed. forky and sid fixed at 4.100.1-5.
- [cPanel][cpanel] — updated 2026-11-27 19:22 UTC. Confirms 4.100.2 and the five product builds.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.27, checked 2026-11-28. CVE-2026-137702 is not listed.

[adv]: https://www.exim.org/static/doc/security/EXIM-Security-2026-11-19.1/EXIM-Security-2026-11-19.1.txt
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-137702
[dsa]: https://www.debian.org/security/2026/dsa-6659
[dla]: https://lists.debian.org/debian-lts-announce/2026/11/msg00067.html
[cpanel]: https://support.cpanel.net/hc/en-us/articles/45318707938455-CVE-2026-137702-Vulnerability-GCVE-25-2026-11-82-1-Out-of-bounds-write-in-Exim-message-header-decoding
