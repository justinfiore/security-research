# Microsoft .NET Framework: runtime compilation remote code execution

**Last updated:** 2026-12-14 (America/New_York)

[Main summary](../black-october-2026.md#microsoft-net-framework-runtime-compilation-remote-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748): Microsoft rates this Critical, CVSS 3.1 9.8 (vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`; temporal 8.5).** Improper control of code generation in the ASP.NET runtime compilation pipeline can allow an unauthenticated attacker to execute code remotely with the web application's permissions, without user interaction. Third-party applications and frameworks using that pipeline can also be affected; .NET Core and .NET 5+ are not affected according to Microsoft. [MSRC][msrc] [CNA record][cve]

**Who should care:** Prioritize internet-facing Windows systems running affected ASP.NET workloads, including third-party products, then reachable internal systems. Searchlight Cyber calls the issue NemesIIS and reports that an IIS installation with ASP.NET and a default website can be vulnerable without a custom application. [Researcher][research]

**Exploitation:** Microsoft's assessment explicitly describes the time of original publication on 2026-12-08: not publicly disclosed, not exploited, exploitation more likely. This is not a current finding of no exploitation. Huntress reports observing exploitation starting 2026-12-09; CISA subsequently listed the CVE. On 2026-12-14, Etherscan said that its review, conducted in light of both NemesIIS (CVE-2026-142748) and IIS2Bleed (CVE-2026-145705), identified instances of exploitation on some servers. It reported applying relevant patches and rotating security keys and credentials; its investigation into scope and potential impact remains ongoing. [MSRC][msrc] [Huntress][huntress] [KEV][kev] [Etherscan incident][etherscan]

**CISA KEV:** [CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748): Listed — added 2026-12-09, federal due date 2026-12-12. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Etherscan incident disclosure | 2026-12-14 06:17 UTC | Etherscan reported exploitation on some servers in a review prompted by NemesIIS and IIS2Bleed, with patches applied and security keys and credentials rotated; scope and potential impact remain under investigation. [Etherscan incident][etherscan] |

## Detection

Inventory Windows and Windows Server versions, installed .NET Framework 3.5 and 4.x, IIS/ASP.NET features, applications and third-party products using runtime compilation; map internet and internal exposure. Product presence, vulnerable patch state, reachable compilation and actual compromise are separate findings. Microsoft's table below is OS-specific; do not use a single universal version threshold.

Review IIS, reverse-proxy and WAF logs for unusual encoded or Unicode request paths and traversal toward `Windows/WinSxS/.../aspnet_webadmin.../default.aspx`; correlate with endpoint telemetry. Huntress describes `w3wp.exe` accessing that carrier followed by ASP.NET compilation, generated source or assemblies and `vbc.exe` activity. Normal compilation alone is not proof of exploitation; HTTP status codes do not reliably establish success or failure. Windows event 4663 requires appropriate file-system audit policy and SACLs; logs may not exist retrospectively. Huntress's compilation correlations and YARA rules are candidates pending validation against successful exploit artifacts, per its own guidance. [Huntress][huntress]

Look for unexpected child processes, discovery commands, web shells, accounts, scheduled tasks, IIS modules and outbound connections using host telemetry. No matching log or indicator does not prove safety or rule out other exploit variants.

## Remediation

Install the applicable Microsoft .NET Framework security update on affected Windows and Windows Server systems and restart the systems, as Microsoft directs. Prioritize exposed services. Confirm the exact OS, installed Framework components, architecture and support eligibility in the live advisory and KB; later applicable superseding updates may be appropriate. The following are Microsoft's 2026-12-08 update-table builds, not generic Framework product-version numbers. [MSRC][msrc]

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

If patching must be delayed, restrict access to affected applications using network controls, VPN or allowlists; deploy tested WAF rules where available as temporary defense, not a replacement for updates. Check compatibility and maintain a tested recovery plan; rolling back a security update can restore exposure. CISA requires federal agencies to follow its risk-based directive and forensic-triage guidance, or discontinue use if mitigations are unavailable. Its feed says ransomware use is **known** and forensic triage is required. [KEV][kev] [Huntress][huntress]

## Verification

Confirm the applicable KB or a supported superseding update is installed using Windows Update history and your management system; check the KB's file versions for the actual OS and installed components. An absent `Get-HotFix` result alone is inconclusive for some update types. Confirm the required system restart completed and no restart is pending. Test normal authorized application workflows and service health after reboot; do not run exploit probes against production. Verify network restrictions and WAF deployment separately, and investigate failed or unknown compliance reports.

## Compromise response

If evidence suggests compromise, follow incident procedures: isolate affected hosts while preserving volatile evidence where feasible, collect IIS/proxy logs and endpoint artifacts, and investigate process lineage, persistence and access using the application-pool identity. Preserve potentially relevant generated files and temporary output before cleanup. Assess credential and secret exposure, including application service credentials and ASP.NET machine keys; rotate affected secrets and machine keys with coordinated application recovery. Rebuild from trusted images as appropriate, patch and restart, and monitor for reinfection. Patching does not remove persistence or reverse prior access. [Huntress][huntress]

## Sources

- [Microsoft Security Response Center advisory][msrc] — applicability, update table, severity and original-publication assessment.
- [Microsoft CNA CVE record][cve] — affected product metadata and scoring.
- [CISA KEV JSON feed][kev] — listing, due date, required action and forensic-triage status; catalog 2026.12.09 checked 2026-12-10.
- [Searchlight Cyber research][research] — private report and tested configurations.
- [Huntress exploitation and detection guidance][huntress] — observed exploitation and investigation guidance.
- [Etherscan incident disclosure][etherscan] — Dec. 14 report of exploitation on some servers, remediation and ongoing scope/impact investigation.

[msrc]: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-142748
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[research]: https://www.slcyber.io/research/nemesiis
[huntress]: https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet
[etherscan]: https://status.etherscan.io/incidents/q6ybsk24b2rw
