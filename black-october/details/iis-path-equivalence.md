# Microsoft IIS: path-equivalence access-restriction bypass

**Last updated:** 2026-12-11 (America/New_York)

[Main summary](../black-october-2026.md#microsoft-iis-path-equivalence-access-restriction-bypass-cve-2026-105519) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Microsoft rates [CVE-2026-105519](https://www.cve.org/CVERecord?id=CVE-2026-105519) **Critical**, CVSS 3.1 **8.1** (temporal **7.5**), vector `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H/E:F/RL:O/RC:C`. Improper resolution of path equivalence (CWE-41) in IIS lets an unauthenticated network attacker send a specially crafted request to bypass application access restrictions. Depending on the application configuration, this can disclose information, expose protected functionality, cause denial of service, or result in remote code execution. [Microsoft][msrc]

**Condition:** Successful exploitation requires an affected application to use **ASP.NET Forms authentication** and **configuration-based access restrictions** on a protected endpoint. Those administrator-controlled settings are not present on every IIS deployment. This condition lowers neither the urgency of an exposed matching application nor the need to patch every affected IIS server. [Microsoft][msrc]

**Exploitation and KEV:** Microsoft says the issue was publicly disclosed and that exploitation was detected at original publication. CISA added it to KEV on **2026-12-10**, with a **2026-12-13** due date for U.S. federal civilian agencies, ransomware use **Unknown**, and forensic triage **Yes**. CISA directs stakeholders to follow the vendor instructions and BOD 26-04 risk-based guidance; its due date is not a universal private-sector deadline. [Microsoft][msrc] [CISA KEV][kev]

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
| Public advisory and out-of-band updates | 2026-12-10; time/TZ unknown | Microsoft released revision 1.0 and reports public disclosure and exploitation detected. [Microsoft][msrc] |
| CISA KEV addition | 2026-12-10; time/TZ unknown | Federal civilian-agency due date is 2026-12-13; CISA requires forensic triage. [CISA KEV][kev] |

## Detection

1. Inventory IIS hosts, their exact Windows version, architecture, servicing channel, installed update/hotpatch state, IIS exposure, and applications behind each binding and proxy. Prioritize internet-facing, sensitive, and business-critical applications. An IIS installation, a matching vulnerable OS/update state, the Forms-authentication condition, and evidence of compromise are separate findings.
2. Safely review application configuration, including inherited configuration, to identify protected endpoints using ASP.NET Forms authentication and configuration-based access restrictions. Do not send crafted requests or change access rules to test production systems. The named configuration identifies the prerequisite; it does not prove exploitation or safely exclude other affected applications.
3. Preserve and review IIS, reverse-proxy/WAF, Windows, and endpoint telemetry for unexpected access to protected functions or data, unusual application-pool behavior, suspicious `w3wp.exe` activity, .NET assemblies, web shells, child processes, persistence, and outbound connections. Microsoft Defender Antivirus has `Exploit:Win32/IISMemLeak.BT`; Microsoft Defender for Endpoint has detections including Possible IIS compromise, Possible IIS web shell, and suspicious IIS worker-process behavior. These are detection aids, not proof of exploitation or of a clean server. [Microsoft guidance][guidance]

## Remediation

1. **Install the applicable December 10 out-of-band cumulative update or a supported superseding update, then complete the required restart.** Microsoft says the device is not protected until the restart is complete. If the December Patch Tuesday cumulative update is not yet installed, the applicable out-of-band cumulative update includes both sets of fixes and requires only one restart. Install the applicable Windows **and .NET Framework** security updates for the configuration; the latter addresses the separate CVE-2026-142748, not this flaw. [Microsoft][msrc] [Microsoft guidance][guidance]
2. Use the exact OS family and servicing channel; the builds below are OS builds, not IIS file versions or a general update threshold. MSRC lists Server Core wherever the corresponding Server product is listed. The standard packages require a restart. Eligible hotpatch packages state that they take effect without a restart, but Microsoft’s CVE FAQ still says a restart must be complete before protection is claimed; follow the CVE guidance and the package instructions, and do not treat a pending-restart standard package as fixed. [Microsoft][msrc] [Microsoft guidance][guidance]

| Affected update family | Standard OOB update / fixed OS build | Eligible hotpatch alternative / build | Restart requirement |
|---|---|---|---|
| Windows Server 2025, including Server Core | [KB5143580](https://support.microsoft.com/help/5143580) / 10.0.26100.34034 | [KB5143588](https://support.microsoft.com/help/5143588) / 10.0.26100.33922, Windows Server 2025 Datacenter: Azure Edition | Standard: Yes. Hotpatch package: No, but follow MSRC’s CVE restart direction. |
| Windows Server 2022, including Server Core | [KB5143584](https://support.microsoft.com/help/5143584) / 10.0.20348.6019 | No separate CVE-table hotpatch row; Microsoft guidance includes Server 2022 Hotpatch under KB5143584. | Yes |
| Windows Server 2019, including Server Core; Windows 10 version 1809 (x64/32-bit) | [KB5143582](https://support.microsoft.com/help/5143582) / 10.0.17763.9625 | — | Yes |
| Windows Server 2016, including Server Core; Windows 10 version 1607 (x64/32-bit) | [KB5143581](https://support.microsoft.com/help/5143581) / 10.0.14393.9784 | — | Yes |
| Windows 10 versions 21H2 and 22H2 (x64, ARM64, 32-bit) | [KB5143583](https://support.microsoft.com/help/5143583) / 10.0.19044.7943 (21H2), 10.0.19045.7943 (22H2) | — | Yes |
| Windows 11 version 26H1 (x64, ARM64) | [KB5143578](https://support.microsoft.com/help/5143578) / 10.0.28000.3782 | — | Yes |
| Windows 11 versions 24H2, 25H2, 26H2 (x64, ARM64) | [KB5143579](https://support.microsoft.com/help/5143579) / 10.0.26100.10251 (24H2), 10.0.26200.10251 (25H2), 10.0.26300.10251 (26H2) | [KB5143587](https://support.microsoft.com/help/5143587) / 10.0.26100.10187, 10.0.26200.10187, 10.0.26300.10187 on eligible, correctly provisioned Windows 11 Enterprise hotpatch devices | Standard: Yes. Hotpatch package: No, but follow MSRC’s CVE restart direction. |

3. Microsoft identifies updating as the recommended action. Configuration changes and perimeter controls are not substitutes. If an application is already behind Azure Front Door, use the documented Azure WAF protections only as an interim exposure reduction while deploying the update; update all affected servers, including those behind Front Door. If an update cannot be installed, reduce exposure with existing controls, restrict untrusted access, and follow CISA’s applicable risk-based direction or discontinue use where mitigations are unavailable. [Microsoft guidance][guidance] [CISA KEV][kev]

## Verification

- Confirm through Windows Update history, servicing records, and update-management tooling that each host has its applicable KB or a supported superseding package, then compare the **running** OS build with the correct row above. Confirm the required restart has completed and no restart is pending. For hotpatch, verify both eligibility and successful hotpatch deployment; do not infer either from a version number alone.
- Verify the IIS service and ordinary authorized application workflows after maintenance, including Forms-authentication sign-in and protected-endpoint authorization. Test a representative host behind each load balancer or proxy path. Do not use crafted exploit requests, bypass attempts, or production denial-of-service tests.
- Confirm separately that applicable .NET Framework updates are installed where required. Successful update installation and normal application behavior do not establish that the system was not previously exploited.

## Compromise response

Treat evidence of exploitation on a classic ASP.NET/.NET Framework server as a potential exposure of ASP.NET machine keys and other sensitive information. Preserve relevant IIS, proxy/WAF, Windows, endpoint, authentication, and application logs and volatile evidence as feasible before cleanup; scope protected-endpoint access, process execution, web shells, persistence, accounts, and downstream activity. Isolate and contain confirmed compromise under the incident-response plan, remediate persistence, recover or rebuild affected systems from trusted sources as appropriate, patch, restart, and monitor for reinfection.

Assess and rotate exposed credentials, application secrets, and compromised machine keys using Microsoft-supported guidance. Coordinate machine-key rotation across application farms: it can affect authentication and protected application data. Stolen machine keys may retain attacker access after the update, and rotation alone neither removes an attacker nor replaces the security update. CISA’s KEV record requires forensic triage; federal civilian agencies must follow the applicable BOD 26-04 direction. [Microsoft guidance][guidance] [CISA KEV][kev]

## Sources

- [Microsoft Security Update Guide][msrc], revision 1.0, released 2026-12-10 — CVSS, exploitability, prerequisites, impact, restart direction and update table.
- [Microsoft MSRC out-of-band guidance][guidance], 2026-12-10 — prioritization, update/restart guidance, interim Azure WAF option, Defender detections and machine-key response.
- [CISA KEV JSON feed][kev], catalog 2026.12.10, checked 2026-12-11 — KEV listing, due date, required action, ransomware status and forensic-triage requirement.

[msrc]: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519
[guidance]: https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
