# SonicWall SMA 1000: management API authentication bypass

**Last updated:** 2026-12-18 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-152654](https://www.cve.org/CVERecord?id=CVE-2026-152654) is a SonicWall SMA 1000 management-console REST API authentication bypass.** SonicWall rates it **CVSS 3.0 9.8 Critical** (`CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). An unauthenticated remote attacker who can reach the management interface can read the appliance configuration and change security-relevant settings. Where SSH is reachable, SonicWall says the attacker may be able to take control of the underlying operating system.

The affected products are SMA 1000 models **6210, 7210, and 8200v** (all hypervisors) running **12.4.3-03670 (platform-hotfix) and older versions**. SonicWall lists **12.4.3-04052 (platform-hotfix) and higher** as fixed. Firmware **12.5.0-03082 or earlier 12.5.x** is not affected, nor are SonicWall firewall SSL-VPN functionality or the SMA 100 Series product line.

**Exploitation status:** SonicWall is aware of **suspected exploitation attempts**, but says exploitation affecting customer systems remains unconfirmed. CISA's ADP assessment records exploitation as `none` as of 2026-12-17; that point-in-time assessment does not negate SonicWall's report of suspected attempts. **CISA KEV:** Not listed (catalog 2026.12.17, checked 2026-12-18). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| CVE reserved | 2026-12-15 12:44:21 UTC | SonicWall reserved CVE-2026-152654. [CVE JSON][cve-json] |
| **Advisory, CVE, and fixed firmware published** | **2026-12-17; time/TZ unknown** | SonicWall published SNWLID-2026-0024 and lists 12.4.3-04052 as fixed. The CNA record was published at 19:25:39 UTC. [SonicWall advisory][advisory] [CVE JSON][cve-json] |
| CISA ADP assessment | 2026-12-18 04:55:37 UTC | CISA ADP added SSVC data: exploitation `none`, automatable `yes`, technical impact `total`. [CVE JSON][cve-json] |
| **Last updated** | **2026-12-18 (America/New_York)** | New guide; CISA KEV catalog 2026.12.17 checked and the CVE was not listed. |

## Detection

1. Inventory every SMA 1000 6210, 7210, and 8200v appliance, including virtual 8200v instances, and obtain the installed **platform-hotfix** version through approved administration or asset inventory. Treat **12.4.3-03670 and older** as affected. A version that cannot be established is unknown, not safe.
2. Identify whether TCP **8443** management access has ever been reachable from an untrusted network, and whether inbound TCP **22** can reach the appliance. These are exposure conditions; they do not establish compromise.
3. Review appliance and centrally collected logs for the indicators SonicWall publishes: management API requests from outside administrative networks, especially successful requests without an associated administrator login; unexpected configuration exports; unauthorized SSH-settings or allowed-host-list changes; unknown SSH authorized keys; unfamiliar SSH logins, especially as root; and new or changed accounts, scheduled tasks, or startup scripts.
4. Do not test the bypass against a production appliance. The advisory does not publish a safe probe that proves an appliance is not compromised.

## Remediation

1. Upgrade every affected SMA 1000 appliance to **12.4.3-04052 (platform-hotfix) or later** using SonicWall's supported firmware procedure. The fixed version is the remediation; upstream access restrictions reduce exposure but do not fix the vulnerability.
2. Until each appliance is updated, allow TCP **8443** management access only from trusted administrative networks with an upstream firewall or access-control list. SonicWall says the management interface should never be internet reachable.
3. Block inbound TCP **22** at the upstream firewall. If SSH is required, permit it only from specified administrator addresses. Do not rely on the appliance's SSH configuration for this restriction, because the vulnerability permits an attacker to change it.
4. Keep the unaffected scope precise: this advisory does not apply to the 12.5.x versions SonicWall identifies, firewall SSL-VPN functionality, or the SMA 100 Series. Do not use this hotfix as a substitute for remediation of separate SonicWall advisories.

## Verification

- Confirm from the appliance or approved inventory that every previously affected system reports **12.4.3-04052 (platform-hotfix) or later**.
- Confirm upstream controls allow TCP 8443 only from intended administrative networks and block inbound TCP 22 except for explicitly approved administrator sources.
- Confirm normal, authorized management access works through the intended path after the firmware change. Do not validate by attempting an authentication bypass or an SSH takeover.
- Review the published indicators before and after the update. A fixed version prevents this vulnerability's further exploitation; it does not establish that no earlier configuration or operating-system changes occurred.

## Compromise response

If logs show an indicator of compromise, if the management interface was exposed to untrusted networks while affected, or if compromise otherwise is suspected, preserve appliance and centralized logs and configuration evidence before making destructive changes. Investigate management API activity, configuration exports, SSH settings and authorized keys, accounts, scheduled tasks, startup scripts, and unfamiliar SSH sessions. Because SonicWall says reachable SSH can enable operating-system control, treat credible evidence as a potential appliance and underlying-OS compromise: isolate as appropriate, follow incident procedures, rotate exposed administrative credentials and connected-service secrets, and rebuild or recover from a trusted state when the investigation warrants it. Patching does not remove established persistence or reverse configuration changes.

## Sources

- [SonicWall advisory SNWLID-2026-0024][advisory] — vendor CVSS 3.0 9.8 vector; impact; affected and unaffected scope; fixed firmware; suspected-exploitation statement; TCP 8443/TCP 22 mitigations; and indicators of compromise.
- [SonicWall product notice][notice] — vendor product-impact and remediation tables, mitigation guidance, and indicators of compromise.
- [CVE.org record][cve] and [CVE JSON][cve-json] — SonicWall CNA record, CWE-288, CVE publication data, and CISA ADP SSVC assessment.
- [CISA KEV JSON feed][kev] — catalog 2026.12.17, released 2026-12-17T20:04:47.4534Z, checked 2026-12-18; CVE-2026-152654 is not listed.

[advisory]: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
[notice]: https://www.sonicwall.com/support/notices/product-notice-sma-1000-series-12-4-3-firmware-affected-by-vulnerability/kA1VN000002vTyb0AE
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-152654
[cve-json]: https://cveawg.mitre.org/api/cve/CVE-2026-152654
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
