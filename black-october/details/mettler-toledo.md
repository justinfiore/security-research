# Mettler-Toledo: a pH meter ships a remote account

**Last updated:** 2026-12-10 (America/New_York)

[Main Mettler-Toledo summary](../black-october-2026.md#mettler-toledo-a-ph-meter-ships-a-remote-account) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 CERT@VDE published [VDE-2026-172](https://certvde.com/en/advisories/VDE-2026-172/). CERT@VDE, the CNA, rates [CVE-2026-129107](https://www.cve.org/CVERecord?id=CVE-2026-129107) **CVSS 3.1 9.8 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The advisory was published and last updated 2026-12-01 at 11:00, and the CVE at 09:08 the same day. NVD has not scored it.

The SevenExcellence pH meter firmware contains a hard-coded remote user account. An attacker who has not logged in reads the credentials out of data the device exports and uses them to administer the meter: change settings or calibration, which the advisory says can make measurements wrong. Firmware **2.2.1 through 4.3.6** has the account. **4.3.7** still contains it, but the account is off unless an administrator turns Remote Control Mode on. The advisory's mitigation is to install 4.3.7 and leave that mode off. The models are S400, S500, S975, S700, S470, S475, S900, and S479.

A meter that is not reachable from a network is outside the remote path. The advisory does not report exploitation.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). The advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-12-01 11:00; timezone not stated** | VDE-2026-172, revision 1.0.0. CVSS 3.1 9.8. [Advisory][vde] |
| CVE record | 2026-12-01 09:08; timezone not stated | CERT@VDE is the CNA. |

## Detection

The meter is a SevenExcellence model in the list above. Firmware below **4.3.7** is inside the range. **4.3.7** is the mitigation only while Remote Control Mode stays off; the advisory says an administrator can turn it back on. Reading the firmware version changes no state.

## Remediation

1. Install firmware **4.3.7**. In that version the remote account is off by default, and only an administrator can turn Remote Control Mode on. Leave it off.
2. Keep the meter off the public internet. The advisory says to limit reach with a firewall, an access list, a VPN, or a management network.
3. Install firmware only from Mettler-Toledo.

The [vendor CSAF advisory](https://mettler-toledo.csaf-tp.certvde.com/.well-known/csaf/white/2026/vde-2026-172.json) says no fix is planned because the product line is being phased out. Version 4.3.7 is a mitigation, not a complete fix.

## Verification

- The meter reports firmware 4.3.7, and Remote Control Mode is off.
- Do not try the hard-coded account against the meter to test it.

## Compromise response

The advisory does not report exploitation. Installing 4.3.7 does not show whether the account was already used, and it does not undo a calibration change. Review the meter's settings and calibration history, and re-run a calibration you cannot account for.

## Sources

- [VDE-2026-172][vde] — published and last updated 2026-12-01 11:00. CVSS 3.1 9.8. Firmware 2.2.1 through 4.3.7. Models S400, S500, S975, S700, S470, S475, S900, S479. 4.3.7 leaves the account off unless an administrator enables it.
- [CVE-2026-129107](https://www.cve.org/CVERecord?id=CVE-2026-129107) — published 2026-12-01. CERT@VDE is the CNA.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Not listed.

[vde]: https://certvde.com/en/advisories/VDE-2026-172/
