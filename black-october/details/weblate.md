# Weblate: a lookalike email resets the password

**Last updated:** 2026-12-09 (America/New_York)

[Main plugin summary](../black-october-2026.md#weblate-a-lookalike-email-resets-the-password) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-13 Weblate published [GHSA-6hph-c9x9-4mcv][ghsa]. Weblate rates it **Critical, CVSS 3.1 9.1**. The vector on that page is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N`. The page names no CVE. On 2026-11-22 VulnCheck published [CVE-2026-134838](https://www.cve.org/CVERecord?id=CVE-2026-134838) for the same issue and rates it **CVSS 4.0 9.1 Critical** and **CVSS 3.1 7.4 High**. The CVSS 4.0 vector is `CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`. The CVSS 3.1 vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`. Weblate's 9.1 and VulnCheck's 7.4 disagree, and both stay. NVD has not scored it.

Password reset compares email addresses with the database collation, which treats some distinct Unicode addresses as the same. The reset link is then sent to the address the attacker typed, not to the address stored on the account. Someone who controls a lookalike mailbox, such as one that differs by a dotless i, receives the link and sets a new password. Weblate says the same matching also affects identity and invitation association, and that the demonstrated reset does not bypass an existing second factor. It needs a collation that equates the two addresses, and an account that can be recovered by email.

Every version **before 2026.11** is affected. **2026.11**, released 2026-11-02, compares addresses safely and sends the link to the stored address. **2026.11.1**, released 2026-11-05, adds an upgrade check that lists legacy lookalike identities under account security findings. Weblate's advisory says to upgrade to 2026.11.1 as well, remove unauthorized associations, and reset affected credentials. No source read for this entry reports exploitation.

**A second Critical flaw is in a later release.** [GHSA-rg57-5c8r-3p43](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-rg57-5c8r-3p43), published 2026-11-13, is CVSS 3.1 9.1 and has no CVE. A project administrator can keep a GitHub App push setting the product clears, and the installation token is then sent to a push host the administrator chose. The token can act on the repositories that installation may touch, until it expires. Affected is **2026.7 before 2026.11.2**. A site that does not use a GitHub App is outside it. 2026.11.1, which closes the lookalike-email flaw, does not close this one.

**December security releases:** Weblate published 35 additional High or Critical advisories on 2026-12-04, covering distinct vulnerabilities fixed in **2026.12**. The later **2026.12.1** also contains security fixes; use 2026.12.1 or later. The advisory-specific ranges and prerequisites below matter: not every deployment or older release is affected by every issue. Weblate's advisory index names no CVE for these 35 advisories. These are distinct from the two November issues above.

**CISA KEV:** Not listed (catalog 2026.11.25, checked 2026-11-25). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [December advisories](#december-advisories)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| 2026.11 | 2026-11-02 18:55:03 UTC | The release notes list the lookalike-email fix. [Release][rel] |
| 2026.11.1 | 2026-11-05 08:40:14 UTC | Adds the lookalike-identity check. [Release][rel1] |
| **Public announcement** | **2026-11-13; time/TZ unknown** | Weblate published GHSA-6hph-c9x9-4mcv. CVSS 3.1 9.1. No CVE. [GHSA][ghsa] |
| CVE record | 2026-11-22; time/TZ unknown | VulnCheck published the record. CVSS 4.0 9.1 and CVSS 3.1 7.4. [CVE](https://www.cve.org/CVERecord?id=CVE-2026-134838) |
| **GitHub App token** | **2026-11-13; time/TZ unknown** | GHSA-rg57-5c8r-3p43, CVSS 3.1 9.1. Fixed in 2026.11.2. No CVE. |
| 2026.12 | 2026-12-01 14:00 UTC | December advisory fixes released before disclosure. [Release](https://github.com/WeblateOrg/weblate/releases/tag/weblate-2026.12) |
| 2026.12.1 | 2026-12-04 15:56:47 UTC | Further security fixes. [Release](https://github.com/WeblateOrg/weblate/releases/tag/weblate-2026.12.1) |
| December advisories | 2026-12-04 18:35:58–18:36:35 UTC | Weblate published the 35 advisories below. [Index](https://github.com/WeblateOrg/weblate/security/advisories?q=2026.12) |

## December advisories

Each link is Weblate's advisory, including its individual fix and workaround. Scores are Weblate's CVSS 3.1 base scores. All ranges exclude **2026.12**, the fix; a range without a lower bound is stated that way by Weblate, not an assertion about when the vulnerable code was introduced. No CVEs are named in these advisories.

| Advisory | Severity / score | Affected versions | Conditions and impact |
|---|---|---|---|
| [GHSA-vfh8-59j4-ffqw](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-vfh8-59j4-ffqw) | Critical 9.9 | < 2026.12 | Manager's `local:` URL reaches Mercurial commands on another checkout; service-user execution. |
| [GHSA-mxcg-c35c-9f88](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-mxcg-c35c-9f88) | Critical 9.9 | >= 3.7, < 2026.12 | Overlong repository symlink bypasses containment; add-on writes can lead to execution and reads can disclose files. |
| [GHSA-j4r4-5469-xp94](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-j4r4-5469-xp94) | Critical 9.9 | >= 4.14, < 2026.12 | A user with project import rights can supply Mercurial backup metadata that loads executable extensions. |
| [GHSA-x9pv-6fm2-qx44](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-x9pv-6fm2-qx44) | Critical 9.9 | >= 2.10, < 2026.12 | Repository writer plants nested Git hooks or exposes another private repository; anonymous export can trigger planted content. |
| [GHSA-q2qw-67p8-jww4](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-q2qw-67p8-jww4) | Critical 9.9 | < 2026.12 | Manager or contributor plants Python parser for Sphinx POT RST extraction; narrower `rst-syntax` path also imports parsers. |
| [GHSA-25g2-h7vx-hf2j](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-25g2-h7vx-hf2j) | Critical 9.9 | >= 5.17, < 2026.12 | Django gettext extraction imports a Python module planted by a manager or contributor. |
| [GHSA-2cqx-hmjg-rqrp](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-2cqx-hmjg-rqrp) | Critical 9.9 | < 2026.12 | Manager-controlled checkout symlinks redirect component operations, potentially executing commands or accessing other projects. |
| [GHSA-g979-5j2x-vw8f](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-g979-5j2x-vw8f) | Critical 9.9 | >= 2026.11, < 2026.12 | Manager races a storage move and repository work, redirecting checkout recovery and potentially executing commands. |
| [GHSA-h9jh-rrm8-4r5g](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-h9jh-rrm8-4r5g) | Critical 9.1 | >= 3.2, < 2026.12 | Component creator can reuse conflicting Git/Mercurial checkout metadata to execute commands; API path starts at 4.2. Requires Mercurial and access to the required repositories. |
| [GHSA-968f-wjxv-ccv4](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-968f-wjxv-ccv4) | Critical 9.1 | < 2026.12 | Component editor controlling repository content can switch Git to Mercurial via API and execute hooks, even if validation rejects the request. |
| [GHSA-cw43-h3r8-2jvx](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-cw43-h3r8-2jvx) | High 8.2 | < 2026.12 | With Libre hosting, another signed-in user can read URL-embedded repository credentials in alerts or checklists. |
| [GHSA-75m7-cqq4-3f28](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-75m7-cqq4-3f28) | High 7.7 | < 2026.12 | Component editor with push rights can redirect a fixed-body credentialed POST to another API path on the same code host. |
| [GHSA-mg6c-fp92-jqwr](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-mg6c-fp92-jqwr) | High 8.1 | < 2026.12 | Separately delegated live-log reader can obtain recovery links and take over an account without a second factor. |
| [GHSA-xx65-rc27-664c](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-xx65-rc27-664c) | High 7.7 | >= 5.9, < 2026.12 | Manager-supplied Google service-account `token_uri` can disclose internal HTTP responses, subject to integration and billing prerequisites. |
| [GHSA-hv6g-cghq-4hq5](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-hv6g-cghq-4hq5) | High 7.7 | >= 3.3, < 2026.12 | Gerrit contributor's `.gitreview` symlink can disclose a service-readable file line on push; metadata can also redirect credentialed traffic. |
| [GHSA-2qwr-8wpq-2wj4](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-2qwr-8wpq-2wj4) | High 7.1 | >= 3.5, < 2026.12 | Contributor controlling App Store metadata repository and a translation can write metadata outside the checkout. |
| [GHSA-c4fm-5gmg-5hh4](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-c4fm-5gmg-5hh4) | High 7.5 | >= 2026.7, < 2026.12 | Anonymous markup suggestion can stall editor and history workers. |
| [GHSA-64qp-c38c-f332](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-64qp-c38c-f332) | High 7.5 | < 2026.12 | Anonymous RST suggestion can hang a Pygments highlighting worker. |
| [GHSA-2w5j-5wvq-5jv2](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-2w5j-5wvq-5jv2) | High 8.6 | >= 2026.8, < 2026.12 | Legacy `visualstudio.com` URL credentials can appear in generated public source and file links. |
| [GHSA-99rv-fcxp-896g](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-99rv-fcxp-896g) | High 7.5 | >= 5.13, < 2026.12 | Anonymous RST suggestion can exhaust workers during docutils reference extraction. |
| [GHSA-v6xp-fpm3-94gw](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-v6xp-fpm3-94gw) | High 7.5 | >= 5.0, < 2026.12 | Anonymous Fluent suggestions can stall editor highlighting workers. |
| [GHSA-69f2-q489-x2r9](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-69f2-q489-x2r9) | High 7.5 | >= 2026.6, < 2026.12 | Anonymous nested-negation search can exhaust memory. |
| [GHSA-3mh2-r2mm-qfw2](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-3mh2-r2mm-qfw2) | High 7.7 | >= 5.17, < 2026.12 | Mercurial manager's branch revset can request internal HTTP services when a trusted host is allowlisted; the default empty allowlist prevents this path. |
| [GHSA-3jgm-jv66-g8m7](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-3jgm-jv66-g8m7) | High 7.4 | < 2026.12 | For an account with no primary email and an address added via email backend, an attacker knowing that address can bypass recovery confirmation and transfer invitations; second factor still applies. |
| [GHSA-rhmr-3gp7-qwpw](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-rhmr-3gp7-qwpw) | High 7.1 | >= 2026.5, < 2026.12 | Manager can direct configured Localize CDN add-on writes outside the component checkout. |
| [GHSA-5x67-f429-vv38](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-5x67-f429-vv38) | High 7.5 | >= 2.10, < 2026.12 | Public Git export gzip expansion can exhaust resources; 2026.12.1 additionally bounds backend negotiation and idle work below the size limit. |
| [GHSA-9rcj-39q5-pw5w](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-9rcj-39q5-pw5w) | High 7.5 | < 2026.12 | Anonymous expensive regex search can exhaust PostgreSQL and request workers. |
| [GHSA-3p2m-2m88-7v36](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-3p2m-2m88-7v36) | High 7.7 | < 2026.12 | Manager's RESX template file pattern can disclose service-readable files through Mercurial add-on logs when a host is allowlisted. |
| [GHSA-m2gg-9w64-rr42](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-m2gg-9w64-rr42) | High 7.5 | >= 5.0, < 2026.12 | Unauthenticated excessively deep API component paths can exhaust workers. |
| [GHSA-hfw4-5gf8-xhq2](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-hfw4-5gf8-xhq2) | High 8.1 | >= 2026.5, < 2026.12 | Manager-controlled symlink and storage collision can make stale cleanup remove other projects' checkouts and unpushed history. |
| [GHSA-87j6-xrwj-hjgg](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-87j6-xrwj-hjgg) | High 8.8 | >= 4.0, < 2026.12 | Manager-controlled names inject template syntax into notification help, potentially exposing API tokens and account data. |
| [GHSA-cvx5-6w2v-q89q](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-cvx5-6w2v-q89q) | High 8.5 | >= 5.15.2, < 2026.12 | Manager races a pull against Statistics generator installation to redirect a write and potentially execute code. |
| [GHSA-2p43-6vfx-pq6w](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-2p43-6vfx-pq6w) | High 7.5 | >= 4.4, < 2026.12 | Reachable enabled Azure DevOps webhook can be stalled by unauthenticated malformed repository URLs. |
| [GHSA-h758-37x9-44x6](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-h758-37x9-44x6) | High 7.7 | >= 1.7, < 2026.12 | An upstream writer able to add a language can race base-file validation to copy service-readable data into a new translation and history. |
| [GHSA-w87r-4g6w-x737](https://github.com/WeblateOrg/weblate/security/advisories/GHSA-w87r-4g6w-x737) | High 7.1 | >= 4.2.2, < 2026.12 | Local component creation can create or truncate service-writable files outside the checkout; unprivileged project access path appears from 2026.6. It does not establish arbitrary content or execution. |

## Detection

Read the installed Weblate version. **Anything before 2026.11** is inside the range both pages name. A site that already requires a second factor is outside the reset chain Weblate demonstrated; the advisory still names identity and invitation association. Reading the version changes no state.

For the December issues, inventory the running version against each range above, exposed public search and webhooks, Git exporter, Mercurial, integrations and add-ons, and who can manage projects, import backups, write upstream repositories or read logs. Review relevant account, repository, webhook and service logs and affected project histories for unexpected changes or access; missing logs or indicators do not establish safety. Do not execute suspicious repository hooks or use exploit probes to check applicability.

## Remediation

1. Upgrade to **2026.12.1 or later** following the [vendor upgrade instructions](https://docs.weblate.org/en/weblate-2026.12.1/admin/upgrade.html), including migrations and restarting all service processes. 2026.11 closes the email comparison, 2026.11.1 lists leftover lookalike identities, 2026.11.2 fixes the GitHub App token issue, and 2026.12 fixes the December advisory issues; 2026.12.1 adds further security fixes.
2. In account security findings, remove associations you do not recognize, and reset the password on an account that had one.
3. Requiring a second factor limits the reset chain Weblate demonstrated. It is not a substitute for the upgrade.
4. Until upgrading, apply the relevant linked advisory workarounds: restrict untrusted component and repository management, disable affected add-ons or Mercurial where practical, limit exposed search, exporter and webhook routes, and restrict log access. These are issue-specific mitigations, not a universal patch.
5. After 2026.12.1, review the built-in Project creators team's access: a default all-projects selection becomes empty, while customized selections are preserved. Reassign needed project-level roles via project-specific teams and review previous membership where private projects exist.

## Verification

- The running web and worker processes report **2026.12.1 or later**, and migrations have run. Check intended project-specific access and ordinary repository, translation and sign-in workflows without testing exploitation.
- Do not send a password reset to a lookalike address to test it.

## Compromise response

No source read for this entry reports an incident. Review account security findings for lookalike verified email identities, remove the ones you do not recognize, and reset those passwords. The upgrade does not undo a password that was already changed.

Investigate suspicious repository modifications, exports, API calls, add-on activity and access to recovery links or credentials. Preserve evidence and inspect suspect checkouts without invoking their VCS hooks; rebuild from trusted sources and restore lost data from verified backups where needed. Rotate exposed repository and service credentials, revoke exposed SSH keys at each trusted host, and review downstream copies and history. Previously logged reset links may remain usable until consumed or expired; upgrading does not remove already exposed data.

## Sources

- [GHSA-6hph-c9x9-4mcv][ghsa] — Weblate, published 2026-11-13. Critical, CVSS 3.1 9.1, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N`. Affected before 2026.11. Names no CVE. Credits oss-scanner.
- [CVE-2026-134838](https://www.cve.org/CVERecord?id=CVE-2026-134838) — VulnCheck, published 2026-11-22. CVSS 4.0 9.1 and CVSS 3.1 7.4. Affected from 0 before 2026.11. Credits Zachariah Mithani (AploSec).
- [Weblate 2026.11][rel] — released 2026-11-02. The security-fixes list names the lookalike-email fix.
- [Weblate 2026.11.1][rel1] — released 2026-11-05. Adds the upgrade check for legacy lookalike identities.
- [Weblate advisory index](https://github.com/WeblateOrg/weblate/security/advisories?q=2026.12) and the 35 individually linked vendor advisories above — published 2026-12-04; conditions, affected ranges, scores and fixes differ by issue.
- [Weblate 2026.12](https://github.com/WeblateOrg/weblate/releases/tag/weblate-2026.12) — released 2026-12-01; security fixes.
- [Weblate 2026.12.1](https://github.com/WeblateOrg/weblate/releases/tag/weblate-2026.12.1) — released 2026-12-04; additional security fixes and Project creators team upgrade note. Its fixes include permission and access controls, stale reset invalidation, Git exporter hardening, resource limits, and data exposure protections; the release notes do not assign severity or affected ranges to each change.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.20, released 2026-11-20T17:48:39.1516Z, checked 2026-11-23. Not listed.

[ghsa]: https://github.com/WeblateOrg/weblate/security/advisories/GHSA-6hph-c9x9-4mcv
[rel]: https://github.com/WeblateOrg/weblate/releases/tag/weblate-2026.11
[rel1]: https://github.com/WeblateOrg/weblate/releases/tag/weblate-2026.11.1
