# Movable Type: the installer runs a command

**Last updated:** 2026-12-09 (America/New_York)

[Main Movable Type summary](../black-october-2026.md#movable-type-the-installer-runs-a-command) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 Six Apart published a notice for Movable Type. JPCERT/CC rates [CVE-2026-125615][cve] **CVSS 3.0 9.8 Critical** and **CVSS 4.0 9.3 Critical**. The CVSS 3.0 vector is `CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The CVSS 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`. Six Apart's internal number is MTC-31923. A request with no login to `mt-wizard.cgi` runs an operating-system command. Six Apart says attacks exploiting this vulnerability have been observed. JPCERT/CC repeats that statement.

On 2026-12-09, JPCERT/CC's JVN published the downstream PowerCMS impact: **PowerCMS 5.00–5.44, 6.00–6.84, and 7.00–7.2** are affected by the same CVE. PowerCMS is a separate Alfasado product. Use Alfasado's PowerCMS remediation, not a Movable Type release package.[powercms-jvn]

The installer script is only needed while Movable Type is first installed. JVN says Movable Type 3.3 and later are affected, including versions that are end of life, and including Movable Type Cloud Edition. Cloud Edition was fixed in the December 1, 2026 updates.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). Six Apart and JPCERT/CC say attacks have been observed. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement and fix** | **2026-12-01; time/TZ unknown** | Six Apart released 9.3.2, 9.0.12, and 8.8.8, and said attacks have been observed. [Notice][mt] |
| JVN and JPCERT alert | 2026-12-01; time/TZ unknown | JVN#73624238 and JPCERT-AT-2026-0036. Premium floors are named here and not on the English notice. [JVN][jvn] |
| PowerCMS downstream disclosure and remediation files | 2026-12-09; time/TZ unknown | JPCERT/CC published JVN#47533099 for PowerCMS. Alfasado published PowerCMS patch files for customers unable to delete the installer; the file download requires support-site sign-in. [JVN][powercms-jvn] · [Alfasado patch notice][powercms-patches] |

## Detection

The script is `mt-wizard.cgi` in the Movable Type directory. A supported software edition below the floor for its line is inside the range:

- 9.3.x through **9.3.1**, fixed in **9.3.2**
- 9.0.x through **9.0.11**, fixed in **9.0.12**
- 8.8.x through **8.8.7**, fixed in **8.8.8**

JVN also names Movable Type Premium: 9.3.x through 9.3.1, 9.0.x through 9.0.11, and the MT8 series through **2.19**. Those are fixed in Premium **9.3.2**, **9.0.12**, and **2.20**. The English Six Apart notice does not print the Premium floors. Movable Type 8.0.x reached end of life on 2026-11-05, and Six Apart says it is still affected. JVN says every unpatched release from 3.3 onward is affected, including end-of-life releases. Movable Type Cloud Edition is a hosted service; JVN says the December 1, 2026 updates already fixed it.

A copy of `mt-wizard.cgi` that is still on disk is the condition the workaround exists to remove. Reading the directory changes no state.

### PowerCMS

The PowerCMS ranges are distinct from the Movable Type release lines above: **5.00–5.44**, **6.00–6.84**, and **7.00–7.2** are affected.[cve] JVN also says PowerCMS Cloud and unsupported PowerCMS 4 and earlier are affected.[powercms-jvn] Do not infer a PowerCMS version or patch status from a Movable Type version number.

## Remediation

1. **Movable Type only:** upgrade a software edition to **9.3.2, 9.0.12, or 8.8.8**, or later on that line. Upgrade Premium to **9.3.2, 9.0.12, or 2.20**. 8.0.x has no fix on its own line; Six Apart says to move to 8.8.8 or later. These Movable Type fixes are not PowerCMS patches.
2. **Self-managed PowerCMS:** delete `mt-wizard.cgi`; Alfasado says it is unnecessary after installation, including in PSGI deployments. If deletion cannot be performed, obtain and apply Alfasado's **PowerCMS 7.2 / 6.84 / 5.44 patch files** from its support site. The patch download requires sign-in, and Alfasado says it is unnecessary when `mt-wizard.cgi` is already deleted.[powercms-notice] [powercms-patches]
3. **PowerCMS Cloud:** do not install a Movable Type update or a PowerCMS patch file. Alfasado says maintenance had disabled `mt-wizard.cgi` in every environment by 2026-12-04, so customers need no action.[powercms-jvn]
4. **Movable Type Cloud Edition:** has nothing to install. JVN says the December 1 updates already fixed it.

## Verification

- Identify whether the installation is Movable Type or PowerCMS before selecting a remedy. For Movable Type, the running release is one of the floors above, or `mt-wizard.cgi` is gone from the server.
- For self-managed PowerCMS, verify that `mt-wizard.cgi` is gone; if it must remain, verify the applicable Alfasado patch file with the vendor's support documentation. Do not use a Movable Type release number as PowerCMS patch evidence.
- Do not send a request to the installer to test it.

## Compromise response

Six Apart says attacks have been observed and, through JPCERT/CC, that it has published how to investigate a compromise. This guide did not read that investigation page. The cited PowerCMS notices establish downstream impact and remediation; they do not say that attacks targeting PowerCMS were observed. The upgrade, applying a PowerCMS patch, and deleting the script do not show whether a command already ran. Review the web server log for requests to `mt-wizard.cgi` after installation, and review administrator accounts and files the web server user can write.

## Sources

- [Movable Type 9.3.2 / 9.0.12 / 8.8.8 Released][mt] — Six Apart, 2026-12-01. MTC-31923 / CVE-2026-125615. Attacks observed. Delete `mt-wizard.cgi` if you cannot upgrade. 8.0.x reached end of life on 2026-11-05.
- [JVN#73624238][jvn] — published and last updated 2026-12-01. CVSS 3.0 9.8 and CVSS 4.0 9.3. Affected ranges, including Premium and Cloud Edition. The developer states that attacks have been observed.
- [JPCERT-AT-2026-0036](https://www.jpcert.or.jp/english/at/2026/at260036.html) — last update 2026-12-01. Repeats the affected ranges and says Six Apart has published compromise-investigation information.
- [CVE-2026-125615][cve] — updated 2026-12-09. Names PowerCMS affected from 5.00 through 5.44, 6.00 through 6.84, and 7.00 through 7.2.
- [JVN#47533099][powercms-jvn] — JPCERT/CC, published and last updated 2026-12-09. PowerCMS-specific advisory, affected families, installer deletion workaround, and PowerCMS Cloud status.
- [CVE-2026-125615 における PowerCMS への影響について][powercms-notice] — Alfasado, updated 2026-12-09. Vendor's PowerCMS impact and self-managed installation guidance.
- [PowerCMS 7.2 / 6.84 / 5.44 patch files][powercms-patches] — Alfasado, 2026-12-09. Vendor patch-file notice for customers unable to delete `mt-wizard.cgi`; download requires support-site sign-in.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Not listed.

[mt]: https://movabletype.org/news/2026/12/mt-932-released.html
[jvn]: https://jvn.jp/en/jp/JVN73624238/
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-125615
[powercms-jvn]: https://jvn.jp/en/jp/JVN47533099/
[powercms-notice]: https://www.powercms.jp/news/cve-2026-125615.html
[powercms-patches]: https://www.powercms.jp/news/release-fix-202612.html
