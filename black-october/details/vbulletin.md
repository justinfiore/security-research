# vBulletin: vBulletin2Shell - an attachment tag runs a command

**Last updated:** 2026-12-03 (America/New_York)

[Main guide](../black-october-2026.md#vbulletin-vbulletin2shell---an-attachment-tag-runs-a-command)

**VulnCheck rates [CVE-2026-137330](https://www.cve.org/CVERecord?id=CVE-2026-137330) CVSS 3.1 9.8 Critical and CVSS 4.0 9.3 Critical.** VulnCheck is the CNA. The 3.1 vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`. The record, published 2026-12-02, says self-hosted vBulletin before **6.2.2 Patch Level 1**, **6.2.3** before **6.2.3 Patch Level 1**, and **6.2.4** before **6.2.4 Patch Level 1** parses an `[ATTACH=CONFIG]` tag through `unserialize()` on the `contententry_editor` render endpoint, and a request with no login runs an operating-system command. The record tags a public write-up and `vbulletin2shell.com` as an exploit. NVD has not scored it.

The same patch levels fix two more that the vendor notice describes only as exposed user information. **[CVE-2026-137328](https://www.cve.org/CVERecord?id=CVE-2026-137328) is CVSS 3.1 7.5 High and CVSS 4.0 8.7 High:** a guest reads private messages. **[CVE-2026-137329](https://www.cve.org/CVERecord?id=CVE-2026-137329) is CVSS 4.0 7.1 High and CVSS 3.1 6.5 Medium:** a guest reads another user's cached search. VulnCheck is the CNA for both, and both were published the same minute. The researcher's page says both were patched on November 19.

vBulletin's own notice, posted 2026-11-19 at 2:20pm GMT-8, does not name a CVE and does not mention code execution. It says security issues in the search and private messaging APIs could expose extraneous user information, and it names the same three patch levels. The notice tells anyone on an older release to upgrade to 6.2.4 Patch Level 1. vBulletin Cloud was patched before that notice, and Cloud administrators have nothing to install. The link between that notice and CVE-2026-137330 is the CVE record, which lists the notice as the vendor advisory and the patch.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-03). The record does not report exploitation in the wild. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Vendor patch** | **2026-11-19 14:20 GMT-8** | Search and private-messaging issues. 6.2.4, 6.2.3, and 6.2.2 Patch Level 1. No CVE named. [Notice][vb] |
| **Public announcement** | **2026-12-02 16:29 UTC** | CVE-2026-137330. VulnCheck. CVSS 3.1 9.8 and CVSS 4.0 9.3. [CVE][cve] |
| **Last updated** | **2026-12-03 (America/New_York)** | New item. |

## Detection

The product is self-hosted vBulletin. The affected builds are anything before 6.2.2 Patch Level 1, 6.2.3 before 6.2.3 Patch Level 1, and 6.2.4 before 6.2.4 Patch Level 1. The vendor notice says an older release should move to 6.2.4 Patch Level 1, and the CVE record does not name a fixed build for a release older than 6.2.2. vBulletin Cloud is outside what an administrator installs. A version you cannot read is unknown, not safe. Reading the version changes no state.

## Remediation

1. On a self-hosted site, install **6.2.4 Patch Level 1**, **6.2.3 Patch Level 1**, or **6.2.2 Patch Level 1** for the line you run. The download is on the members' patch page, and the notice says the files overwrite the existing ones. A release older than 6.2.2 moves to 6.2.4 Patch Level 1.
2. vBulletin Cloud needs nothing from you. The notice says Cloud was patched before the self-hosted announcement.
3. The notice says a security patch can make the Suspect Files Diagnostic report files as altered. That report is not evidence of a compromise.
4. The patch does not show whether a command already ran.

## Verification

- The installed files are the patch level for that line, or 6.2.4 Patch Level 1 on an older line.
- Do not send an `[ATTACH=CONFIG]` tag to test it.

## Compromise response

The CVE record tags a public exploit and does not report exploitation in the wild. A command that ran as the web user before the patch is not undone by replacing the files. Look for a process or a file the web user should not have created. Finding none does not clear the site.

## Sources

- [CVE-2026-137330][cve] — published by VulnCheck 2026-12-02. CVSS 3.1 9.8 and CVSS 4.0 9.3. Before 6.2.2 Patch Level 1, 6.2.3 Patch Level 1, and 6.2.4 Patch Level 1. Lists the vendor notice as the patch.
- [vBulletin notice][vb] — posted 2026-11-19 14:20 GMT-8 by Wayne Luke. Search and private-messaging APIs. The same three patch levels. Cloud was already patched. Names no CVE.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-03. Not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-137330
[vb]: https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2
