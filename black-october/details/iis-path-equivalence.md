# Microsoft IIS: path-equivalence access-restriction bypass

**Last updated:** 2026-12-15 (America/New_York)

[Main summary](../black-october-2026.md#microsoft-iis-path-equivalence-access-restriction-bypass-cve-2026-105519) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Microsoft rates [CVE-2026-105519](https://www.cve.org/CVERecord?id=CVE-2026-105519) **Critical**, CVSS 3.1 **8.1** (temporal **7.5**), vector `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H/E:F/RL:O/RC:C`. Improper resolution of path equivalence (CWE-41) in IIS lets an unauthenticated network attacker send a specially crafted request to bypass application access restrictions. Depending on the application configuration, this can disclose information, expose protected functionality, cause denial of service, or result in remote code execution. [Microsoft][msrc]

**Condition:** Microsoft says an affected application using **ASP.NET Forms authentication** or **URL-based authorization** can have application access restrictions bypassed. Denial of service can occur regardless of the authentication method. These conditions do not lower the urgency of an exposed matching application or remove the need to patch every affected IIS server. [Microsoft guidance][guidance]

**Exploitation and KEV:** Microsoft says the issue was publicly disclosed and that exploitation was detected at original publication. CISA added it to KEV on **2026-12-10**, with a **2026-12-13** due date for U.S. federal civilian agencies, ransomware use **Unknown**, and forensic triage **Yes**. CISA directs stakeholders to follow the vendor instructions and BOD 26-04 risk-based guidance; its due date is not a universal private-sector deadline. [Microsoft][msrc] [CISA KEV][kev]

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
  - [Visual Studio / IIS Express](#visual-studio--iis-express)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Public advisory and out-of-band updates | 2026-12-10; time/TZ unknown | Microsoft released revision 1.0 and reports public disclosure and exploitation detected. [Microsoft][msrc] |
| CISA KEV addition | 2026-12-10; time/TZ unknown | Federal civilian-agency due date is 2026-12-13; CISA requires forensic triage. [CISA KEV][kev] |
| MSRC Security Update Guide revision 2.0 | 2026-12-11; time/TZ unknown | MSRC added Visual Studio 2017 15.9, Visual Studio 2019 16.11, Visual Studio 2022 17.14, and Visual Studio 2026 18.11 and 18.13 as affected. [Microsoft][msrc] |
| MSRC out-of-band guidance revision | 2026-12-12; time/TZ unknown | Microsoft clarified that the December 10 Windows update does not include the December 8 .NET Framework update, clarified restart and verification steps, and added Visual Studio/IIS Express and Azure WAF information. [Microsoft guidance][guidance] |
| MSRC Security Update Guide revision 2.2 | 2026-12-14; time/TZ unknown | The current MSRC revision again records the same five Visual Studio product lines as affected and recommends installing their updates; the listed fixed releases are in the remediation section below. [Microsoft][msrc] |

## Detection

1. Inventory IIS hosts, their exact Windows version, architecture, servicing channel, installed update/hotpatch state, IIS exposure, and applications behind each binding and proxy. Also inventory developer workstations that have the affected Visual Studio/IIS Express releases. Prioritize internet-facing, sensitive, and business-critical applications. An IIS installation, a matching vulnerable OS/update state, an authorization condition, and evidence of compromise are separate findings.
2. Safely review application configuration, including inherited configuration, to identify protected endpoints using ASP.NET Forms authentication or URL-based authorization. Do not send crafted requests or change access rules to test production systems. The named configuration identifies a bypass condition; it does not prove exploitation, exclude denial-of-service exposure, or safely exclude other affected applications. [Microsoft guidance][guidance]
3. Preserve and review IIS, reverse-proxy/WAF, Windows, and endpoint telemetry for unexpected access to protected functions or data, unusual application-pool behavior, suspicious `w3wp.exe` activity, .NET assemblies, web shells, child processes, persistence, and outbound connections. For CVE-2026-105519, Microsoft identifies cookieless `(X(` markers, traversal sequences, `WebResource.axd`, unexpected protected-page access, and IIS errors or crashes as leads to correlate rather than as proof of compromise. Microsoft Defender Antivirus lists `Exploit:Win32/IISMemLeak.BT` and `Exploit:Script/IISLeak.A`; Defender for Endpoint lists detections including Possible IIS compromise, Possible IIS web shell, and Suspicious IIS worker process behavior. These are detection aids, not proof of exploitation or of a clean server. [Microsoft guidance][guidance] [Microsoft threat intelligence][threat]

## Remediation

1. **Install the applicable December 10 out-of-band cumulative Windows update or a supported superseding update.** It includes the December 8 monthly *Windows* update, but it does not include the December 8 .NET Framework security update. A device that already has the December 8 monthly Windows update still needs the December 10 update. [Microsoft guidance][guidance]
2. **Where applicable, separately install the December 8 .NET Framework security update for CVE-2026-142748.** That update addresses a different actively exploited vulnerability; it is not a fix for this IIS flaw, and the IIS update does not replace it. Install both applicable updates before one full server restart. Restarting IIS or recycling application pools is insufficient. [Microsoft guidance][guidance] [Microsoft threat intelligence][threat]
3. Use the exact OS family and servicing channel; the builds below are OS builds, not IIS file versions or a general update threshold. MSRC lists Server Core wherever the corresponding Server product is listed. Standard packages require a restart. Eligible hotpatch packages list no restart requirement; follow the package release notes for hotpatch devices, and do not treat a pending-restart standard package as fixed. [Microsoft][msrc] [Microsoft guidance][guidance]

| Affected update family | Standard OOB update / fixed OS build | Eligible hotpatch alternative / build | Restart requirement |
|---|---|---|---|
| Windows Server 2025, including Server Core | [KB5143580](https://support.microsoft.com/help/5143580) / 10.0.26100.34034 | [KB5143588](https://support.microsoft.com/help/5143588) / 10.0.26100.33922, Windows Server 2025 Datacenter: Azure Edition | Standard: Yes. Hotpatch package: No; follow its release notes. |
| Windows Server 2022, including Server Core | [KB5143584](https://support.microsoft.com/help/5143584) / 10.0.20348.6019 | No separate CVE-table hotpatch row; Microsoft guidance includes Server 2022 Hotpatch under KB5143584. | Yes |
| Windows Server 2019, including Server Core; Windows 10 version 1809 (x64/32-bit) | [KB5143582](https://support.microsoft.com/help/5143582) / 10.0.17763.9625 | — | Yes |
| Windows Server 2016, including Server Core; Windows 10 version 1607 (x64/32-bit) | [KB5143581](https://support.microsoft.com/help/5143581) / 10.0.14393.9784 | — | Yes |
| Windows 10 versions 21H2 and 22H2 (x64, ARM64, 32-bit) | [KB5143583](https://support.microsoft.com/help/5143583) / 10.0.19044.7943 (21H2), 10.0.19045.7943 (22H2) | — | Yes |
| Windows 11 version 26H1 (x64, ARM64) | [KB5143578](https://support.microsoft.com/help/5143578) / 10.0.28000.3782 | — | Yes |
| Windows 11 versions 24H2, 25H2, 26H2 (x64, ARM64) | [KB5143579](https://support.microsoft.com/help/5143579) / 10.0.26100.10251 (24H2), 10.0.26200.10251 (25H2), 10.0.26300.10251 (26H2) | [KB5143587](https://support.microsoft.com/help/5143587) / 10.0.26100.10187, 10.0.26200.10187, 10.0.26300.10187 on eligible, correctly provisioned Windows 11 Enterprise hotpatch devices | Standard: Yes. Hotpatch package: No; follow its release notes. |

### Visual Studio / IIS Express

Microsoft added five Visual Studio product lines because their bundled IIS Express is affected. Update the affected product through its Microsoft security update/release-history channel to at least the listed fixed release: Visual Studio 2017 version 15.9 to **15.9.87**; Visual Studio 2019 version 16.11 to **16.11.65**; Visual Studio 2022 version 17.14 to **17.14.47**; Visual Studio 2026 version 18.11 to **18.11.6**; and Visual Studio 2026 version 18.13 to **18.13.1**. IIS Express is a developer tool and should not be internet-reachable. [Microsoft][msrc] [Microsoft guidance][guidance]

4. Microsoft identifies updating as the recommended action. Configuration changes and perimeter controls are not substitutes. If an application is behind Azure Front Door, Azure Application Gateway, or Azure Application Gateway for Containers, use the documented Azure WAF protections only as an interim exposure reduction while deploying the update; WAF rules may not block every attempt or new variants. Update all affected servers, including those behind Azure WAF. If an update cannot be installed, reduce exposure with existing controls, restrict untrusted access, and follow CISA’s applicable risk-based direction or discontinue use where mitigations are unavailable. [Microsoft guidance][guidance] [CISA KEV][kev]

## Verification

- Confirm through Windows Update history, servicing records, Microsoft Defender Vulnerability Management, or other update-management tooling that each host has the December 10 Windows update (or a supported superseding package) and, where applicable, the December 8 .NET Framework update. Compare the **running** OS build with the correct row above. Confirm each standard-update server restarted; restarting IIS or recycling an application pool is not enough. For hotpatch, verify both eligibility and successful deployment under the package release notes; do not infer either from a version number alone. [Microsoft guidance][guidance] [Microsoft threat intelligence][threat]
- On every developer device with Visual Studio/IIS Express, confirm the installed product release is at or above its corresponding fixed release — 15.9.87, 16.11.65, 17.14.47, 18.11.6, or 18.13.1 — in the managed software inventory or Visual Studio installation record. A Windows update record alone does not verify the separate Visual Studio remediation. [Microsoft][msrc]
- Verify the IIS service and ordinary authorized application workflows after maintenance, including Forms-authentication sign-in and protected-endpoint authorization. Test a representative host behind each load balancer or proxy path. Do not use crafted exploit requests, bypass attempts, or production denial-of-service tests.
- Confirm separately that applicable .NET Framework updates are installed where required. Successful update installation and normal application behavior do not establish that the system was not previously exploited.

## Compromise response

Treat evidence of exploitation on a classic ASP.NET/.NET Framework server as a potential exposure of ASP.NET machine keys and other sensitive information. Preserve relevant IIS, proxy/WAF, Windows, endpoint, authentication, and application logs and volatile evidence as feasible before cleanup; scope protected-endpoint access, process execution, web shells, persistence, accounts, and downstream activity. Isolate and contain confirmed compromise under the incident-response plan, remediate persistence, recover or rebuild affected systems from trusted sources as appropriate, patch, restart, and monitor for reinfection.

Assess and rotate exposed credentials, application secrets, and compromised machine keys using Microsoft-supported guidance. Coordinate machine-key rotation across application farms: it can affect authentication and protected application data. Stolen machine keys may retain attacker access after the update, and rotation alone neither removes an attacker nor replaces the security update. CISA’s KEV record requires forensic triage; federal civilian agencies must follow the applicable BOD 26-04 direction. [Microsoft guidance][guidance] [CISA KEV][kev]

## Sources

- [Microsoft Security Update Guide][msrc], revision 2.2, last updated 2026-12-14 — CVSS, exploitability, affected products, Visual Studio fixed releases, restart direction and update table.
- [Microsoft MSRC out-of-band guidance][guidance], published 2026-12-10 and revised 2026-12-12 — Windows/.NET update separation, restart and verification, Visual Studio/IIS Express, Azure WAF, Defender detections, and machine-key response.
- [Microsoft Security Blog][threat], 2026-12-11 — server restart and deployment verification, CVE-specific hunting leads, and Defender coverage.
- [CISA KEV JSON feed][kev], catalog 2026.12.10, checked 2026-12-11 — KEV listing, due date, required action, ransomware status and forensic-triage requirement.

[msrc]: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519
[rss]: https://api.msrc.microsoft.com/update-guide/rss
[guidance]: https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519
[threat]: https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
