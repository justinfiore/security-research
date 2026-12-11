# US water utilities: internet-facing PLC attacks disrupted operations

**Last updated:** 2026-12-11 (America/New_York)

[Main US water-utilities incident summary](../black-october-2026.md#us-water-utilities-internet-facing-plc-attacks-disrupted-operations) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

The FBI and EPA said on 2026-07-30 that, since 2026-07-27, water and wastewater utilities in at least seven U.S. states had reported cyber incidents involving internet-facing operational-technology devices. The FBI observed the activity against Rockwell Automation/Allen-Bradley MicroLogix 1100 and 1400 programmable logic controllers (PLCs), while cautioning that other PLC brands merit the same defensive consideration.

The actors remotely changed IP addresses and passwords, causing loss of monitoring and control. The FBI says at least one organization found modified PLC project files after ladder-logic discrepancies across several sites. Reported effects included loss of pressure and flooding; the effect at an individual facility depended on the PLC model, its function, and the ability to switch safely to manual operations. CISA separately said the activity had led to boil-water notices and sustained manual operations.

The agencies do not name the actor, a common exploit, a CVE, every affected utility, or a universal affected version. This guide does not attribute every water-sector event to one campaign or treat an internet-reachable PLC as proof of compromise.

**CISA KEV:** Not applicable — no CVE is assigned to this incident, and KEV lists only CVEs. FBI, EPA, and CISA confirm operational disruptions at reported utilities. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Reported incidents begin | 2026-07-27; time/TZ unknown | Water and wastewater utilities in at least seven states reported incidents to the FBI. [FBI/EPA PSA][fbi] |
| **Federal warning** | **2026-07-30; time/TZ unknown** | FBI/EPA identify observed MicroLogix 1100 and 1400 activity and reported operational effects. [FBI/EPA PSA][fbi] |
| **CISA sector alert** | **2026-07-30; time/TZ unknown** | CISA warns of increased PLC targeting and directs immediate removal of publicly exposed OT. [CISA alert][cisa] |

## Detection

1. Inventory PLCs, their models and serial numbers, engineering workstations, HMIs, cellular modems, and every remote-access path. Validate external connections separately: CISA warns that cellular modems installed by operators, vendors, or integrators may be absent from normal attack-surface scans.
2. Identify every internet-exposed PLC and any direct inbound path. The FBI observed this activity on Rockwell Automation/Allen-Bradley MicroLogix 1100 and 1400 PLCs; other PLCs should be assessed rather than assumed unaffected.
3. Review PLC configuration and project files against known-good, validated copies for changed IP addresses, passwords, reusable logic, input/output configuration, and ladder logic. Review modem, HMI, workstation, firewall, and PLC logs for unfamiliar access and possible lateral movement.
4. Loss of monitoring or control, pressure loss, flooding, an unexpected boil-water notice, and an unplanned shift to manual operation are incident indicators requiring safe operational response. No anomaly in available logs, and no internet exposure discovered, do not prove that no intrusion occurred.

## Remediation

1. Remove PLCs and other OT from direct internet exposure. For necessary remote access, use a monitored, controlled gateway or jump host; do not expose the PLC directly. Secure and update cellular modems.
2. Set strong, unique PLC passwords; replace defaults; and restrict communication with firewall rules or PLC access-control lists to known engineering and control-system devices. Put physical and software key switches in the run position except during authorized changes.
3. Preserve and validate a known-clean PLC image before recovery. For a MicroLogix 1400 with an unknown password, follow Rockwell's official restoration guidance. Do not restore a backup until its logic has been checked for malicious changes.
4. Test safe manual operation, fail-safe mechanisms, backups, and recovery procedures. Plan to replace or isolate end-of-life hardware. These controls reduce exposure; they do not establish that a prior compromise was removed.

## Verification

- Confirm that external scans and firewall or gateway rules show no direct inbound PLC exposure, including through cellular modems.
- Have authorized engineering staff compare the running project and configuration with a validated clean baseline, then validate process behavior through normal safety procedures. Do not use a proof of concept against a production controller.
- Confirm that remote access is mediated, monitored, and limited to approved sources, and that operators can safely use manual controls if monitoring fails.

## Compromise response

Prioritize safe process operation: switch to approved manual or fail-safe controls when necessary, preserve affected PLC images and logs, and coordinate recovery with OT engineering and safety personnel. Review connected modems, HMIs, and workstations for lateral movement; the FBI says to reimage devices if actor connection to additional devices is indicated. Report similar outages to the local FBI field office and IC3, and to CISA; include PLC model, serial number, IP addresses, and unusual connected IPs. A configuration restore alone does not resolve potential unsafe process conditions or access to connected systems.

## Sources

- [FBI/EPA public service announcement][fbi] — 2026-07-30. Observed MicroLogix 1100/1400 activity, reported incidents since July 27, configuration changes, operational effects, detection, containment, and recovery guidance.
- [CISA water and wastewater PLC alert][cisa] — 2026-07-30. Increased targeting, cellular-modem caveat, immediate mitigations, clean backups, and reporting paths.
- [Rockwell MicroLogix 1400 password recovery notice][rockwell] — vendor recovery guidance linked by CISA; use only for the stated controller condition.

[fbi]: https://www.fbi.gov/investigate/cyber/alerts/2026/malicious-cyber-actors-targeting-water-and-wastewater-sector-internet--facing-programmable-logic-controllers-causing-operational-disruptions
[cisa]: https://www.cisa.gov/news-events/alerts/2026/07/30/cisa-urges-water-and-wastewater-systems-sector-protect-ot-against-activity-targeting-plcs
[rockwell]: https://www.rockwellautomation.com/en-us/trust-center/security-advisories/advisory.SD1790.html
