# Penpot: a logged-in user takes over any file, and an SVG export runs a command

**Last updated:** 2026-12-11 (America/New_York)

[Main Penpot summary](../black-october-2026.md#penpot-a-logged-in-user-takes-over-any-file-and-an-svg-export-runs-a-command) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Penpot is an open-source design tool. Self-hosted installs and Penpot Cloud both run it. Upgrade self-hosted installations to **2.20.0 or later** to address the flaws below, including the later SVG sanitizer fix and the five security fixes in that release. An older Critical flaw, command execution through an SVG export, is fixed in 2.17.2.

**GitHub rates [GHSA-8qqw-wm58-45v7](https://github.com/penpot/penpot/security/advisories/GHSA-8qqw-wm58-45v7) Critical, 9.9.** The header score is `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`. The body says the same vector is 9.6, and 10.0 when self-registration is on, which the project says is the default. The GitHub page says no CVE is known. Voke Cyber's earlier page assigned [CVE-2026-17613](https://www.cve.org/CVERecord?id=CVE-2026-17613) and, at the time it wrote, said there was no fix. From v1.20 through the develop commit the advisory names, a logged-in user calls `import-binfile` with another file's id. The check is on the caller's own project. The call overwrites that file and moves it into the caller's project. The advisory says the same pattern lets the caller subscribe to another file's live changes, and it rates that part about 7.7. The header says the patch is 2.18.0. The body says the fix pull request merged on August 5 and does not name the release that first shipped it.

Four more advisories in the same November 5 batch are High, and the GitHub pages say no CVE is known:

- [GHSA-pf4p-35w6-gcqc](https://github.com/penpot/penpot/security/advisories/GHSA-pf4p-35w6-gcqc) is CVSS 3.1 7.7. Before 2.18.6, a logged-in user passes a file path as a Transit value to the thumbnail endpoint and reads that file back as a media asset. The advisory says the files include `PENPOT_SECRET_KEY`, which signs sessions. The fix is 2.18.6.
- [GHSA-v9r9-h77c-55m2](https://github.com/penpot/penpot/security/advisories/GHSA-v9r9-h77c-55m2) is CVSS 3.1 7.1. Through 2.18.2, a member who leaves a team keeps the file role and can still rename the file and read its summary. The fix is 2.18.3.
- [GHSA-ffhp-m958-qxvr](https://github.com/penpot/penpot/security/advisories/GHSA-ffhp-m958-qxvr) is CVSS 3.1 7.6. Through 2.18.2, a `.penpot` import stores an SVG without the sanitizer, and the sanitizer misses an `x:href` alias. A viewer who opens the asset runs script in the Penpot origin. The fix is 2.18.3. The body of that advisory was written when no fixed release existed. The header now names 2.18.3.
- [GHSA-82p2-67qr-4rwf](https://github.com/penpot/penpot/security/advisories/GHSA-82p2-67qr-4rwf) is CVSS 3.1 7.6. On 2.18.0 and 2.18.1, a namespace-prefixed `script` element in an uploaded SVG survives the sanitizer. The fix is 2.18.2.

**GitHub rates [GHSA-4f36-m4hj-cv86](https://github.com/penpot/penpot/security/advisories/GHSA-4f36-m4hj-cv86) Critical, 9.9,** published September 25, and the page names [CVE-2026-105691](https://www.cve.org/CVERecord?id=CVE-2026-105691). A logged-in user sets a text fill color to a shell substitution. Exporting that file as SVG runs the command in the exporter. The body says a public share link makes the same export reachable without a login. The header says affected below 2.17.1 and patched in 1.17.2. The body says affected through 2.17.1 and fixed in 2.17.2. 2.17.2 is the version that exists. 1.17.2 is not a current Penpot release.

[GHSA-9wg6-cgj3-jccq][exfil], published 2026-11-16, is Critical and has no known CVE in the advisory. In 2.4.0 through 2.18.6, an authenticated user can forge a v3 `.penpot` import's library relation and export the full contents of another team's file, given its UUID. The advisory names 2.18.7 and 2.19.0 as fixed versions for this flaw.

[GHSA-qwhj-rchj-58mg][escaping] rates a distinct incomplete SVG sanitizer fix Moderate, CVSS 3.1 6.8; its header lists versions before 2.19.1 as affected and 2.19.1 as patched. A file editor can store an SVG that executes script in the Penpot origin when another user opens its asset URL. The advisory describes it as an incomplete fix for [CVE-2026-105694](https://www.cve.org/CVERecord?id=CVE-2026-105694), not the same finding as the other SVG bypasses above. The 2.19.1 release also lists that fix.

[GHSA-jqq8-7f3q-wm79][brotli] rates potential Penpot exposure to Node.js [CVE-2026-111497](https://www.cve.org/CVERecord?id=CVE-2026-111497) Moderate and lists 2.19.0 as patched. Its assessment identifies potentially reachable Brotli decompression in the exporter and enabled MCP service; exploitation or memory corruption in Penpot was not demonstrated. It recommends verifying patched Node.js runtimes, including 24.22.1 or later on the 24.x line.

Penpot released 2.20.0 on 2026-12-09. Its release notes list fixes for password recovery leaving existing sessions valid (GHSA-3j2p-qr45-q365); two page-scoped share-link disclosures of deleted-component shapes (GHSA-7x37-x2r5-9c55 and GHSA-xr4q-h3c3-j7rw); missing Host/Origin validation in the local MCP server that could permit DNS rebinding or cross-site WebSocket local-file write and code execution in the user's session (GHSA-q3q6-8jff-p9px); and a caller-controlled OIDC callback redirect (GHSA-r23w-xj5x-5g9p). [2.20.0 release notes][rel220] · [Changelog][changes]

**CISA KEV:** [CVE-2026-111497](https://www.cve.org/CVERecord?id=CVE-2026-111497) is listed — added 2026-10-27, federal due date 2026-11-10. This is the upstream Brotli vulnerability; the Penpot advisory does not demonstrate exploitation against Penpot. CVE-2026-17613, CVE-2026-105691 and CVE-2026-105694 are not listed (catalog 2026.12.08, checked 2026-12-09). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| In-place import added | 2025-07-22; time/TZ unknown | The `file-id` parameter the takeover uses. [Takeover advisory][takeover] |
| Exporter advisory | 2026-09-25; time/TZ unknown | GitHub published the command-injection advisory and named CVE-2026-105691. [Exporter advisory][export] |
| Penpot 2.18.6 | 2026-11-04 17:11 UTC | The thumbnail advisory names this as the fix. [Releases][rel] |
| **Public announcement** | **2026-11-05; time/TZ unknown** | The project published the takeover advisory and the four High advisories. [Takeover advisory][takeover] |
| Penpot 2.18.7 and 2.19.0 | 2026-11-09 09:45 UTC and 14:03 UTC, respectively | The exfiltration advisory names both as fixed. [2.18.7 release][rel2187] · [2.19.0 release][rel2190] |
| Penpot 2.19.1 | 2026-11-11 10:03 UTC | Fixes the incomplete SVG sanitizer escaping. [Release][rel2191] |
| Cross-tenant exfiltration advisory | 2026-11-16; time/TZ unknown | Published after the fixed releases. [Advisory][exfil] |
| Penpot 2.20.0 | 2026-12-09; time/TZ unknown | Release notes list five security fixes: password-recovery sessions, two page-scoped share-link disclosures, local MCP Host/Origin validation, and OIDC callback redirect validation. [Release notes][rel220] · [Changelog][changes] |
| CISA KEV: upstream Brotli | 2026-10-27; time/TZ unknown | CVE-2026-111497 added; federal due date 2026-11-10. [KEV][kev] |

## Detection

This reads the version you are running. It does not call `import-binfile` or export an SVG.

The image tag is `penpotapp/frontend`, `penpotapp/backend`, and `penpotapp/exporter`. Penpot Cloud is the vendor's to patch. A self-hosted install prints its version on the login page and in the frontend image tag.

- **2.20.0 or later** is the recommended floor for the issues covered here; verify deployed images and Node runtimes rather than the login page alone.
- **2.18.7 through 2.19.0** has the cross-tenant import fix but remains affected by the later SVG escaping issue.
- **2.18.6** fixes the thumbnail read but remains affected by cross-tenant exfiltration and the later SVG escaping issue.
- **2.18.3 through 2.18.5** still has the thumbnail file read and cross-tenant exfiltration.
- **2.18.0 and 2.18.1** still have the SVG sanitizer bypasses and the leftover team role.
- **2.17.2 through 2.17.x** has the exporter fix and not the November set.
- **Through 2.17.1** still has the exporter command injection, on the range the body names.

A single-user install is outside the cross-team takeover and cross-tenant exfiltration scenarios only while it stays single-user. The thumbnail read and the exporter do not need a second team.

## Remediation

1. Upgrade a self-hosted install to **2.20.0 or later**, deploying matching frontend, backend, exporter and other enabled services, and recreate the containers. The 2.18.7 fix addresses cross-tenant exfiltration but not the later SVG escaping issue. Before upgrading a large installation, review the [2.20.0 release notes][rel220] and linked migration runbook; the [2.19.0 release notes][rel2190] also note that the admin console requires deployment and configuration.
2. Turning off public registration does not close the flaws for users who already have accounts. The exporter advisory describes unauthenticated export with a public share link to a malicious file; disabling share links alone does not fix authenticated attacks. For the later SVG issue, the advisory says enforcing CSP mitigates script execution; it is not a substitute for upgrading. For potential Brotli exposure, reject Brotli request bodies before affected middleware where not needed and verify patched Node runtimes.
3. An upgrade does not restore a taken file, undo a disclosure, or show whether an export ran a command. If the install was below 2.18.6 and any account could log in, rotate `PENPOT_SECRET_KEY` and end sessions. The thumbnail advisory says that key signs sessions.

## Verification

- The running frontend, backend, exporter and other enabled service images are 2.20.0 or later, after the containers were recreated; check the Node.js runtime in affected services as well.
- A user can still open a file they own. Do not call `import-binfile` with another file's id, and do not export a file whose fill color contains shell syntax, to test the check.

## Compromise response

The exporter advisory provides example log and filesystem indicators, not guaranteed signatures. A file whose project changed without its owner moving it is a takeover indicator. An exporter process that ran a shell around an SVG export is a command indicator. Neither log is guaranteed to exist.

For installations exposed to cross-tenant exfiltration before 2.18.7, investigate available import/export audit records and suspicious cross-team library relations; their absence does not rule out disclosure. Assess affected file contents and notify owners as appropriate. Do not execute a forged import to test production.

If any account could log in before 2.18.6:

- Move a file that left its team back, and treat its contents as attacker-controlled.
- Rotate `PENPOT_SECRET_KEY`, database credentials, and any key that was on the backend filesystem.
- End sessions. A session signed with the old key stays valid until you do.

## Sources

- [GHSA-8qqw-wm58-45v7][takeover] — the project, published 2026-11-05. Critical. The header score is CVSS 3.1 9.9. The body says 9.6, and 10.0 with open registration. Says no CVE is known. Header patched version is 2.18.0.
- [CVE-2026-17613][cve17613] — the identifier Voke Cyber assigned to the same takeover. Its page said there was no fix. The project has since published 2.18.0 as the patched version.
- [GHSA-pf4p-35w6-gcqc][thumb] — the project, published 2026-11-05. High, CVSS 3.1 7.7. Before 2.18.6. Thumbnail path read.
- [GHSA-v9r9-h77c-55m2][leave] — the project, published 2026-11-05. High, CVSS 3.1 7.1. Through 2.18.2, patched in 2.18.3.
- [GHSA-ffhp-m958-qxvr][svg] — the project, published 2026-11-05. High, CVSS 3.1 7.6. Through 2.18.2, patched in 2.18.3.
- [GHSA-82p2-67qr-4rwf][xss] — the project, published 2026-11-05. High, CVSS 3.1 7.6. 2.18.0 and 2.18.1, patched in 2.18.2.
- [GHSA-4f36-m4hj-cv86][export] — the project, published 2026-09-25. Critical, CVSS 3.1 9.9. Names CVE-2026-105691. Header and body disagree on the patched version; 2.17.2 is the release that exists.
- [GHSA-9wg6-cgj3-jccq][exfil] — Critical; 2.4.0 through 2.18.6 affected, 2.18.7 and 2.19.0 patched.
- [GHSA-qwhj-rchj-58mg][escaping] — Moderate; incomplete SVG escaping fix, patched in 2.19.1.
- [GHSA-jqq8-7f3q-wm79][brotli] — Moderate; potential Node.js Brotli exposure, Penpot patched version 2.19.0; Penpot-specific exploitation not demonstrated.
- [Penpot releases][rel] — 2.18.6 tagged 2026-11-04 17:11 UTC. See also [2.18.7][rel2187], [2.19.0][rel2190] and [2.19.1][rel2191].
- [Penpot 2.20.0 release notes][rel220] and [changelog][changes] — release-note evidence for the five additional security fixes. The direct GHSA pages for those findings were unavailable during this review, so this guide does not add their CVSS scores or affected-version ranges.
- [CISA KEV JSON][kev] — catalog 2026.12.08, checked 2026-12-09. The upstream Brotli CVE is listed; the other named CVEs are not.

[takeover]: https://github.com/penpot/penpot/security/advisories/GHSA-8qqw-wm58-45v7
[thumb]: https://github.com/penpot/penpot/security/advisories/GHSA-pf4p-35w6-gcqc
[leave]: https://github.com/penpot/penpot/security/advisories/GHSA-v9r9-h77c-55m2
[svg]: https://github.com/penpot/penpot/security/advisories/GHSA-ffhp-m958-qxvr
[xss]: https://github.com/penpot/penpot/security/advisories/GHSA-82p2-67qr-4rwf
[export]: https://github.com/penpot/penpot/security/advisories/GHSA-4f36-m4hj-cv86
[exfil]: https://github.com/penpot/penpot/security/advisories/GHSA-9wg6-cgj3-jccq
[escaping]: https://github.com/penpot/penpot/security/advisories/GHSA-qwhj-rchj-58mg
[brotli]: https://github.com/penpot/penpot/security/advisories/GHSA-jqq8-7f3q-wm79
[cve17613]: https://www.cve.org/CVERecord?id=CVE-2026-17613
[rel]: https://github.com/penpot/penpot/releases
[rel2187]: https://github.com/penpot/penpot/releases/tag/2.18.7
[rel2190]: https://github.com/penpot/penpot/releases/tag/2.19.0
[rel2191]: https://github.com/penpot/penpot/releases/tag/2.19.1
[rel220]: https://github.com/penpot/penpot/releases/tag/2.20.0
[changes]: https://github.com/penpot/penpot/blob/develop/CHANGES.md
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
