# Cisco Secure Firewall ASA and FTD: exploited VPN web-server code execution

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-131524](https://www.cve.org/CVERecord?id=CVE-2026-131524) is a heap-based buffer overflow in the VPN web server of Cisco Secure Firewall ASA and FTD.** Cisco rates it CVSS 3.1 10.0 Critical (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`). An unauthenticated attacker can send crafted HTTP requests to crash the device or execute code as root. The condition is an affected release with either SSL VPN or IKEv2 Remote Access VPN with client services enabled; Secure FMC is not affected. Cisco became aware of active exploitation in November 2026. [Cisco advisory][advisory] [CVE record][cve]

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
| First fixed hardening releases | 2026-09-16; 16:00 GMT | Cisco later said these releases fixed this CVE, although it was not assigned then. [Hardening advisory][hardening] [Cisco advisory][advisory] |
| Cisco advisory and CVE publication | 2026-12-16; 16:00 GMT | Cisco published version 1.0 Final. [Cisco advisory][advisory] [CVE record][cve] |
| Cisco learned of active exploitation | 2026-11 (exact date not established) | Cisco PSIRT statement. [Cisco advisory][advisory] |
| CISA KEV addition | 2026-12-16 | Federal due date 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory ASA and FTD appliances, including HA peers, and record their exact running version. Secure FMC is not affected by this CVE according to Cisco.
2. Check whether either vulnerable VPN listener is enabled. Cisco's configuration indicators are `webvpn` with `enable <interface_name>` for SSL VPN, or `crypto ikev2 enable <interface_name> client-services port <port_numbers>` for IKEv2 Remote Access VPN with client services.
3. Preserve VPN, web-server, authentication, device-reload, and configuration-change logs before upgrading. Cisco does not publish CVE-specific indicators; no suspicious log event is not a clean bill of health.

## Remediation

1. Cisco says there is **no workaround**. Upgrade to a fixed release as an emergency change.
2. Cisco's September hardening release first fixed this CVE, but Cisco directs customers to the December SSL VPN advisory for the most complete fix coverage. For the currently supported affected trains, use **ASA 9.20.4.54**, **9.22.3.50**, or **9.24.10.3**; ASA 9.18 and earlier and 9.23 must migrate to a fixed release. [SSL VPN advisory][sslvpn]
3. For FTD, apply **7.4.12-HZ-3** (7.4.13 planned January 2027), **7.6.10-ES-1** (7.6.11 planned January 2027), or the correct 10.1 hotfix: **10.1.1-F-2** on Secure Firewall 200 Series or **10.1.1-E-1** elsewhere. FTD 7.2 and earlier, 7.7, and 10.0 must migrate to a fixed release. [SSL VPN advisory][sslvpn]
4. Cisco's Software Checker selects the fixed release for a specific appliance and installed build. Use it before scheduling a migration or hotfix. [Cisco Software Checker][checker]

## Verification

- Confirm every ASA/FTD HA member runs the applicable fixed version or hotfix and that no listener remains on an unpatched node.
- Confirm the intended SSL VPN or IKEv2 Remote Access VPN service works through a normal authorized connection after the update.
- Monitor reload, VPN, and administrator logs after rollout. Do not send crafted HTTP requests to a production VPN web server.

## Compromise response

- Treat an affected device with either VPN feature enabled as potentially compromised. Preserve logs, crash data, and configuration before a disruptive change.
- Review unexpected reloads, VPN sessions, local administrators, remote-access configuration, certificates, policy changes, and configuration exports. Cisco identifies root-level code execution as a possible outcome.
- Rotate credentials and keys exposed by confirmed device compromise, and rebuild or seek Cisco TAC guidance where integrity cannot be established. Updating removes the vulnerability but not persistence or configuration changes already made.

## Sources

- [Cisco RCE advisory][advisory] — CVSS, impact, vulnerable VPN configurations, no-workaround statement, active-exploitation statement, and the September-release relationship.
- [Cisco SSL VPN advisory][sslvpn] — current fixed ASA/FTD releases and migration requirements for the same VPN advisory group.
- [Cisco September hardening advisory][hardening] — first fixed releases that Cisco says also remediate this CVE.
- [Cisco CNA CVE record][cve] — CVE identity and Cisco scoring.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16; listing and federal due dates.

[advisory]: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV
[sslvpn]: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x
[hardening]: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-asaftdfmc-uvpPROhN
[checker]: https://sec.cloudapps.cisco.com/security/center/softwarechecker.x
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-131524
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
