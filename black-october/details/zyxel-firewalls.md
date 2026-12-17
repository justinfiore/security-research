# Zyxel firewalls: CGI authentication bypass

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2022-0342](https://www.cve.org/CVERecord?id=CVE-2022-0342) is an authentication bypass in the CGI program of several Zyxel firewall families.** Zyxel, the CNA, rates it CVSS 3.1 9.8 Critical (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). An unauthenticated attacker can bypass web authentication and obtain device administration. Zyxel's advisory covers supported USG/ZyWALL, USG FLEX, ATP, VPN, and NSG firmware families and names a fixed version for each. [Zyxel advisory][advisory] [CVE record][cve]

**CISA KEV:** Listed — added 2026-12-16, federal due date 2026-12-19. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Zyxel advisory | 2022-03-29; time/TZ unknown | Initial publication in Zyxel's revision history. [Advisory][advisory] |
| CVE published | 2022-03-28 12:05:11 UTC | Zyxel CNA record. [CVE record][cve] |
| NSG standard patch target | 2022-06 (exact date not established) | Zyxel planned V1.33 Patch 5 for mid-June; the advisory also offers hotfix V1.33p4_WK11 through support. [Advisory][advisory] |
| CISA KEV addition | 2026-12-16 | Federal due date 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory every Zyxel firewall, including standby/HA units, and record its model, managed firmware string, and internet or untrusted-network administration exposure.
2. Match the running firmware to Zyxel's model-family table: USG/ZyWALL ZLD 4.20–4.70, USG FLEX ZLD 4.50–5.20, ATP ZLD 4.32–5.20, VPN ZLD 4.30–5.20, and NSG 1.20–1.33 Patch 4 are affected.
3. Do not infer that a discontinued model is fixed because Zyxel's table covers products within warranty and support. Confirm its status with Zyxel or replace it.
4. Preserve administrator, configuration-change, and web-management logs. Zyxel has not published indicators or a request signature; absent logs are not proof that an attacker did not access the device.

## Remediation

1. Install the fixed release that matches the firewall family: **USG/ZyWALL ZLD 4.71**, **USG FLEX ZLD 5.21 Patch 1**, **ATP ZLD 5.21 Patch 1**, or **VPN ZLD 5.21**. Use the vendor's current firmware source for a particular model.
2. For **NSG**, obtain Zyxel's V1.33p4_WK11 hotfix or confirm with support that the standard **V1.33 Patch 5** release is the appropriate replacement. Zyxel says to request the hotfix from local support.
3. Keep web management restricted to a dedicated administrative network. This reduces reachability but does not repair a vulnerable CGI program.
4. Back up the configuration before upgrading, validate the upgrade on HA peers, and do not restore a potentially attacker-modified configuration without review.

## Verification

- Confirm each device, including HA peer, reports the intended fixed firmware version.
- Confirm administrators can use the normal management path and that the management interface is restricted to intended networks.
- Do not send an authentication-bypass request to a live device as a test.

## Compromise response

- Preserve configuration and logs before cleanup. A listed CVE confirms exploitation exists in the wild, not that a particular device was reached.
- Review local administrator accounts, remote-management exposure, VPN configuration, firewall policies, DNS settings, certificates, and unexpected configuration exports or changes.
- Rotate administrator, VPN, API, and directory-service credentials stored on a device if investigation indicates exposure. Firmware installation does not remove an account or configuration change made before the update.

## Sources

- [Zyxel firewall advisory][advisory] — vulnerable supported families, fixed firmware, NSG hotfix/support instruction, and revision history.
- [CVE record][cve] — Zyxel CNA score, vector, and product ranges.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16; listing and federal due dates.

[advisory]: https://www.zyxel.com/global/en/support/security-advisories/zyxel-security-advisory-for-authentication-bypass-vulnerability-of-firewalls
[cve]: https://www.cve.org/CVERecord?id=CVE-2022-0342
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
