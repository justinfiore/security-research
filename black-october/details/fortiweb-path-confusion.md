# Fortinet FortiWeb: unauthenticated GUI path confusion

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-142383](https://www.cve.org/CVERecord?id=CVE-2026-142383) is a path-traversal flaw in the FortiWeb GUI that lets an unauthenticated remote attacker bypass authentication and make requests as an administrator.** Fortinet rates it CVSS 3.1 9.8 Critical (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/E:H/RL:O/RC:C`). It affects FortiWeb 8.0.2–8.0.5, 7.6.5–7.6.9, 7.4.10–7.4.13, and 7.2.12. Fortinet's December 14 revision says Known Exploited No, but CISA added the CVE to KEV two days later. [Fortinet FG-IR-26-280][advisory] [CVE record][cve]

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
| Fortinet advisory and fixes | 2026-12-09; time/TZ unknown | FG-IR-26-280 initial publication. [Advisory][advisory] |
| CVE published | 2026-12-09 21:58:39 UTC | Fortinet CNA record. [CVE record][cve] |
| Advisory revised | 2026-12-14; time/TZ unknown | Fortinet updated the affected-version information. [Advisory][advisory] |
| CISA KEV addition | 2026-12-16 | Federal due date 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory every FortiWeb appliance, VM, HA member, and cloud instance; record its firmware version and whether the GUI is reachable from the internet or any untrusted network.
2. Compare the running version with Fortinet's affected table: 8.0.2–8.0.5, 7.6.5–7.6.9, 7.4.10–7.4.13, and 7.2.12. A version absent from that table is not a blanket statement about unsupported lines.
3. Preserve administrative-access, configuration-change, and web-request logs before altering the device. Fortinet's advisory supplies no indicators or request signature; absence of a matching event does not prove the GUI was not accessed.

## Remediation

1. Upgrade to the matching fixed train: **FortiWeb 8.0.6 or later**, **7.6.10 or later**, **7.4.14 or later**, or **7.2.13 or later**. Apply the current vendor build for the exact deployment.
2. Fortinet declares **no virtual patch**. Keep the GUI available only from dedicated administration networks while the upgrade is performed; that reduces reachability but is not a fix.
3. Upgrade every HA member, then confirm synchronization and ordinary administrative access. Do not roll back to an affected image to resolve an operational issue without compensating isolation and vendor support.

## Verification

- Confirm every node reports the fixed firmware train or a later one.
- Confirm HA status, policy enforcement, and normal administrator authentication after the change.
- Confirm untrusted networks cannot reach the GUI. Do not send path-traversal requests to a production appliance as a test.

## Compromise response

- Preserve logs and a configuration export before remediation. The KEV entry confirms exploitation exists in the wild; it does not establish compromise of a particular appliance.
- Review local administrators, administrator trusted-host restrictions, API users, configuration changes, policy changes, certificates, and unexpected exports.
- Rotate administrator and any credentials stored on the appliance if investigation supports exposure. Firmware remediation does not remove a privileged account or setting changed through prior administrative access.

## Sources

- [Fortinet FG-IR-26-280][advisory] — impact, affected and fixed releases, CVSS, no virtual patch, Known Exploited status at its December 14 revision, and timeline.
- [CVE record][cve] — Fortinet CNA record and affected-version data.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16; listing and federal due dates.

[advisory]: https://fortiguard.fortinet.com/psirt/FG-IR-26-280
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-142383
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
