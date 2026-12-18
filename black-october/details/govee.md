# Govee Home: cloud account takeover and smart-device control

**Last updated:** 2026-12-18 (America/New_York)

[Main Govee Home summary](../black-october-2026.md#govee-home-cloud-account-takeover-and-smart-device-control) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Two Govee Home cloud vulnerabilities enabled unauthenticated remote account takeover and, through the affected account's existing permissions, control of its connected Govee devices. **CVE-2026-127225** is a hard-coded JWT signing secret in Govee Home for Android through **7.6.21**; the [VulnCheck CNA record](https://www.cve.org/CVERecord?id=CVE-2026-127225) rates it CVSS 4.0 **9.3 Critical** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`) and CVSS 3.1 **9.1 Critical**. **CVE-2026-127226** is an unthrottled four-digit password-reset verification flow in Govee's cloud API before **2026-11-16**; its [VulnCheck CNA record](https://www.cve.org/CVERecord?id=CVE-2026-127226) has the same scores. These CNA ratings meet this collection's admission threshold.

The independent researcher's December 17 disclosure records controlled tests of both account-takeover paths and the downstream ability to share, schedule, and control devices. It says Govee deployed server-side fixes for token forgery on 2026-11-05 and password-reset lockout on 2026-11-16; the researcher re-tested those two fixes. The CNA records independently describe those server-side fix dates. The researcher separately reports other authorization and device-control findings as resolved in Govee's remediation tracker, but those findings do not have distinct published CVEs in the sources reviewed.

**CISA KEV:** Not listed for CVE-2026-127225 or CVE-2026-127226 in catalog **2026.12.17**, checked 2026-12-18. Absence from KEV is not evidence that exploitation did not occur. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Source limitations](#source-limitations)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Research begins | 2026-09-30; time/TZ unknown | Independent research using test accounts, according to the [researcher disclosure][research]. |
| Private report to Govee | 2026-10-03; time/TZ unknown | The researcher reports notifying Govee's security address. [Researcher disclosure][research] |
| Token-forgery server-side fix | 2026-11-05; time/TZ unknown | The CNA says forged tokens are rejected after this date; the researcher says they independently re-tested the fix on 2026-11-15. [CVE-2026-127225][cve-127225] [Findings table][findings] |
| Password-reset server-side fix | 2026-11-16; time/TZ unknown | The CNA says repeated incorrect codes are now rejected; the researcher reports re-testing the lockout on 2026-12-01. [CVE-2026-127226][cve-127226] [Findings table][findings] |
| Public disclosure and CVE publication | 2026-12-17; time/TZ unknown | The researcher publicly disclosed the report. CVE Program metadata records publication at 16:12:30 UTC for CVE-2026-127225 and 16:13:13 UTC for CVE-2026-127226. [Researcher disclosure][research] [CVE-2026-127225][cve-127225] [CVE-2026-127226][cve-127226] |
| **Last updated** | **2026-12-18 (America/New_York)** | New guide based on the CNA records, researcher disclosure, Govee's public advisory index, and KEV feed. |

## Detection

1. Inventory Android installations of `com.govee.home`. The CNA lists Govee Home versions through **7.6.21** as affected by CVE-2026-127225. It separately lists Govee's `app2.govee.com` cloud API before 2026-11-05 as affected. A currently installed 7.6.21-or-earlier app establishes historical exposure to the client-side secret; it does not by itself establish that the now server-side-enforced token-forgery condition remains exploitable. [CVE-2026-127225][cve-127225]
2. Identify Govee accounts that were active before the server-side fixes and the devices, automations, scenes, shared users, and voice-assistant integrations attached to them. The researcher reports that the takeover chain could expose device inventories, share devices, and create or act on automations. [Researcher disclosure][research] [Findings table][findings]
3. In each account's normal Govee Home interface, review unfamiliar device shares, automations/scenes, and Alexa, Google, or IFTTT linkages. This is a precaution based on the researcher's owner checklist, not a vendor-published compromise indicator. Govee and the CNA records reviewed do not publish log signatures, indicators of compromise, or a supported diagnostic request for either CVE. [Researcher disclosure][research]

Missing account history, no unfamiliar configuration, or an app version outside the CNA's stated range cannot prove an account was not accessed. Do not test a reset flow by guessing codes or test token validation by forging a session.

## Remediation

1. Treat the cloud-side fixes as the documented remediation: the CVE records state that Govee rejected forged tokens after **2026-11-05** and added failed-code lockout after **2026-11-16**. Both are service-side changes, so the CNA records do not name a client release that an owner can install to prove either correction. [CVE-2026-127225][cve-127225] [CVE-2026-127226][cve-127226]
2. Keep Govee Home updated through the platform's normal update channel, but do not represent a newer app version as the documented fix for these CVEs: no accessible primary source reviewed names one. There is likewise no firmware remediation specified for these two cloud-account flaws.
3. As a precaution for accounts active during the vulnerable period, replace the Govee account password with a unique value, remove unrecognized device shares, delete unrecognized automations/scenes, and unlink unused voice-assistant integrations. These are the researcher's post-disclosure owner checks; they reduce residual unauthorized access but do not retrospectively determine whether access occurred. [Researcher disclosure][research]
4. For safety-relevant connected appliances, do not rely on a cloud account setting as the only safeguard. The researcher specifically advises reviewing Smart Water Timer schedules and shares, and not leaving a Smart Kettle Pro H717A empty, plugged in, connected, and unattended. Its separate kettle observations and the vendor's explanation were not assigned one of these CVEs; keep that distinction when prioritizing remediation. [Researcher disclosure][research]

## Verification

- Record the installed Android app version and the date the account/device inventory was reviewed. For the two CVEs, a current app version alone is not verification because the documented fixes were applied by Govee's cloud service.
- Confirm that every listed share, automation/scene, and voice-assistant linkage has an expected owner and purpose. This verifies the account review, not the absence of prior access.
- Ask Govee support to confirm the account is using the corrected cloud service if an organization needs vendor assurance. Neither CNA record supplies a safe customer-facing endpoint or test procedure. Do not attempt forged tokens, password-reset brute force, cross-account sharing, or device commands as a remediation test.

## Compromise response

If an account has unknown shares, automations, voice integrations, unexpected device state changes, or other evidence of unauthorized access, preserve screenshots and available account/device history before removing access. Change the account password, remove the unexpected configuration, and contact Govee security or support with the account and device details. For connected water, heating, or other safety-relevant devices, place the device in a safe state using its normal local controls while the account is investigated.

The sources reviewed do not provide vendor forensic indicators or a way to determine whether a forged session or reset takeover occurred before the server-side fixes. A password change or configuration cleanup therefore restores control but cannot establish the extent of prior access.

## Source limitations

Govee's live [Security Advisories page][govee-advisories] displayed “There are no published security advisories” when checked on 2026-12-18. The advisory paths reported in contemporaneous coverage (`GOVEE-SA-2026-001`, `-002`, and `-003`) currently render Govee's generic security-contact page rather than an advisory. This guide consequently attributes CVSS, affected ranges, and fix dates to the published VulnCheck CNA records; it does not attribute a severity score to Govee.

The researcher's findings table says Govee marked all 37 findings resolved in its private remediation tracker, but only the two account-takeover findings above have published CNA records in the reviewed primary sources. The downstream device-control discussion documents impact and account-review steps; it is not a separate vendor/CNA-scored vulnerability list.

## Sources

- [CVE-2026-127225 VulnCheck CNA record][cve-127225] — affected Android app/API ranges, CVSS 4.0 9.3 Critical and CVSS 3.1 9.1 Critical, account-takeover impact, and 2026-11-05 server-side fix.
- [CVE-2026-127226 VulnCheck CNA record][cve-127226] — affected cloud API range, CVSS 4.0 9.3 Critical and CVSS 3.1 9.1 Critical, password-reset account takeover, and 2026-11-16 lockout fix.
- [Sammy Azdoufal's researcher disclosure][research] and [consolidated findings][findings] — public disclosure date, controlled-test scope, downstream account/device-control impact, remediation re-tests, and owner precautions.
- [Govee Security Advisories][govee-advisories] — vendor-owned public advisory index; checked 2026-12-18 and showed no published advisories.
- [CISA KEV JSON feed][kev] — catalog 2026.12.17, checked 2026-12-18; neither CVE is listed.

[cve-127225]: https://www.cve.org/CVERecord?id=CVE-2026-127225
[cve-127226]: https://www.cve.org/CVERecord?id=CVE-2026-127226
[research]: https://github.com/xn0tsa/make-yourself-at-home/blob/f33b200ce87c0bf17d979775073a3f6ced194a94/README.md
[findings]: https://github.com/xn0tsa/make-yourself-at-home/blob/f33b200ce87c0bf17d979775073a3f6ced194a94/FINDINGS.md
[govee-advisories]: https://security.govee.com/security-advisories
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
