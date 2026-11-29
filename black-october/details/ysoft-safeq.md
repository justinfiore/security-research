# Y Soft SAFEQ: a client reads another workstation's files

**Last updated:** 2026-11-29 (America/New_York)

[Main Y Soft SAFEQ summary](../black-october-2026.md#y-soft-safeq-a-client-reads-another-workstations-files) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**MITRE rates [CVE-2026-138346](https://www.cve.org/CVERecord?id=CVE-2026-138346) CVSS 3.1 8.7 High.** The vector is `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:H/A:N`. Y Soft's advisory, last updated November 29, 2026, prints the same score and now names the CVE. The record published November 29. Someone who already has access to a workstation running the SAFEQ Cloud PC Client, and who knows the customer's environment and the targeted workstation, can read files on another workstation running that client in the same organization. Print jobs stored on the workstation, in local or hybrid mode, are the most exposed. Y Soft says the issue is not limited to those modes, that normal use of the client does not trigger it, and that access from outside the organization is not possible. A server-side safeguard deployed October 21 blocks the ways Y Soft knows of exploiting it. Y Soft says that check cannot fully protect a workstation that is still on a vulnerable client. The client fix is **2026.09.03.4**.

**MITRE rates [CVE-2026-138345](https://www.cve.org/CVERecord?id=CVE-2026-138345) CVSS 3.1 7.1 High.** The vector is `CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N`. The same advisory prints that score. On Windows, an install or reinstall that used `/USESERVICEACCOUNT` or `/RESETCONFIG` left the client's data folder under `C:\ProgramData` readable and writable by every local user. On a shared workstation or a Remote Desktop Session Host server, another user of that machine can read or change print jobs, the client configuration, and files the client downloaded for updates. A single-user workstation has no second user to do that. An install that did not use either option is outside this flaw. The same **2026.09.03.4** build applies the restrictive permissions. Y Soft says that with the reset-configuration option, the next client update already restored the correct permissions.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-29) for either CVE. The advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Server-side safeguard | 2026-10-21; time/TZ unknown | Y Soft says this blocks the known ways of exploiting the cross-workstation flaw, including clients not yet updated. It does not fully protect a vulnerable client. [Advisory][adv] |
| Advisory | 2026-11-25; time/TZ unknown | Both issues, both scores, client **2026.09.03.4**. The page then said a CVE was requested. [Advisory][adv] |
| **Public announcement** | **2026-11-29 05:50:11 UTC and 06:01:53 UTC** | MITRE published [CVE-2026-138345][cve345] at 05:50:11 UTC and [CVE-2026-138346][cve346] at 06:01:53 UTC. The scores match the advisory. |
| Advisory names the CVEs | 2026-11-29; time/TZ unknown | The page now says "Last updated: November 29, 2026 (CVEs added)" and prints both IDs. Scores and the client floor are unchanged. [Advisory][adv] |
| **Last updated** | **2026-11-29 (America/New_York)** | The advisory now prints the CVE IDs. |

## Detection

This is the SAFEQ Cloud PC Client, the desktop print client, not the SAFEQ Cloud service and not an on-premises SAFEQ appliance.

Read the installed client version on each Windows and macOS workstation. Y Soft says anything before **2026.09.03.4** is inside the cross-workstation flaw. A version you cannot read is unknown, not safe.

The folder-permissions flaw is narrower:

| Install | Status |
|---|---|
| Windows, installed or reinstalled with `/USESERVICEACCOUNT` or `/RESETCONFIG`, before 2026.09.03.4 | Inside CVE-2026-138345, and only where another local user exists. |
| Windows, installed without those options | Outside CVE-2026-138345. Still inside CVE-2026-138346 until 2026.09.03.4. |
| macOS | Outside CVE-2026-138345. Inside CVE-2026-138346 until 2026.09.03.4. |
| 2026.09.03.4 or later | Fixes both, per the advisory. |

Reading the version and the install options changes no state.

## Remediation

1. **Update the SAFEQ Cloud PC Client on every Windows and macOS workstation to 2026.09.03.4 or later.** Automatic updates roll out gradually. To update now, deploy the client through the usual software distribution.
2. **Rebuild golden images and packaged installers.** A workstation deployed from a master image or a customer-built package does not pick up the automatic update the same way. Update the image or package and redeploy it.
3. **Nothing to change on the SAFEQ Cloud service.** Y Soft says the October 21 safeguard is already in place. That safeguard is not a substitute for the client update.
4. The update does not show whether another workstation already read a print job, or whether another local user already read the data folder.

## Verification

- Each workstation reports SAFEQ Cloud PC Client **2026.09.03.4 or later**. A golden image that still contains an older client puts the next deployment back inside both flaws.
- On a Windows host that was installed with `/USESERVICEACCOUNT` or `/RESETCONFIG`, the data folder under `C:\ProgramData` is no longer writable by every local user. Y Soft says only SYSTEM, Administrators, and, when configured, the client service account have access.

## Compromise response

- For [CVE-2026-138346](https://www.cve.org/CVERecord?id=CVE-2026-138346), a print job stored on the workstation before the client update may already have been read from another workstation in the same organization. The update does not tell you whether that happened. Y Soft says access from outside the organization is not possible.
- For [CVE-2026-138345](https://www.cve.org/CVERecord?id=CVE-2026-138345), another user of a shared Windows workstation or an RDSH server may already have read or changed print jobs, the client configuration, or a downloaded update file in that folder. The update does not undo a change already made there.

## Sources

- [Y Soft advisory][adv] — last updated November 29, 2026, with the note "CVEs added". Both issues, now headed with the CVE IDs. Client **2026.09.03.4**. Server-side safeguard on October 21. Scores unchanged from the November 25 text.
- [CVE-2026-138346][cve346] — MITRE, published 2026-11-29 06:01:53 UTC. CVSS 3.1 8.7 High (`CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:H/A:N`). SAFEQ Cloud PC Client for Windows and macOS before 2026.09.03.4.
- [CVE-2026-138345][cve345] — MITRE, published 2026-11-29 05:50:11 UTC. CVSS 3.1 7.1 High (`CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N`). Windows only, and only with `/USESERVICEACCOUNT` or `/RESETCONFIG`.
- [CISA KEV JSON feed][kev] — neither CVE is listed (catalog 2026.11.27, checked 2026-11-29).

[adv]: https://docs.ysoft.cloud/docs/latest/safeq-cloud/security-advisory-safeq-cloud-client-update-for-y-soft-safeq-cloud-october-2026
[cve346]: https://www.cve.org/CVERecord?id=CVE-2026-138346
[cve345]: https://www.cve.org/CVERecord?id=CVE-2026-138345
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
