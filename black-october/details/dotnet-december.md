# Microsoft .NET Framework: runtime compilation remote code execution

**Last updated:** 2026-12-16 (America/New_York)

[Main summary](../black-october-2026.md#microsoft-net-framework-runtime-compilation-remote-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748): Microsoft rates this Critical, CVSS 3.1 9.8 (vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`; temporal 8.5).** Improper control of code generation in the ASP.NET runtime compilation pipeline can allow an unauthenticated attacker to execute code remotely with the web application's permissions, without user interaction. Third-party applications and frameworks using that pipeline can also be affected; .NET Core and .NET 5+ are not affected according to Microsoft. [MSRC][msrc] [CNA record][cve]

**Who should care:** Prioritize internet-facing Windows systems running affected ASP.NET workloads, including third-party products, then reachable internal systems. Searchlight Cyber calls the issue NemesIIS and reports that an IIS installation with ASP.NET and a default website can be vulnerable without a custom application. [Researcher][research]

**Exploitation:** Microsoft's assessment explicitly describes the time of original publication on 2026-12-08: not publicly disclosed, not exploited, exploitation more likely. This is not a current finding of no exploitation. On 2026-12-11, Microsoft confirmed active exploitation: it observed opportunistic internet scanning followed by exploitation attempts and reconnaissance, and directly observed ARTEX, an agentic offensive framework, in many of the attacks it reviewed, alongside unidentified frameworks. ARTEX observations describe those reviewed intrusions, not attribution of every NemesIIS incident. Huntress reports observing exploitation starting 2026-12-09; CISA subsequently listed the CVE. On 2026-12-14, Etherscan said that its review, conducted in light of both NemesIIS (CVE-2026-142748) and IIS2Bleed (CVE-2026-145705), identified instances of exploitation on some servers. It reported applying relevant patches and rotating security keys and credentials; its investigation into scope and potential impact remains ongoing. On 2026-12-15, Trend Micro reported a NemesIIS attack that leaked Partner Portal information from **one** affected IIS server; it did not report a count of compromised servers or affected partners. [MSRC][msrc] [Microsoft threat intelligence][microsoft-threat] [Huntress][huntress] [KEV][kev] [Etherscan incident][etherscan] [Trend Micro incident notice][trend]

**CISA KEV:** [CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748): Listed — added 2026-12-09, federal due date 2026-12-12. CISA's catalog version 2026.12.15 marks ransomware campaign use **Known** and forensic triage **Yes**. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private report | 2026-12-02; time/TZ unknown | Searchlight Cyber says it and OpenAI reported the issue to Microsoft. [Researcher][research] |
| Public announcement and security updates | 2026-12-08; time/TZ unknown | Microsoft published its advisory and OS-specific updates. [MSRC][msrc] |
| Advisory revision | 2026-12-09; time/TZ unknown | Microsoft removed incorrectly added update-table rows, describing this as informational. [MSRC][msrc] |
| Exploitation observed | 2026-12-09; time/TZ unknown | Huntress reports observed exploitation from this date, not necessarily the first exploitation anywhere. [Huntress][huntress] |
| CISA KEV addition | 2026-12-09; time/TZ unknown | Due 2026-12-12 for federal civilian agencies; date added is not the exploitation start date. [KEV][kev] |
| Microsoft threat-intelligence guidance | 2026-12-11; time/TZ unknown | Microsoft confirmed active exploitation, observed opportunistic probing followed by exploitation attempts and reconnaissance, and directly observed ARTEX in many reviewed attacks. [Microsoft threat intelligence][microsoft-threat] |
| Etherscan incident disclosure | 2026-12-14 06:17 UTC | Etherscan reported exploitation on some servers in a review prompted by NemesIIS and IIS2Bleed, with patches applied and security keys and credentials rotated; scope and potential impact remain under investigation. [Etherscan incident][etherscan] |
| Trend Micro incident notice update | 2026-12-15 16:50 JST | Trend Micro said information leaked from one affected IIS server, affecting some customers. It reported no impact to its products, services or contracts, and did not disclose the number of affected partners. [Trend Micro incident notice][trend] |

## Detection

Inventory Windows and Windows Server versions, installed .NET Framework 3.5 and 4.x, IIS/ASP.NET features, applications and third-party products using runtime compilation; map internet and internal exposure. Product presence, vulnerable patch state, reachable compilation and actual compromise are separate findings. Microsoft's table below is OS-specific; do not use a single universal version threshold.

Review IIS, reverse-proxy and WAF logs for unusual encoded or Unicode request paths and traversal toward `Windows/WinSxS/.../aspnet_webadmin.../default.aspx`; correlate with endpoint telemetry. Microsoft observed requests that manipulate paths and carry inline VB code fragments, followed on hosts by `w3wp.exe` running `vbc.exe`, loading an `App_Web_*.dll` assembly, and potentially launching an unexpected child process from that same worker. Hunt for the chain, not one signal: normal ASP.NET compilation, a suspicious request or a child process alone does not confirm exploitation. Huntress similarly describes `w3wp.exe` accessing that carrier followed by ASP.NET compilation, generated source or assemblies and `vbc.exe` activity. HTTP status codes do not reliably establish success or failure. Windows event 4663 requires appropriate file-system audit policy and SACLs; logs may not exist retrospectively. Huntress's compilation correlations and YARA rules are candidates pending validation against successful exploit artifacts, per its own guidance. [Microsoft threat intelligence][microsoft-threat] [Huntress][huntress]

Look for unexpected child processes and post-exploitation discovery from `w3wp.exe` (such as `whoami`, `hostname`, `ipconfig`, `tasklist`, `netstat -ano`, `net user` and `route print`), web shells, accounts, scheduled tasks, IIS modules and outbound connections using host telemetry. In the Microsoft-reviewed ARTEX intrusions, post-breach activity included searches for `machineKey`, vault references, tokens and connection strings, plus domain, SMB and network discovery; treat those as investigation leads, not an ARTEX signature or evidence that every intrusion has the same objective. No matching log or indicator does not prove safety or rule out other exploit variants. [Microsoft threat intelligence][microsoft-threat]

## Remediation

Install the applicable Microsoft .NET Framework security update on affected Windows and Windows Server systems and restart the **server**, as Microsoft directs; restarting IIS or recycling an application pool is insufficient. Prioritize exposed services. Confirm the exact OS, installed Framework components, architecture and support eligibility in the live advisory and KB; later applicable superseding updates may be appropriate. The following are Microsoft's 2026-12-08 update-table builds, not generic Framework product-version numbers. Use Microsoft Defender Vulnerability Management or another update-management tool to identify missing updates and verify deployment. [MSRC][msrc] [Microsoft threat intelligence][microsoft-threat]

| Windows | Framework | Update | Fixed build(s) in MSRC |
|---|---|---|---|
| Windows 11 26H2 | 3.5 and 4.8.1 | [KB5137299](https://support.microsoft.com/help/5137299) | 2.0.50727.9192 and 4.8.10011.0 |
| Windows 11 26H1 | 3.5 | [KB5138063](https://support.microsoft.com/help/5138063) | 2.0.50727.9192 |
| Windows 11 26H1 | 4.8.1 | [KB5137297](https://support.microsoft.com/help/5137297) | 4.8.9366.0 |
| Windows 11 24H2, 25H2; Server 2025 | 3.5 and 4.8.1 | [KB5137282](https://support.microsoft.com/help/5137282) | 2.0.50727.9192 and 4.8.9366.0 |
| Server 2022 | 3.5 and 4.8.1 | [KB5137284](https://support.microsoft.com/help/5137284) | 2.0.50727.9192 and 4.8.9366.0 |
| Server 2022 | 3.5 and 4.8 | [KB5137287](https://support.microsoft.com/help/5137287) | 2.0.50727.9192 and 4.8.4813.0 |
| Windows 10 21H2, 22H2 | 3.5 and 4.8.1 | [KB5137285](https://support.microsoft.com/help/5137285) | 2.0.50727.9192 and 4.8.9366.0 |
| Windows 10 21H2, 22H2 | 3.5 and 4.8 | [KB5137288](https://support.microsoft.com/help/5137288) | 2.0.50727.9192 and 4.8.4813.0 |
| Windows 10 1809; Server 2019 | 3.5 and 4.8 | [KB5137289](https://support.microsoft.com/help/5137289) | 2.0.50727.9077 and 4.8.4813.0 |
| Windows 10 1809 | 3.5 and 4.7.2 | [KB5137290](https://support.microsoft.com/help/5137290) | 2.0.50727.9077 and 4.7.4152.0 |
| Server 2019 | 3.5 and 4.6.2/4.7/4.7.1/4.7.2 | [KB5137290](https://support.microsoft.com/help/5137290) | 2.0.50727.9077 and 4.7.4152.0 |
| Windows 10 1607; Server 2016 | 3.5 and 4.6.2/4.7/4.7.1/4.7.2 | [KB5134786](https://support.microsoft.com/help/5134786) | 2.0.50727.8990 and 4.7.4152.0 |
| Windows 10 1607; Server 2016 | 4.8 | [KB5137295](https://support.microsoft.com/help/5137295) | 4.8.4813.0 |

The CNA groups several platforms under common version ranges, including 4.8.1 before 4.8.9366.0, whereas MSRC lists 4.8.10011.0 specifically for Windows 11 26H2. Use the OS-specific MSRC KB rather than extrapolating the grouped CNA threshold; likewise MSRC lists different 3.5 builds by OS. MSRC's removal of incorrectly added rows makes its current table important. Searchlight reports testing Server 2012 onward, but those older systems are not in the reviewed MSRC update table; applicability and available patches for them are unconfirmed here, not assumed fixed or unaffected. [CNA record][cve] [Researcher][research] [MSRC][msrc]

If patching must be delayed, restrict access to affected applications using network controls, VPN or allowlists; deploy tested WAF rules where available as temporary defense, not a replacement for updates. Check compatibility and maintain a tested recovery plan; rolling back a security update can restore exposure. The separate IIS vulnerability [CVE-2026-105519](https://www.cve.org/CVERecord?id=CVE-2026-105519) has its own update; apply it where applicable, but do not treat either update as a fix for the other vulnerability. CISA requires federal agencies to follow its risk-based directive and forensic-triage guidance, or discontinue use if mitigations are unavailable. Its feed says ransomware use is **known** and forensic triage is required. [Microsoft threat intelligence][microsoft-threat] [KEV][kev] [Huntress][huntress]

## Verification

Confirm the applicable KB or a supported superseding update is installed using Windows Update history and your management system; check the KB's file versions for the actual OS and installed components. An absent `Get-HotFix` result alone is inconclusive for some update types. Confirm the required system restart completed and no restart is pending. Test normal authorized application workflows and service health after reboot; do not run exploit probes against production. Verify network restrictions and WAF deployment separately, and investigate failed or unknown compliance reports.

## Compromise response

If evidence suggests compromise, follow incident procedures: isolate affected hosts while preserving volatile evidence where feasible, collect IIS/proxy logs and endpoint artifacts before restarting, and investigate `w3wp.exe` process lineage, compilation artifacts, persistence and access using the application-pool identity. Preserve potentially relevant generated files and temporary output before cleanup. Assess credential and secret exposure, including application service credentials, ASP.NET machine keys, configuration files, connection strings and token or vault references; rotate affected secrets and machine keys with coordinated application recovery. High-fidelity exploitation evidence warrants a full compromise assessment. Rebuild from trusted images as appropriate, patch and restart, and monitor for reinfection. Patching does not remove persistence or reverse prior access. [Microsoft threat intelligence][microsoft-threat] [Huntress][huntress]

Trend Micro says it reset all passwords affected in its one-server Partner Portal incident and had not confirmed unauthorized logins using the leaked information at the time of its notice. Its affected partners should change a reused password on other services and watch for impersonation emails. Those statements are Trend Micro's incident-specific scope and response, not a measure of the broader NemesIIS campaign. [Trend Micro incident notice][trend]

## Sources

- [Microsoft Security Response Center advisory][msrc] — applicability, update table, severity and original-publication assessment.
- [Microsoft threat-intelligence guidance, Dec. 11][microsoft-threat] — confirmed active exploitation, ARTEX observations, detection and compromise-response guidance.
- [Microsoft CNA CVE record][cve] — affected product metadata and scoring.
- [CISA KEV JSON feed][kev] — listing, due date, required action, known ransomware use and forensic-triage status; catalog 2026.12.15 checked 2026-12-16.
- [Searchlight Cyber research][research] — private report and tested configurations.
- [Huntress exploitation and detection guidance][huntress] — observed exploitation and investigation guidance.
- [Etherscan incident disclosure][etherscan] — Dec. 14 report of exploitation on some servers, remediation and ongoing scope/impact investigation.
- [Trend Micro incident notice, Dec. 15][trend] — one affected IIS server leaked Partner Portal information; passwords were reset and Trend Micro reported no impact to its products, services or contracts.

[msrc]: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-142748
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[research]: https://www.slcyber.io/research/nemesiis
[huntress]: https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet
[etherscan]: https://status.etherscan.io/incidents/q6ybsk24b2rw
[microsoft-threat]: https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
[trend]: https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html
