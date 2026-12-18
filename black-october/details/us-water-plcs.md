# US water utilities: internet-facing PLC attacks disrupted operations

**Last updated:** 2026-12-18 (America/New_York)

[Main US water-utilities incident summary](../black-october-2026.md#us-water-utilities-internet-facing-plc-attacks-disrupted-operations) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

The FBI and EPA said on 2026-07-30 that, since 2026-07-27, water and wastewater utilities in at least seven U.S. states had reported cyber incidents involving internet-facing operational-technology devices. The FBI observed the activity against Rockwell Automation/Allen-Bradley MicroLogix 1100 and 1400 programmable logic controllers (PLCs), while cautioning that other PLC brands merit the same defensive consideration.

The actors remotely changed IP addresses and passwords, causing loss of monitoring and control. The FBI says at least one organization found modified PLC project files after ladder-logic discrepancies across several sites. Reported effects included loss of pressure and flooding; the effect at an individual facility depended on the PLC model, its function, and the ability to switch safely to manual operations. CISA separately said the activity had led to boil-water notices and sustained manual operations.

The available notices do not link this July activity to the Iranian-affiliated activity in joint advisory AA26-097A, published April 7. The authoring agencies assess that the Iranian-affiliated activity had disrupted PLCs across several critical-infrastructure sectors since at least March 2026 and identify CompactLogix and Micro850 devices as targeted Rockwell Automation/Allen-Bradley PLCs. AA26-097A does not identify the July MicroLogix 1100/1400 incidents as part of that activity; conversely, the July FBI/EPA and CISA notices do not attribute their incidents to Iran. Treat the models, dates, attribution, and indicators as campaign-specific.

The agencies do not name an actor, common exploit, CVE, every affected utility, or universal affected version for the July activity. This guide does not attribute every water-sector event to one campaign or treat an internet-reachable PLC as proof of compromise.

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
| **Iranian-affiliated campaign identified** | **Since at least 2026-03; exact start time/TZ unknown** | AA26-097A says Iranian-affiliated actors disrupted PLCs across multiple critical-infrastructure sectors, including water and wastewater systems; the advisory identifies CompactLogix and Micro850 targets. It does not link this activity to the July MicroLogix incidents. [Joint advisory AA26-097A][aa26] |
| **Joint advisory AA26-097A published** | **2026-04-07; time/TZ unknown** | FBI, CISA, NSA, EPA, DOE, and CNMF publish Iranian-affiliated campaign details, IOCs, and mitigations. [Joint advisory AA26-097A][aa26] |
| Reported incidents begin | 2026-07-27; time/TZ unknown | Water and wastewater utilities in at least seven states reported incidents to the FBI. [FBI/EPA PSA][fbi] |
| **Federal warning** | **2026-07-30; time/TZ unknown** | FBI/EPA identify observed MicroLogix 1100 and 1400 activity and reported operational effects. [FBI/EPA PSA][fbi] |
| **CISA sector alert** | **2026-07-30; time/TZ unknown** | CISA warns of increased PLC targeting and directs immediate removal of publicly exposed OT. [CISA alert][cisa] |

## Detection

1. Inventory PLCs, their models and serial numbers, engineering workstations, HMIs, cellular modems, and every remote-access path. Validate external connections separately: CISA warns that cellular modems installed by operators, vendors, or integrators may be absent from normal attack-surface scans.
2. Identify every internet-exposed PLC and any direct inbound path. The FBI observed this activity on Rockwell Automation/Allen-Bradley MicroLogix 1100 and 1400 PLCs; other PLCs should be assessed rather than assumed unaffected.
3. Review PLC configuration and project files against known-good, validated copies for changed IP addresses, passwords, reusable logic, input/output configuration, and ladder logic. Review modem, HMI, workstation, firewall, and PLC logs for unfamiliar access and possible lateral movement.
4. Loss of monitoring or control, pressure loss, flooding, an unexpected boil-water notice, and an unplanned shift to manual operation are incident indicators requiring safe operational response. No anomaly in available logs, and no internet exposure discovered, do not prove that no intrusion occurred.
5. For the separate AA26-097A activity, query available logs during the advisory's listed association periods for the published IP indicators, and investigate or vet matches before blocking. Look for suspicious traffic to OT devices on ports 44818, 2222, 102, 22, or 502, especially from overseas hosting providers; unusual logins to internet-connected devices; unexpected protocols to or from the internet; and ICS-management actions that change operating mode or modify programs. [Joint advisory AA26-097A][aa26]
6. For AA26-097A scoping, review CompactLogix and Micro850 PLCs, connected endpoints, and HMI/SCADA systems for unauthorized project-file access, altered displayed data, or Dropbear SSH on victim endpoints. The advisory reports those observations for the Iranian-affiliated activity, not for the July MicroLogix incidents. [Joint advisory AA26-097A][aa26]

## Remediation

1. Remove PLCs and other OT from direct internet exposure. For necessary remote access, use a monitored, controlled gateway or jump host; do not expose the PLC directly. Secure and update cellular modems.
2. Set strong, unique PLC passwords; replace defaults; and restrict communication with firewall rules or PLC access-control lists to known engineering and control-system devices. Put physical and software key switches in the run position except during authorized changes.
3. Preserve and validate a known-clean PLC image before recovery. For a MicroLogix 1400 with an unknown password, follow Rockwell's official restoration guidance. For a MicroLogix 1100 with an unknown password, Rockwell SD1790 directs operators to set Program mode through the LCD and use ControlFLASH over a DF1 serial connection to update firmware; this erases the user program and configured password, after which an offline `.RSS` backup can be checked and redownloaded with RSLogix 500. ControlFLASH over Ethernet is not supported for that recovery. This MicroLogix 1100 procedure is vendor guidance: CISA's July 30 alert linked the then-1400-only notice, and the FBI PSA does not independently prescribe the procedure. Do not restore a backup until its logic has been checked for malicious changes. [Rockwell SD1790][rockwell]
4. Test safe manual operation, fail-safe mechanisms, backups, and recovery procedures. Plan to replace or isolate end-of-life hardware. These controls reduce exposure; they do not establish that a prior compromise was removed.
5. For the AA26-097A activity, place a controller with a physical mode switch in run position except during an authorized update, then return it to run immediately after the update. Where the controller supports it, enable programming protection through its configuration software to limit remote modification. [Joint advisory AA26-097A][aa26]
6. Create and test strong backups of PLC logic and configuration, store them offline, and secure the removable media. Require MFA for external access to the OT network; where remote access is necessary, use a proxy, gateway, firewall, and/or VPN in front of the PLC and control access with approved device or workstation lists. Apply manufacturer software patches during established downtime windows, prioritizing known-exploited vulnerabilities when necessary. [Joint advisory AA26-097A][aa26]

## Verification

- Confirm that external scans and firewall or gateway rules show no direct inbound PLC exposure, including through cellular modems.
- Have authorized engineering staff compare the running project and configuration with a validated clean baseline, then validate process behavior through normal safety procedures. Do not use a proof of concept against a production controller.
- Confirm that remote access is mediated, monitored, and limited to approved sources, and that operators can safely use manual controls if monitoring fails.

## Compromise response

Prioritize safe process operation: switch to approved manual or fail-safe controls when necessary, preserve affected PLC images and logs, and coordinate recovery with OT engineering and safety personnel. Review connected modems, HMIs, and workstations for lateral movement; the FBI says to reimage devices if actor connection to additional devices is indicated. Report similar outages to the local FBI field office and IC3, and to CISA; include PLC model, serial number, IP addresses, and unusual connected IPs. A configuration restore alone does not resolve potential unsafe process conditions or access to connected systems.

## Sources

- [FBI/EPA public service announcement][fbi] — 2026-07-30. Observed MicroLogix 1100/1400 activity, reported incidents since July 27, configuration changes, operational effects, detection, containment, and recovery guidance.
- [CISA water and wastewater PLC alert][cisa] — 2026-07-30. Increased targeting, cellular-modem caveat, immediate mitigations, clean backups, and reporting paths.
- [Joint advisory AA26-097A: Iranian-Affiliated Cyber Actors Exploit Programmable Logic Controllers Across US Critical Infrastructure][aa26] — 2026-04-07. Iranian-affiliated activity since at least March; CompactLogix/Micro850 targets; campaign-specific IOCs, detection observations, and mitigations.
- [Rockwell SD1790 password-recovery and hardening notice][rockwell] — Rockwell's vendor recovery guidance for the stated controller conditions; revision history says MicroLogix 1100 instructions were added July 31. CISA's July 30 alert linked the earlier MicroLogix 1400 notice, rather than independently publishing the MicroLogix 1100 procedure.

[fbi]: https://www.fbi.gov/investigate/cyber/alerts/2026/malicious-cyber-actors-targeting-water-and-wastewater-sector-internet--facing-programmable-logic-controllers-causing-operational-disruptions
[cisa]: https://www.cisa.gov/news-events/alerts/2026/07/30/cisa-urges-water-and-wastewater-systems-sector-protect-ot-against-activity-targeting-plcs
[aa26]: https://www.ic3.gov/CSA/2026/260407.pdf
[rockwell]: https://www.rockwellautomation.com/en-us/trust-center/security-advisories/advisory.SD1790.html
