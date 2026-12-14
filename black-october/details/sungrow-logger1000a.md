# Sungrow Logger1000A: credentials, privileged access, and firmware code execution

**Last updated:** 2026-12-14 (America/New_York)

[Main Sungrow Logger1000A summary](../black-october-2026.md#sungrow-logger1000a-credentials-privileged-access-and-firmware-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-10 CISA published [ICSA-26-344-04][icsa] for Sungrow Logger1000A. Every Logger1000A build **before LOGGER-SV300.001.00.P065B002** is affected; CISA's vendor fix for all four CVEs is **LOGGER-SV300.001.00.P065B002 or later**.

- [CVE-2026-125935](https://www.cve.org/CVERecord?id=CVE-2026-125935) is hard-coded credentials. CISA says an attacker with access to an affected management interface may authenticate with publicly known credentials and gain unauthorized device access. CISA rates it **CVSS 3.1 7.6 High** and **CVSS 4.0 8.4 High**.
- [CVE-2026-125936](https://www.cve.org/CVERecord?id=CVE-2026-125936) is hidden functionality: a privileged service account has a predictable password-generation mechanism. If it is enabled, an attacker may derive credentials and obtain elevated access. CISA rates it **CVSS 3.1 9.9 Critical** and **CVSS 4.0 9.5 Critical**.
- [CVE-2026-125937](https://www.cve.org/CVERecord?id=CVE-2026-125937) improperly verifies a cryptographic signature. An authenticated attacker may upload and install a malicious firmware package, resulting in arbitrary code execution with elevated privileges. CISA rates it **CVSS 3.1 8.2 High** and **CVSS 4.0 9.3 Critical**.
- [CVE-2026-125938](https://www.cve.org/CVERecord?id=CVE-2026-125938) uses hard-coded cryptographic material in password recovery. An attacker with device-specific information may generate password-reset credentials and gain privileged-account access. CISA rates it **CVSS 3.1 9.9 Critical** and **CVSS 4.0 9.9 Critical**.

**CISA KEV:** Not listed (catalog 2026.12.11, checked 2026-12-14) for any of the four CVEs. CISA reports: “No known public exploitation specifically targeting these vulnerabilities has been reported to CISA at this time.” Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement and fix** | **2026-12-10; time/TZ unknown** | CISA released ICSA-26-344-04. The vendor fix is LOGGER-SV300.001.00.P065B002 or later. [ICSA][icsa] |
| **Last updated** | **2026-12-14 (America/New_York)** | New guide. CISA KEV catalog checked; none of the four CVEs is listed. |

## Detection

Inventory every Sungrow Logger1000A and read its installed version through the normal administrative interface or approved asset inventory. A build **before LOGGER-SV300.001.00.P065B002** is affected. A version that cannot be read is unknown, not safe.

Also identify management interfaces reachable by untrusted networks. CISA says CVE-2026-125935 requires access to an affected management interface. Record whether the privileged service account is enabled (CVE-2026-125936), whether users can reach firmware installation (CVE-2026-125937), and whether password recovery is enabled or used (CVE-2026-125938). These observations identify exposure conditions; they do not establish exploitation.

CISA does not publish device-specific indicators of compromise or a detection query in this advisory. Do not test the issue with publicly known credentials, generated recovery credentials, or a malicious firmware package.

## Remediation

1. Perform the impact analysis and risk assessment CISA recommends for control-system changes, then update every affected Logger1000A to **LOGGER-SV300.001.00.P065B002 or later**.
2. Minimize exposure of control-system devices and ensure they are not accessible from the internet. Place control-system networks and remote devices behind firewalls and isolate them from business networks, as CISA recommends.
3. Where remote access is required, use a current VPN or another more secure access method. This reduces exposure but is not a substitute for the firmware update.

## Verification

- Confirm from the device or approved inventory that each Logger1000A reports **LOGGER-SV300.001.00.P065B002 or later**.
- Confirm that management access remains limited to the intended network paths after the update.
- Do not validate the fix by attempting the credential, password-recovery, or firmware-installation paths described in the advisory.

## Compromise response

CISA reports no known public exploitation specifically targeting these vulnerabilities. The advisory provides no incident indicators. If an affected management interface was reachable from an untrusted network, preserve available device logs and configuration and firmware records, review privileged accounts and password-recovery activity, and investigate firmware or configuration changes that cannot be explained. Follow established internal incident procedures and report suspected malicious activity to CISA, as the advisory recommends.

## Sources

- [ICSA-26-344-04][icsa] — CISA, released 2026-12-10. Exact affected range: “Sungrow Logger1000A <LOGGER-SV300.001.00.P065B002.” Each CVE's vendor fix: “Update to LOGGER-SV300.001.00.P065B002 or later.” CISA states: “No known public exploitation specifically targeting these vulnerabilities has been reported to CISA at this time.”
- [CVE-2026-125935](https://www.cve.org/CVERecord?id=CVE-2026-125935), [CVE-2026-125936](https://www.cve.org/CVERecord?id=CVE-2026-125936), [CVE-2026-125937](https://www.cve.org/CVERecord?id=CVE-2026-125937), and [CVE-2026-125938](https://www.cve.org/CVERecord?id=CVE-2026-125938) — the four CVE links supplied by CISA's advisory.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.11, released 2026-12-11T20:18:40.5654Z, checked 2026-12-14. None of the four CVEs is listed.

[icsa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-04
