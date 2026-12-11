# Rejetto HFS: a login response reveals the session key

**Last updated:** 2026-12-04 (America/New_York)

[Main Rejetto HFS summary](../black-october-2026.md#rejetto-hfs-a-login-response-reveals-the-session-key) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Rejetto HTTP File Server (HFS) 3.x signs its session cookies with a key built from JavaScript's `Math.random()`. The login handshake then hands an unauthenticated client outputs of the same generator. VulnCheck, the CNA, rates [CVE-2026-61500](https://www.cve.org/CVERecord?id=CVE-2026-61500) **Critical**. The CVSS 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`, which scores **9.3**. The same record also gives CVSS 3.1 **9.8**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. NVD has not scored it.

Someone who can reach the login collects a small number of responses, reconstructs the generator's state, recovers the signing key, and forges an administrator session cookie. From there the `server_code` configuration feature runs JavaScript on the server. The record says **3.0.0 through 3.2.0** are affected and **3.2.1** is the fix. HFS 2.x is a different program and is not this flaw. The 3.2.1 notes say the vulnerabilities were found in all previous versions; the CVE record is the source for the range.

The same 3.2.1 release fixes five more records, [CVE-2026-61501](https://www.cve.org/CVERecord?id=CVE-2026-61501) through [CVE-2026-61505](https://www.cve.org/CVERecord?id=CVE-2026-61505). VulnCheck scores all five Medium, from 4.3 to 6.1 on CVSS 3.1. They are named so a reader does not treat the release as one flaw.

**CISA KEV:** Listed — [CVE-2026-61500](https://www.cve.org/CVERecord?id=CVE-2026-61500) added 2026-11-30, federal due date 2026-12-03. Ransomware use Unknown. Forensic triage is required. CVE-2026-61501 through CVE-2026-61505 are not listed. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Fix released and record published** | **2026-07-13 15:31:17 UTC** (tag); record **17:21:55 UTC** | HFS 3.2.1. The notes name no CVE. [Release][rel321] |
| Horizon3 write-up | 2026-09-30; time/TZ unknown | Zach Hanley describes the chain and credits Anthropic's Mythos. [Horizon3][h3] |
| Exploitation attempts reported | 2026-10-01; time unknown | VulnCheck Canary Intelligence observed attempts and added it to VulnCheck KEV. [VulnCheck][vc] |
| **CISA KEV** | **2026-11-30; catalog released 19:44:39 UTC** | Added. Federal due date 2026-12-03. Ransomware use Unknown. Forensic triage required. [KEV][kev] |
| Current stable release | 2026-12-04 | HFS 3.4.3 released. [Release][rel343] |
| **Last updated** | **2026-12-04 (America/New_York)** | Current stable release updated. Upgrade HFS. |

## Detection

Read the version the process reports. On a current build the admin interface and `package.json` both show it. **3.0.0 through 3.2.0** is inside the range. **3.2.1 and later** is outside it. HFS 2.x is not this flaw; it has its own history, including CVE-2024-23692, which is already in KEV separately.

A server that is not reachable from a network you do not trust is still inside the range if it runs one of these versions. The record requires no login.

## Remediation

1. Upgrade to **HFS 3.2.1 or later** and restart. The current stable release is **3.4.3**, released 2026-12-04. [Release][rel343] 3.2.1 is the floor for this flaw; later releases include it.
2. Restarting mints a new signing key. A cookie forged against the old key does not survive that restart.
3. Do not leave the administration interface reachable from a network you do not trust. That is not a fix for a server still on 3.2.0 or earlier.

## Verification

- The running HFS reports **3.2.1 or later**.
- Do not send login requests to test the key recovery.

## Compromise response

CISA's required action says to apply the vendor's instructions, and the catalog marks forensic triage as required for this CVE. The restart drops a forged cookie and does not show whether one was used. Review the administration log for accounts, configuration, and `server_code` entries you did not make, and for files the server is now sharing that you did not put there. VulnCheck reported exploitation attempts on 2026-10-01; that report does not name a victim.

## Sources

- [CVE-2026-61500](https://www.cve.org/CVERecord?id=CVE-2026-61500) — published 2026-07-13 17:21:55 UTC, updated 2026-10-01. VulnCheck is the CNA. CVSS 4.0 9.3 Critical and CVSS 3.1 9.8 Critical. Affected from 3.0.0 before 3.2.1. Credit Zach Hanley of Horizon3.ai, with Claude and Anthropic Research.
- [HFS 3.2.1 release][rel321] — tagged 2026-07-13 15:31:17 UTC. The notes say vulnerabilities in all previous versions could give administrative access, and name no CVE.
- [HFS 3.4.3 release][rel343] — released 2026-12-04.
- [VulnCheck advisory][vc] — dated 2026-07-13. Critical, CVSS 4.0 9.3. The advisory is in VulnCheck KEV.
- [Horizon3 write-up][h3] — Zach Hanley, 2026-09-30. Describes the signing key, the leaked generator outputs, and the path to `server_code`.
- [CISA KEV JSON][kev] — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z. CVE-2026-61500 added 2026-11-30, due 2026-12-03. Ransomware use Unknown. Forensic triage required.
- [CISA alert](https://www.cisa.gov/news-events/alerts/2026/11/30/cisa-adds-two-known-exploited-vulnerabilities-catalog) — 2026-11-30. Adds CVE-2026-61500 and CVE-2026-125160.
- [CVE-2026-61501](https://www.cve.org/CVERecord?id=CVE-2026-61501) through [CVE-2026-61505](https://www.cve.org/CVERecord?id=CVE-2026-61505) — the same release. VulnCheck scores each Medium. None is in KEV.

[rel321]: https://github.com/rejetto/hfs/releases/tag/v3.2.1
[rel343]: https://github.com/rejetto/hfs/releases/tag/v3.4.3
[vc]: https://www.vulncheck.com/advisories/rejetto-hfs-session-forgery-via-predictable-signing-key
[h3]: https://horizon3.ai/attack-research/disclosures/anthropic-mythos-rejetto-hfs-rce
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
