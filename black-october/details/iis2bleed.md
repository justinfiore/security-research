# Microsoft HTTP.sys: IIS2Bleed - information disclosure

[Back to main guide](../black-october-2026.md#microsoft-httpsys-iis2bleed---information-disclosure)

**Last updated:** 2026-12-13 (America/New_York)

[CVE-2026-145705](https://www.cve.org/CVERecord?id=CVE-2026-145705) is an out-of-bounds read in Windows HTTP.sys. [Microsoft](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705) rates the information disclosure **Important**, CVSS 3.1 **7.5**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`. It describes an unauthenticated network attacker viewing heap memory from a privileged process. Its original 2026-12-08 assessment said exploitation less likely and not known exploited; that is not a current assurance.

[Researchers](https://equixly.com/blog/2026/12/08/iis2bleed-cve-2026-145705-how-an-http-sys-crash-became-rce-on-iis/) independently rate their **conditional IIS attack chain** Critical, CVSS 3.1 **9.8**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. They demonstrated unauthenticated code execution as the application-pool identity on DNN 10.4.1 after leaking a machineKey, and report crashes under specific conditions. This is not Microsoft's rating of the underlying disclosure, nor is RCE established for every affected deployment.

**Observed probing:** [Previdian](https://previdian.com/CVE-2026-145705) reports 74 attempts from eight source IPs in seven countries across six honeypots, first observed 2026-12-10 and last observed 2026-12-11 (page updated 2026-12-13). Its telemetry expressly does not show that a target was vulnerable or that an attempt succeeded. The activity updates Microsoft's original no-known-exploitation assessment, but does not establish a successful disclosure, key theft or code execution.

**CISA KEV:** [CVE-2026-145705](https://www.cve.org/CVERecord?id=CVE-2026-145705) Not listed (catalog 2026.12.09, checked 2026-12-10). Microsoft reported no known exploitation at original publication; the researchers demonstrated a lab chain. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Exposure and impact](#exposure-and-impact)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date | Evidence |
|---|---|---|
| Discovery | Unknown | Exact discovery date not established. |
| Private report | 2026-11-21 | [Researchers](https://equixly.com/blog/2026/12/08/iis2bleed-cve-2026-145705-how-an-http-sys-crash-became-rce-on-iis/) say Microsoft closed their report as a duplicate; the earlier report date is unknown. |
| Lab milestones | 2026-11-22 and 2026-11-25 | Researchers report a machineKey leak and then code execution, respectively. |
| Updates and public disclosure | 2026-12-08 | [Microsoft](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705) released Windows fixes; [researchers](https://iis2bleed.com/) published their analysis. Their page says the demonstrated exploit will be released later. |
| Honeypot activity | 2026-12-10 to 2026-12-11 | [Previdian](https://previdian.com/CVE-2026-145705) recorded 74 attempts from eight IPs across six sensors; it does not report a successful attempt. |

## Exposure and impact

The researchers describe a stale range count in the HTTP/2 and HTTP/3 response builder: an unsatisfiable range is discarded, but a stale slot can over-read a response buffer. Their analysis finds a different, unaffected HTTP/1.1 range path. Applications other than IIS can be exposed when they use HTTP.sys with driver-handled ranges. [Research details](https://iis2bleed.com/).

The demonstrated IIS `web.config` route requires HTTP/2 or HTTP/3 reaching the origin, an existing 8.3 alias for the file, and a site where ASP.NET does not handle every request before IIS caches that alias. The demonstrated RCE additionally requires an explicit leaked machineKey and a suitable ASP.NET ViewState path. Auto-generated keys are not in `web.config` and do not leak by this route. Other cached files, page content or process memory may still leak, and the researchers report possible bugchecks. IIS's demonstrated path exposes worker-process memory, not kernel memory. ASP.NET Core is outside the specific machineKey route, not necessarily immune to all HTTP.sys disclosure.

Microsoft lists Windows Server 2019, 2022 and 2025, including Server Core, and Windows 10 and 11 releases in the update table below. Server 2016 is not listed; absence from the advisory is not proof that an untested version is safe. Researchers examined selected Server 2022, Server 2025, Windows 11 and Insider builds, not every release.

## Detection

Inventory Windows versions, update channels, IIS bindings, other HTTP.sys consumers, site and application roots, and direct and proxied routes to each origin. Prioritize reachable internet-facing and sensitive services. For the specific config route, inspect existing short names with `dir /x` and configuration for explicit machineKeys and `runAllManagedModulesForAllRequests`; inspect inherited and split configuration too. Do not print or collect key values unnecessarily. [Microsoft 8.3 documentation](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-8dot3name).

Review IIS logs for repeated 404s on 8.3 aliases such as `WEB~1.CON`, followed by 206 responses to the same client for a static file. The researchers note an existing alias may have Win32 status 0 while guesses have status 2. At a TLS-terminating proxy with response visibility, look for a multipart 206 with an invalid `Content-Range` end below its start. Correlate with HTTP.sys bugchecks, unexpected `w3wp.exe` child processes and web shells. These are leads, not proof: ordinary enumeration also produces 404s, proxies may obscure clients, and missing logs or indicators do not rule out other leak paths or compromise. [Research detection guidance](https://iis2bleed.com/).

## Remediation

Install the applicable 2026-12-08 Windows security update or a supported superseding update. Confirm product, architecture, edition, support and servicing channel in the [MSRC advisory](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705); server rows include Server Core. Builds below are OS builds, not necessarily HTTP.sys file versions.

| Product | Regular update | Fixed OS build | Listed hotpatch / OS build |
|---|---|---|---|
| Windows Server 2025 | KB5134635 | 10.0.26100.34029 | KB5134633 / 10.0.26100.33917 |
| Windows Server 2022 | KB5133464 | 10.0.20348.6016 | — |
| Windows Server 2019; Windows 10 1809 | KB5134640 | 10.0.17763.9623 | — |
| Windows 10 21H2 / 22H2 | KB5134642 | 10.0.19044.7940 / 10.0.19045.7940 | — |
| Windows 11 24H2 / 25H2 / 26H2 | KB5135566 | 10.0.26100.10248 / 10.0.26200.10248 / 10.0.26300.10248 | KB5135659 / 10.0.26100.10185 / 10.0.26200.10185 / 10.0.26300.10185 |
| Windows 11 26H1 | KB5135564 | 10.0.28000.3779 | — |

Hotpatch is an alternative only for eligible, properly provisioned systems; its build is not a general cumulative-update threshold. Separately apply applicable .NET Framework updates for [CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748), a different issue covered in the [.NET guide](dotnet-december.md); neither fix substitutes for the other.

If patching must wait, researchers recommend disabling **both HTTP/2 and HTTP/3 in HTTP.sys**, or preventing those protocols from reaching affected origins; this is researcher guidance, not an MSRC-listed workaround. Their [instructions](https://iis2bleed.com/) change machine-wide HTTP.sys settings and require a reboot. Record prior values, test and plan rollback: other services and HTTP/2-dependent workloads such as gRPC can break. An HTTP/1.1 upstream proxy helps only when direct origin access and alternate routes are also controlled.

Denying `~` in IIS URLs or removing existing 8.3 aliases blocks the described short-name route but does **not** fix other leaks or crashes. Disabling new short-name creation does not remove existing aliases. Back up and test before stripping names; applications and uninstallers can depend on them. See [Microsoft's fsutil guidance](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-8dot3name).

## Verification

Confirm the installed applicable update or superseding package, running OS build, required restart and, where used, successful eligible hotpatch application through Windows servicing records. Compare against the correct OS and servicing branch; package installation alone is not proof the running system is fixed. Test ordinary authorized application functionality after changes.

For interim protocol mitigation, verify HTTP/2 and HTTP/3 separately on each relevant origin path and confirm HTTP/1.1 fallback and dependent services. An edge HTTP/2 check only establishes the client-to-CDN or proxy protocol, not the proxy-to-origin protocol; it also says nothing about HTTP/3. A missing `Alt-Svc` header does not prove HTTP/3 is disabled. Do not run exploit or crash probes against production.

## Compromise response

Close the leak before rotating potentially exposed explicit machineKeys, connection strings and other secrets; otherwise the replacement can also leak. Coordinate keys across a farm and plan for invalidated sessions and ViewState, and potentially unreadable encrypted application data. Back up and follow application-specific migration guidance. Patching cannot undo previous disclosure or persistence.

Preserve IIS, proxy and endpoint logs and crash evidence; investigate suspicious requests, worker-process children, web shells and other persistence using the incident-response process. Scope affected accounts and systems, contain confirmed compromise, rebuild or recover as appropriate, and rotate related credentials. No observed indicator is not proof of no compromise. Microsoft's [leaked machineKey analysis](https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/) provides background on the separate escalation risk.

## Sources

- [Microsoft MSRC advisory](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705), revision 1.0, 2026-12-08: rating, original exploitation assessment and update mapping.
- [HWG Sababa / Equixly IIS2Bleed research](https://iis2bleed.com/) and [Equixly technical disclosure](https://equixly.com/blog/2026/12/08/iis2bleed-cve-2026-145705-how-an-http-sys-crash-became-rce-on-iis/), 2026-12-08: mechanism, tested configurations, conditional chain, mitigation and detection.
- [Previdian CVE intelligence record](https://previdian.com/CVE-2026-145705), updated 2026-12-13: 74 honeypot attempts observed 2026-12-10 through 2026-12-11; its telemetry does not establish vulnerability or success.
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.09, checked 2026-12-10.
- [Microsoft advisory for the separate .NET flaw](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748) and [Microsoft fsutil documentation](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-8dot3name).
