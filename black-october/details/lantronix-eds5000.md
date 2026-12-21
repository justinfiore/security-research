# Lantronix EDS5000: unauthenticated root file write

**Last updated:** 2026-12-21 (America/New_York)

[Main Lantronix EDS5000 summary](../black-october-2026.md#lantronix-eds5000-unauthenticated-root-file-write) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-147700](https://www.cve.org/CVERecord?id=CVE-2026-147700) is an improper link-resolution (CWE-59) flaw in Lantronix EDS5000 Device Server Firmware before **2.3.0.1R1**. CISA rates it **High** at **CVSS 3.1 7.4** (`CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:H/A:H`) and **CVSS 4.0 8.3** (`CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N`).

The root-privileged `dsrcts_server` listens on TCP port 8887 without authentication. It accepts a port number and data and writes a predictable file below `/var/run/` without checking an existing symbolic link. CISA says an unauthenticated remote attacker could use a pre-existing symbolic link to make the service create or overwrite a file with attacker-controlled content. The advisory describes a root-privileged file write, not a general claim of remote code execution; it does not establish how a link is placed.

Lantronix's production **2.3.0.1R1** release notes list “Fixed unauthenticated root-privileged file overwrite.” CISA identifies that version as the vendor fix. The release supports EDS5008, EDS5016, and EDS5032.

**CISA KEV:** [CVE-2026-147700](https://www.cve.org/CVERecord?id=CVE-2026-147700) — Not listed (catalog 2026.12.18, checked 2026-12-21). CISA reports that no known public exploitation specifically targeting this vulnerability had been reported to it at publication. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
| --- | --- | --- |
| Discovery or private report | Unknown | CISA does not publish a private-report or discovery date. |
| Vendor fix released | 2026-09-08, time/TZ unknown | Lantronix release notes identify 2.3.0.1R1 as a production release and say it fixes the unauthenticated root-privileged file overwrite. [Release notes][release-notes] |
| Public announcement | 2026-12-17, time/TZ unknown | CISA published ICSA-26-351-05 and identifies firmware before 2.3.0.1R1 as affected. [ICSA-26-351-05][cisa] |
| KEV status checked | 2026-12-21 | CVE-2026-147700 is absent from CISA KEV catalog 2026.12.18. [KEV JSON][kev] |

## Detection

1. Inventory every EDS5008, EDS5016, and EDS5032, including spare and recovery devices. Record the running firmware version, hardware revision, management owner, and the networks that can reach TCP 8887. Firmware versions before **2.3.0.1R1** are affected; an unverified version is unknown, not fixed.
2. Review firewall, router, VPN, and segmentation rules for paths to TCP 8887, especially paths from the internet or untrusted business networks. Network reachability identifies exposure, not compromise. Do not send crafted requests to the service as a production test.
3. Preserve and review available device, management, firewall, and network logs for unexpected connections to TCP 8887, unusual file or configuration changes, failed upgrades, or unexplained restarts. CISA and Lantronix do not publish advisory-specific indicators of compromise. Missing logs or no matches cannot prove the device was not compromised.

## Remediation

1. Upgrade affected EDS5000 devices to **2.3.0.1R1 or later** using Lantronix-supported procedures. This is the fixed floor named by CISA; use a later release only after confirming it supports the model and deployment requirements.
2. Plan the update with the device owner. The release notes say to clear **Keep settings** when upgrading via the web interface from a version earlier than 2.1.0.0R3; upgrades through Percepxion and XML fail from such versions. If recovery is necessary, the notes direct operators to use the LPM recovery feature over the serial port. Back up and validate configuration and maintain an approved rollback/recovery plan before changing production firmware.
3. Until every affected device is updated, minimize access to TCP 8887: keep control devices off the public internet, place them behind firewalls, segregate them from business networks, and allow remote access only through an approved, maintained secure access path. These measures reduce reachability; they do not remove the flaw or remediate a prior compromise.
4. Assess operational impact before the change. The release notes say an EDS5032 can take approximately eight minutes to boot. Schedule the maintenance window accordingly and do not interrupt a firmware update.

## Verification

- Confirm the running firmware version on each appliance through its supported administrative interface or approved local inventory method. It must be **2.3.0.1R1 or later**, not merely a downloaded image or a staged upgrade.
- Confirm intended network controls prevent untrusted paths to TCP 8887 while allowing only required operations. Use authorized, benign connectivity checks and validate required serial and management functions with the operator; do not use an exploit probe.
- Confirm the appliance returned to service after the expected restart and that its configuration and attached equipment function normally. A successful upgrade does not establish that the device was never compromised.

## Compromise response

If logs, configuration review, or operational behavior suggest unauthorized access, preserve available device configuration, firmware and management, firewall, and network evidence before altering it where operationally safe. Escalate to the incident-response team; scope access to TCP 8887, investigate unexpected file and configuration changes, accounts, network peers, and persistence, and contain affected devices in coordination with operations. Update or recover from trusted firmware and configuration as appropriate, but investigate and remove any persistence separately: applying the fix does not restore integrity after a compromise.

## Sources

- [CISA ICSA-26-351-05][cisa] — published 2026-12-17. Affected range, vulnerability behavior, CVSS 3.1 and 4.0 scores/vectors, vendor-fix recommendation, defensive practices, and CISA's public-exploitation statement.
- [CISA CSAF for ICSA-26-351-05][csaf] — machine-readable advisory: affected product, 2026-09-18 vendor-fix remediation record, CVSS 3.1 vector, and CISA references.
- [Lantronix EDS5000 2.3.0.1R1 user release notes][release-notes] — production release dated 2026-09-08; supported models, fixed unauthenticated root-privileged file overwrite, upgrade precautions, recovery option, and EDS5032 boot-time limitation.
- [CISA KEV JSON][kev] — catalog version 2026.12.18, released 2026-12-18, checked 2026-12-21; CVE-2026-147700 is not listed.

[cisa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-05
[csaf]: https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-351-05.json
[release-notes]: https://ts.lantronix.com/ftp/EDS5000/2.3.0.1R1/EDS5000_2_3_0_1R1_User_Release_notes.txt
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
