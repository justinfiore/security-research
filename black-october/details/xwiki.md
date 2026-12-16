# XWiki Platform: a join-request comment runs script in an administrator's browser

**Last updated:** 2026-12-16 (America/New_York)

[Main XWiki Platform summary](../black-october-2026.md#xwiki-platform-a-join-request-comment-runs-script-in-an-administrators-browser) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

XWiki SAS, the vendor and CNA, rates [CVE-2026-152155](https://www.cve.org/CVERecord?id=CVE-2026-152155) **CVSS 4.0 7.5 High** (`CVSS:4.0/AV:N/AC:L/AT:P/PR:L/UI:P/VC:H/VI:H/VA:H/SC:L/SI:L/SA:N`). GitHub's XWiki advisory gives the same score and severity. This is a stored cross-site scripting (XSS) flaw in `org.xwiki.platform:xwiki-platform-wiki-ui-wiki` that has existed since **XWiki 5.3-milestone-2**. [GHSA-r2xf-cq29-rx4m][ghsa] [CVE][cve]

On a subwiki configured to require users to request membership, a standard account on the main wiki can put script in the `userComment` of a join request. `WikiManager.WikiUsers` renders that stored comment as raw HTML when a wiki administrator opens the pending-request list. The script then runs in that administrator's browser and can perform actions with that administrator's rights. The attack requires the requesting-user configuration, an attacker account, and an administrator to review the request; it is not a no-login XSS. [XWIKI-24364][jira]

The affected ranges are **5.3-milestone-2 through 16.10.17**, **17.0.0-rc-1 through 17.10.9**, and **18.0.0-rc-1 through 18.4.0**. XWiki ships fixes for the supported lines in **16.10.18**, **17.10.10**, and **18.4.1**; **18.5.0RC1** also includes the fix. [CVE][cve] [GHSA][ghsa]

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). XWiki's advisory and CVE record do not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery or report | Unknown | The public sources credit Clément Christiaens but do not establish a private-report date. [GHSA][ghsa] |
| XWIKI-24364 created | 2026-05-15 10:32; timezone not stated | The public issue documents the stored `userComment` path and its conditions. [XWIKI-24364][jira] |
| Issue resolved | 2026-06-04 16:46; timezone not stated | The XWiki issue tracker marks the issue Fixed. [XWIKI-24364][jira] |
| Fix commit | 2026-06-04 or earlier; exact commit time not established | Commit `afde76c` XML-escapes `userComment` before it is rendered. [Commit][commit] |
| **Public security advisory and CVE publication** | **2026-12-15; time/TZ unknown** | XWiki published GHSA-r2xf-cq29-rx4m and the CNA published CVE-2026-152155. [GHSA][ghsa] [CVE][cve] |
| Supported-release fixes | 2026-12-15; release times not stated | The advisory names 16.10.18, 17.10.10, 18.4.1, and 18.5.0RC1. [GHSA][ghsa] |
| **Last updated** | **2026-12-16 (America/New_York)** | New item. |

## Detection

1. Inventory the deployed XWiki release on every main wiki and subwiki. Versions **5.3-milestone-2 through 16.10.17**, **17.0.0-rc-1 through 17.10.9**, and **18.0.0-rc-1 through 18.4.0** are affected. The component to inventory is `org.xwiki.platform:xwiki-platform-wiki-ui-wiki`; an installation that merely has the package is exposed only when a subwiki accepts join requests.
2. Review each subwiki's membership configuration. The documented path requires `membershipType=request`, and the attacker must have a standard account on the main wiki that is not already a member of the target subwiki. A fixed version removes the stored-XSS path regardless of whether the setting remains enabled. [XWIKI-24364][jira]
3. Before updating, have an administrator inspect pending and historical join requests for unexpected or HTML-like `userComment` values, using the normal administration interface or a controlled database export. Do not open a suspicious comment in a browser to test it. XWiki has not published an IOC, so no suspicious-request result proves the attack did not occur.

## Remediation

1. Update every affected deployment to the fixed release for its supported line: **16.10.18**, **17.10.10**, or **18.4.1**. For the 18.5 pre-release line, use **18.5.0RC1** or later. Deploy the updated application to every node and use the normal XWiki restart or redeploy procedure. Do not pin a long-lived deployment to the listed minimum.
2. If an immediate release upgrade is not possible, apply XWiki's documented workaround: edit `WikiManager.WikiUsers` to apply the change in commit [`afde76c`][commit], which XML-escapes the candidate `userComment` before displaying it. Treat this as a temporary, tested local customization and retain it across later upgrades as appropriate.
3. As an operational exposure reduction while the update or workaround is being prepared, stop accepting new membership requests on affected subwikis. This removes the documented submission path but does not sanitize comments that are already stored and is not a substitute for the vendor fix.
4. Patching prevents future rendering of the stored script; it does not determine whether an administrator previously opened a malicious request or undo browser actions that script performed.

## Verification

- Confirm the deployed, running version is **16.10.18 or later**, **17.10.10 or later**, or **18.4.1 or later** on its respective supported line; confirm pre-release deployments are **18.5.0RC1 or later**. Check every cluster node, not only the build artifact.
- If using the vendor workaround temporarily, inspect the deployed `WikiManager.WikiUsers` source and confirm it XML-escapes `userComment` as in [`afde76c`][commit].
- Use a benign existing request with plain-text comment content to confirm an administrator can still review requests. Do not submit script markup or other exploit-shaped content.

## Compromise response

XWiki does not report known exploitation or publish IOCs. If an affected subwiki accepted requests, preserve relevant application, web-server, and audit logs before cleanup and determine which administrators viewed pending requests.

- Review join-request records and administrator activity for unfamiliar requests, unexpected membership or rights changes, page edits, new accounts, and configuration changes made after an administrator reviewed a request.
- Investigate browser sessions and actions taken with affected administrator accounts. Rotate credentials, API tokens, and other browser-accessible secrets if the investigation indicates they could have been read or used.
- Revoke unrecognized sessions and remove unauthorized accounts, group memberships, rights, or content changes. Patching the server does not reverse actions already made through an administrator's browser.

## Sources

- [GHSA-r2xf-cq29-rx4m][ghsa] — XWiki, published 2026-12-15. Stored XSS via join-request `userComment`; CVSS 4.0 7.5 High; package and fixed versions.
- [CVE-2026-152155][cve] — XWiki SAS CNA, published 2026-12-15. Affected ranges, CVSS 4.0 vector, supported-release fixes, and workaround.
- [XWIKI-24364][jira] — prerequisites, affected field and display path, issue resolution, and reporter.
- [Fix commit `afde76c`][commit] — XML-escapes the candidate comment in `WikiManager.WikiUsers`.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, released 2026-12-15T17:48:53.3599Z, checked 2026-12-16. CVE-2026-152155 is not listed.

[ghsa]: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r2xf-cq29-rx4m
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-152155
[jira]: https://jira.xwiki.org/browse/XWIKI-24364
[commit]: https://github.com/xwiki/xwiki-platform/commit/afde76cf496d76338019264e601a87bd52fcebc1
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
