# Sunhillo Sureline: six flaws expose root access and commands

**Last updated:** 2026-12-14 (America/New_York)

[Main Sunhillo Sureline summary](../black-october-2026.md#sunhillo-sureline-six-flaws-expose-root-access-and-commands) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

CISA published [ICSA-26-344-05][cisa] on 2026-12-10 for Sunhillo Sureline. Sureline versions **before 9.1.5** are affected by six vulnerabilities. CISA says successful exploitation can provide unauthenticated access, arbitrary-command execution, and data exfiltration on the device. Sunhillo states that **9.1.5** patches all six vulnerabilities and recommends upgrading to it.

The most severe issue is [CVE-2026-91031](https://www.cve.org/CVERecord?id=CVE-2026-91031), CVSS 3.1 **9.8 Critical** and CVSS 4.0 **9.3 Critical**: an unauthenticated user can use a vulnerable CGI script to execute arbitrary commands as root. [CVE-2026-112352](https://www.cve.org/CVERecord?id=CVE-2026-112352) is CVSS 3.1 and 4.0 **9.1 Critical**: an attacker can forge the cleartext-username session cookie and impersonate a user with an active web session, then chain to root command execution. CISA reports no known public exploitation specifically targeting these vulnerabilities.

| CVE | CISA description and attack condition | CVSS 3.1 | CVSS 4.0 |
|---|---|---:|---:|
| [CVE-2026-105819](https://www.cve.org/CVERecord?id=CVE-2026-105819) | A single hard-coded secret lets a user who reaches the text technical-support menu compute its challenge response and escape to a root shell. CISA says the menu is available through SSH, telnet, or a serial console. | 8.3 High | 8.6 High |
| [CVE-2026-112350](https://www.cve.org/CVERecord?id=CVE-2026-112350) | The unauthenticated `radarUpdater.cgi` filename parameter permits path traversal and can read arbitrary root-owned files, including credentials and private keys. | 7.5 High | 8.7 High |
| [CVE-2026-112351](https://www.cve.org/CVERecord?id=CVE-2026-112351) | Any web account can inject OS commands as root through `networkDiag.cgi` diagnostic parameters. URL-encoded newline or ampersand separators bypass the incomplete denylist. | 8.8 High | 8.7 High |
| [CVE-2026-112352](https://www.cve.org/CVERecord?id=CVE-2026-112352) | The web-session cookie contains only an unprotected cleartext username. An unauthenticated attacker can forge it to impersonate an active user and reach the diagnostic command-execution path. | 9.1 Critical | 9.1 Critical |
| [CVE-2026-119676](https://www.cve.org/CVERecord?id=CVE-2026-119676) | A malicious configuration file, uploaded through web management or imported by an operator, runs arbitrary commands as root when the primary process daemon next starts after loading it. | 8.0 High | 8.6 High |
| [CVE-2026-91031](https://www.cve.org/CVERecord?id=CVE-2026-91031) | A vulnerable CGI script permits an unauthenticated user to execute arbitrary commands as root. | 9.8 Critical | 9.3 Critical |

**CISA KEV:** Not listed (catalog 2026.12.11, checked 2026-12-14) for [CVE-2026-105819](https://www.cve.org/CVERecord?id=CVE-2026-105819), [CVE-2026-112350](https://www.cve.org/CVERecord?id=CVE-2026-112350), [CVE-2026-112351](https://www.cve.org/CVERecord?id=CVE-2026-112351), [CVE-2026-112352](https://www.cve.org/CVERecord?id=CVE-2026-112352), [CVE-2026-119676](https://www.cve.org/CVERecord?id=CVE-2026-119676), or [CVE-2026-91031](https://www.cve.org/CVERecord?id=CVE-2026-91031). CISA reports no known public exploitation specifically targeting these vulnerabilities. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery | Unknown | The reviewed CISA advisory does not establish a private-discovery date. |
| **Public advisory and vendor fix** | **2026-12-10; time/TZ unknown** | CISA released ICSA-26-344-05. It identifies Sureline before 9.1.5 as affected and says Sunhillo patched all six vulnerabilities in 9.1.5. [CISA][cisa] |
| **Last updated** | **2026-12-14 (America/New_York)** | New guide; CISA KEV catalog 2026.12.11 checked. |

## Detection

1. Inventory Sunhillo Sureline devices and read the installed version from the device or the authorized management inventory. A version **before 9.1.5** is affected by all six CVEs; a version that cannot be established is unknown, not safe.
2. Identify whether the web-management interface, SSH, telnet, or serial technical-support access is reachable by people or networks that do not require it. CISA specifically identifies the text support menu as reachable through SSH, telnet, and serial console, and identifies unauthenticated web paths in three of the six CVEs.
3. CISA does not provide product-specific log indicators, file names, or detection queries in the reviewed advisory. Do not interpret an absence of a matching indicator as evidence that the device was not accessed.

## Remediation

1. Perform an impact and risk assessment, then upgrade every affected Sureline device to **9.1.5**. CISA says Sunhillo patched all six vulnerabilities in that version.
2. Until every device is updated, minimize network exposure. CISA recommends keeping control-system devices and systems inaccessible from the internet, placing control-system networks and remote devices behind firewalls, and isolating them from business networks.
3. Where remote access is required, use a more secure method such as a VPN, and keep the VPN current. CISA cautions that a VPN is only as secure as its connected devices; it is not a substitute for the 9.1.5 update.
4. Do not import an untrusted configuration file while the device remains on an affected version. CISA says CVE-2026-119676 can be triggered when a malicious configuration is loaded and the primary process daemon next starts.

## Verification

- Confirm each running Sureline device reports **9.1.5** after the maintenance window.
- Confirm the device-management interfaces are not internet accessible and that remote access follows the site's approved network design.
- Confirm the operational function of the device through normal, authorized controls. Do not send crafted CGI requests, forged cookies, command-injection payloads, traversal paths, support-menu challenge responses, or malicious configuration files to test the fixes.

## Compromise response

CISA reports no known public exploitation specifically targeting these vulnerabilities, but its advisory says successful exploitation can result in unauthenticated access, arbitrary command execution, and data exfiltration. A completed update establishes the version; it does not establish whether an affected device was accessed before the update.

If suspicious activity is observed, follow established internal incident procedures and report findings to CISA for tracking and correlation, as CISA recommends. Preserve relevant device and network evidence before making changes that could overwrite it, and assess operational impact before deploying defensive measures.

## Sources

- [ICSA-26-344-05: Sunhillo Sureline][cisa] — CISA, released 2026-12-10. Affected range, all six CVEs, CVSS scores and vectors, 9.1.5 vendor fix, recommended practices, and CISA's statement that no known public exploitation has been reported.
- [CISA KEV JSON][kev] — catalog 2026.12.11, checked 2026-12-14. None of the six CVEs is listed.

[cisa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-05
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
