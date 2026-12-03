# Android: the December patch, a local permission bypass and a video decoder

**Last updated:** 2026-12-03 (America/New_York)

[Main guide](../black-october-2026.md#android-the-december-patch-a-local-permission-bypass-and-a-video-decoder)

Google published the [Android 17 QPR2 security release notes](https://source.android.com/docs/security/bulletin/android-17-qpr2) on December 1, 2026. The notes list 85 flaws. Google rates one **Critical**: [CVE-2026-45530](https://www.cve.org/CVERecord?id=CVE-2026-45530), an elevation of privilege in the System component. The rest are High. A device is protected when it runs Android 17 QPR2 with a security patch level of **2026-12-01** or later. Google says it has had no reports of active customer exploitation or abuse of these issues.

**Google's Android team is the CNA for [CVE-2026-45530](https://www.cve.org/CVERecord?id=CVE-2026-45530), and the record carries no score of its own.** The description is a permission bypass in `ParseManifest` of `apex_manifest.cpp`: improper input validation, local escalation of privilege, no additional privileges needed, and no user interaction. The record names Android **17-qpr2** as the affected version. **CISA's enrichment scores it CVSS 3.1 8.4 High**, vector `CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. Google's Critical rating and CISA's 8.4 measure different things. The release notes say Google's rating assumes the platform's mitigations are off or bypassed. NVD has not scored it.

The same notes rate three remote-code-execution flaws High, all in System. [CVE-2026-59024](https://www.cve.org/CVERecord?id=CVE-2026-59024) is an out-of-bounds write in the MPEG-2 decoder, `impeg2d_dec_i_mb_params`. **CISA's enrichment scores that one CVSS 3.1 9.8 Critical**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. Google's own rating for it stays High. [CVE-2026-59039](https://www.cve.org/CVERecord?id=CVE-2026-59039) is a race in the IP Multimedia Subsystem. [CVE-2026-49928](https://www.cve.org/CVERecord?id=CVE-2026-49928) is an integer overflow that the notes list as remote code execution. Each record names Android 17 QPR2 and does not say how an attacker reaches the code.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-03) for CVE-2026-45530 or CVE-2026-59024. Google reports no active exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-12-01; time/TZ unknown** | Android 17 QPR2 security release notes, version 1.0. [Bulletin][bulletin] |
| CVE records | 2026-12-01 20:13 UTC and 20:14 UTC | CVE-2026-45530 and CVE-2026-59024. Google is the CNA. Neither record has a vendor score. |
| **Last updated** | **2026-12-03 (America/New_York)** | New item. |

## Detection

The check is the security patch level, not the Android version alone. The notes say an Android 17 QPR2 device with a patch level of **2026-12-01** or later addresses every issue in this bulletin, and that AOSP's own QPR2 release defaults to that date. QPR2 builds began reaching Pixel phones earlier, with November patch levels, so a phone that already says Android 17 QPR2 can still be behind this bulletin. A patch level you cannot read is unknown, not safe. Reading it changes no state.

## Remediation

1. Install the update that brings the security patch level to **2026-12-01** or later, and reboot. On a Pixel, that is the December update. A phone from another maker takes that maker's build, and the notes say partners were notified before publication.
2. The notes do not name a workaround for a device that cannot take the update.

## Verification

- Settings shows a security patch level of 2026-12-01 or later.
- Do not send a crafted video to test the decoder.

## Compromise response

Google reports no active exploitation of this set. The update does not show whether a local process already used the permission bypass, or whether a video was already decoded by the affected code. The notes publish no indicator.

## Sources

- [Android 17 QPR2 security release notes][bulletin] — published December 1, 2026, version 1.0. CVE-2026-45530 is the one Critical, an elevation of privilege in System. CVE-2026-59024, CVE-2026-59039, and CVE-2026-49928 are High remote code execution. Protected at patch level 2026-12-01. No reports of active exploitation.
- [CVE-2026-45530](https://www.cve.org/CVERecord?id=CVE-2026-45530) — published 2026-12-01. Google is the CNA and publishes no score. Affected at 17-qpr2. CISA-ADP scores it CVSS 3.1 8.4.
- [CVE-2026-59024](https://www.cve.org/CVERecord?id=CVE-2026-59024) — published 2026-12-01. Google rates it High in the bulletin and publishes no score on the record. CISA-ADP scores it CVSS 3.1 9.8.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-03. Neither CVE is listed.

[bulletin]: https://source.android.com/docs/security/bulletin/android-17-qpr2
