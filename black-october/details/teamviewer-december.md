# TeamViewer: December security update

**Last updated:** 2026-12-10 (America/New_York)

[Main TeamViewer December summary](../black-october-2026.md#teamviewer-december-security-update) · [Main TOC](../black-october-2026.md#table-of-contents)

**[CVE-2026-125690](https://www.cve.org/CVERecord?id=CVE-2026-125690) — TeamViewer CNA CVSS 3.1: 10.0 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`). The CNA describes a chain in TeamViewer Remote, Tensor and ONE clients that could enable unauthenticated remote code execution. The vector specifies network access and no user interaction; TeamViewer has withheld technical details, so the precise attack path and reachability conditions are not established in the bulletin. This is distinct from the earlier [TeamViewer client guide](teamviewer.md).

**CISA KEV:** [CVE-2026-125690](https://www.cve.org/CVERecord?id=CVE-2026-125690) is not listed (catalog 2026.12.09, checked 2026-12-10). TeamViewer reported no indication of exploitation at bulletin publication. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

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
| Discovery / private report | Unknown | TeamViewer says the chain was reported through its bug bounty program; it gives no report date. |
| Bulletin and fixes available | 2026-12-07; time/TZ unknown | [TV-2026-1017][bulletin] lists fixed versions for supported platforms; individual release dates are not stated. TeamViewer says it had no indication of exploitation at publication and, to its knowledge, the chain was not publicly known or disclosed beforehand. |
| CVE published | 2026-12-07 09:57:03 UTC | [CNA record][cve-json]; record updated 2026-12-08 14:53:12 UTC. |

## Detection

1. Inventory Full Client, Host, Quick Support, Portable, Windows ARM client, mobile apps and Android SDK dependencies, including standalone and managed deployments. Compare each installed product, platform and branch with the table below and the [CNA record][cve-json]; confirm the actual installed/running version rather than relying solely on a management policy.
2. Identify devices on which affected clients or services run and their potential network exposure. The disclosed information does not establish a definitive network signature, port, exploit sequence or complete reachability test. Do not assume an Internet-facing listener is required or that a network scan proves safety.
3. Review available TeamViewer connection and account audit records, endpoint process and security telemetry for unexpected remote sessions, processes or changes. Investigate anomalies in context; these are general triage leads, not CVE-specific indicators. Missing logs or no suspicious events do not exclude exploitation.

## Remediation

Update immediately to the latest available version, or at least the applicable fixed release below. These are vendor-listed fixes, not interchangeable version numbers across product branches. The [bulletin][bulletin] is the authority for applicability and distribution.

| Client | Platform | Fixed version / update path |
|---|---|---|
| Full Client, Host, Quick Support | Windows, Linux, macOS | 15.84.7; [download portal](https://www.teamviewer.com/en/download/portal/) |
| Portable; Windows ARM Client | Windows; Windows ARM respectively | 15.84.7; download portal |
| Quick Support | Android; iOS | 15.84.325 on Google Play; 15.84.419 on Apple App Store |
| Host | Android | 15.84.326 on Google Play |
| Assist AR (Pilot) | Android; iOS | 15.84.322 on Google Play; 15.84.425 on Apple App Store |
| Assist AR Smartglasses | Android | 15.84.317; [Android download portal](https://www.teamviewer.com/en/download/portal/android/) |
| Android TeamViewerSDK | Android | 15.84.316; Maven feed |
| Full Client, Host, Quick Support, Portable v15.64 | Windows 7 and 8 | 15.64.12; [previous versions](https://www.teamviewer.com/en/download/previous-versions/previous-version-15x/) |
| Full Client, Host, Quick Support v14.7 | Windows, Linux, macOS | 14.7.48883; Full Client in-product update only; Host and Quick Support via [previous versions](https://www.teamviewer.com/en/download/previous-versions/previous-version-14x/) |
| Full Client, Host, Quick Support v13.2 | Windows; Linux; macOS | 13.2.36233; 13.2.154025; 13.2.154024 respectively. Full Client in-product update only; Host and Quick Support via [previous versions](https://www.teamviewer.com/en/download/previous-versions/previous-version-13x/) |

TeamViewer identifies DEX, Frontline and Engage as not affected. For older or unlisted deployments, confirm applicability and an upgrade path with TeamViewer rather than assuming that a fix for another branch covers them. For embedded SDK use, update the dependency and rebuild and redeploy the containing app.

If immediate updating is impossible, TeamViewer recommends stopping affected applications and services until updated. TeamViewer says its server-side protection permits connections to affected devices only from partners that have connected successfully before; new partners can connect after the device is updated. This measure does not replace patching, and the bulletin does not establish its coverage for direct LAN connections. For managed devices, consider the vendor's [daily update policy](https://www.teamviewer.com/en/global/support/knowledge-base/teamviewer-remote/update/update-teamviewer-via-policy/). Restart applications or services as needed to load the updated components; do not roll back to a vulnerable build. If rollback is unavoidable, stop affected applications and services again until fixed.

## Verification

- On each device, confirm the installed and running product and version against its exact platform and branch above; check portable copies and separately distributed Quick Support modules as well as services. Confirm the updated SDK is included in the deployed app, not just its build configuration.
- Confirm services have restarted where needed and perform a benign authorized support connection to verify normal function. The server-side new-partner restriction can affect connections to unpatched devices; a successful connection or absent alert does not prove the vulnerability is fixed. Do not run an exploit against production.

## Compromise response

If evidence suggests unauthorized access, follow incident procedures: isolate affected devices as appropriate, preserve connection, endpoint and account logs, and investigate sessions, persistence, credential exposure and lateral movement. Rebuild or recover from trusted sources and rotate potentially exposed credentials as warranted. Updating alone does not remove an established compromise. The bulletin does not publish CVE-specific indicators.

## Sources

- [TeamViewer security bulletin TV-2026-1017][bulletin] — affected products, fixed versions, mitigations and vendor exploitation statement.
- [CVE.org record][cve-json] — TeamViewer CNA data and publication timestamps; CISA ADP's 2026-12-07 assessment says exploitation `none`, a point-in-time assessment rather than proof of no attacks.
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog status.

[bulletin]: https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017
[cve-json]: https://cveawg.mitre.org/api/cve/CVE-2026-125690
