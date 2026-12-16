# BlackVue K970X Plus: Boa CGI path overflow

**Last updated:** 2026-12-16 (America/New_York)

[Main BlackVue summary](../black-october-2026.md#blackvue-k970x-plus-boa-cgi-path-overflow) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-151106](https://www.cve.org/CVERecord?id=CVE-2026-151106) affects BlackVue K970X Plus firmware **1.003**. VulDB, the CNA, says that the `path` argument to the Boa CGI component's `/res/System/www/blackvue_log.cgi` can cause a stack-based buffer overflow in `main`. It says an attack can be launched remotely and assigns CVSS 4.0 and CVSS 3.1 scores of **10.0 Critical**. The record's vectors include network attack, no privileges or user interaction, high confidentiality, integrity, and availability impact, and `E:P` proof-of-concept exploit maturity. The CNA describes a published exploit that “may be used”; this is a public-exploit claim, not evidence of in-the-wild exploitation.

The CNA lists only version 1.003 as affected; it does not establish the status of earlier or later firmware. BlackVue's public firmware page lists version 1.003, dated 2026-01-28, with Wi-Fi, LTE-module, and general-stability changes, but does not identify this CVE or a security fix. VulDB says BlackVue was contacted early and did not respond. No vendor-confirmed fixed version, security advisory, or supported mitigation was available in the sources reviewed for this guide; that is an **unknown fix status**, not evidence that no future fix will exist.

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). The VulDB CNA record claims a published exploit, but does not claim observed exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Vendor firmware 1.003 | 2026-01-28; time/TZ unknown | BlackVue lists Wi-Fi, CM100G LTE-module, and general-stability changes. It does not mention CVE-2026-151106. [BlackVue firmware page][firmware] |
| Private discovery/report | Unknown | The CNA says the vendor was contacted early, but does not provide a report or contact date. [VulDB CNA record][vuldb-cve] |
| **Public advisory disclosure** | **2026-12-13 00:00 UTC** | VulDB's CNA record timeline says “Advisory disclosed.” [CVE record][cve-api] |
| CVE published | 2026-12-14 11:15:14 UTC | CVE Program metadata lists VulDB as the assigner. [CVE record][cve-api] |
| Vendor response/fix | Unknown | VulDB says the vendor did not respond. The reviewed BlackVue firmware page names no CVE-specific fix. [VulDB CNA record][vuldb-cve] [BlackVue firmware page][firmware] |
| **Last updated** | **2026-12-16 (America/New_York)** | New guide; no vendor-confirmed remediation identified. |

## Detection

1. Inventory BlackVue **K970X Plus** devices and record their installed firmware from device-management records or the device's normal administration interface. Treat a confirmed **1.003** installation as affected because that is the only version the CNA explicitly lists. Do not infer that unlisted versions are safe.
2. Identify whether a device-management or web interface is reachable from untrusted networks, including through port forwarding, a cloud-managed remote-access path, or an overly broad local-network segment. The CNA describes a remote attack, but does not document the exposure configuration or a safe diagnostic request.
3. Preserve available device, firewall, router, and remote-access logs for unexpected connections to the device-management interface. Neither BlackVue nor VulDB publishes a reliable log signature or indicator of compromise for this CVE; generic connection evidence requires investigation and does not establish exploitation.

An absent inventory record, inaccessible device, missing logs, or lack of an indicator cannot prove that a device is not vulnerable or was not compromised. Do not test applicability by sending an overflow-oriented request.

## Remediation

1. **Do not treat firmware 1.003 as a fix.** BlackVue's page presents it as a 2026-01-28 firmware release, and the CNA names that same version as affected. The listed changelog does not mention this CVE. [BlackVue firmware page][firmware] [VulDB CNA record][vuldb-cve]
2. Until BlackVue publishes a CVE-specific fixed firmware version or supported mitigation, remove the device-management interface from direct internet exposure. Do not create port forwards for it; restrict access to administrators on a trusted network or a controlled remote-access path. This reduces reachable attack surface but is not a vendor-confirmed fix.
3. Segment affected cameras from business systems and restrict inbound management access to the minimum trusted administrators. Maintain an inventory so a vendor release can be evaluated and deployed promptly. These are exposure-reduction controls, not proof that the vulnerability is closed.
4. Monitor BlackVue's K970X Plus firmware page and support channels for a release that explicitly identifies CVE-2026-151106 or otherwise confirms the fix. Verify its applicability and release notes before deployment; no fixed version should be assumed from a version-number increase alone.

## Verification

- Confirm the model and running firmware from an authorized administrative view or maintained asset record. A verified version 1.003 remains in scope; an unlisted version has an unknown status rather than a clean result.
- Verify that untrusted networks cannot initiate connections to the camera's management interface, including through perimeter forwarding rules and remote-access gateways. This verifies the compensating control, not a patch.
- When BlackVue publishes a supported fix, confirm the running firmware equals the vendor-named fixed version and retain the source and upgrade result. Do not execute a proof of concept or malformed request to validate remediation.

## Compromise response

If an affected device was reachable from an untrusted network or logs show suspicious management access, preserve relevant device configuration, firmware-version evidence, and network logs before resetting or upgrading it. Investigate adjacent network systems for unauthorized access paths and follow the organization's incident-response process. A network restriction or later firmware update cannot determine whether access occurred before it was applied.

Because the sources reviewed do not provide vendor indicators, recovery instructions, or a confirmed fixed firmware version, coordinate any reset, credential change, replacement, or firmware deployment with BlackVue support and the organization's operational requirements. Preserve evidence and validate camera operation after any approved change.

## Sources

- [VulDB CNA CVE record][vuldb-cve] — affected product/version, component and path, remote attack description, CVSS 10.0 Critical ratings, public-exploit claim, and claimed vendor non-response.
- [CVE Program record][cve-api] — published CVE record, VulDB CNA metadata, affected version, metrics, and disclosure timeline.
- [BlackVue K970X Plus firmware page][firmware] — vendor's public 1.003 firmware listing and 2026-01-28 changelog; it does not identify a CVE-2026-151106 remediation.
- [CISA KEV JSON][kev] — catalog 2026.12.15, checked 2026-12-16; CVE-2026-151106 is not listed.

[vuldb-cve]: https://vuldb.com/cve/CVE-2026-151106
[cve-api]: https://www.cve.org/CVERecord?id=CVE-2026-151106
[firmware]: https://media.blackvue.com/k970x-plus-firmware
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
