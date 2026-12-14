# Dynon SkyView HDX EFIS: unauthenticated services can run root commands and affect flight controls

**Last updated:** 2026-12-14 (America/New_York)

[Main Dynon SkyView HDX EFIS summary](../black-october-2026.md#dynon-skyview-hdx-efis-unauthenticated-services-can-run-root-commands-and-affect-flight-controls) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

CISA's [ICSA-26-344-03][icsa], released December 10, 2026, covers four vulnerabilities in Dynon SkyView HDX **SV-HDX1100** and **SV-HDX800** firmware **16.7.2.12073 and earlier**. CISA says successful exploitation could execute unauthorized commands affecting product confidentiality, integrity, and availability. The advisory's header rates the SV-HDX1100 **CVSS 3.1 9.3**; that is the score for [CVE-2026-126930](https://www.cve.org/CVERecord?id=CVE-2026-126930), the autopilot-servo command path.

- **[CVE-2026-126927](https://www.cve.org/CVERecord?id=CVE-2026-126927)** is a privileged local command service that executes commands without authenticating the caller. CISA says a local attacker can run arbitrary commands as root. **CVSS 3.1 7.8 High** (`AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`).
- **[CVE-2026-126928](https://www.cve.org/CVERecord?id=CVE-2026-126928)** is an unauthenticated network console that passes input to a scripting interpreter and disables safety watchdogs on the same path. CISA says an unauthenticated attacker on the network can run arbitrary commands as root; console reachability is governed by a build-type value rather than a dedicated security control. **CVSS 3.1 7.5 High** (`AV:A/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`).
- **[CVE-2026-126929](https://www.cve.org/CVERecord?id=CVE-2026-126929)** is an unauthenticated network file service enabled by default. CISA says an attacker on the network can read and write files, execute arbitrary code as root, restart the unit, and manipulate flight data shown on the primary flight display. **CVSS 3.1 8.8 High** (`AV:A/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`).
- **[CVE-2026-126930](https://www.cve.org/CVERecord?id=CVE-2026-126930)** has no software interlock on the autopilot-servo command path. An attacker who has obtained code or script execution on the display can issue uninitiated pitch, roll, and yaw servo commands. **CVSS 3.1 9.3 Critical** (`AV:A/AC:L/PR:N/UI:N/S:C/C:N/I:H/A:H`).

**CISA KEV:** None of the four CVEs is listed (catalog 2026.12.11, checked 2026-12-14). CISA reports that no known public exploitation specifically targeting these vulnerabilities has been reported to it. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Reported to CISA | Date not stated | CISA credits Dolev Aviv of CYVIATION; it does not provide a report date. [CISA][icsa] |
| **Public announcement** | **2026-12-10; time/TZ unknown** | ICSA-26-344-03 initial publication. CISA lists both HDX models through 16.7.2.12073 and no remediation. [CISA][icsa] |
| CISA KEV checked | 2026-12-14 | The live CISA catalog is version 2026.12.11; none of the four CVEs is present. [KEV feed][kev] |

## Detection

1. Inventory every SkyView HDX unit. The advisory applies to **SV-HDX1100** and **SV-HDX800** at **16.7.2.12073 and earlier**. Record the model and installed version using approved maintenance records or procedures; CISA publishes no product command or other version-query method.
2. Identify whether each affected unit is connected to a network and whether that path can reach untrusted, business, or internet-connected networks. CVE-2026-126928 and CVE-2026-126929 require network access; CVE-2026-126927 requires local access with low privileges. Network reachability is an exposure condition, not evidence of exploitation. [CISA][icsa]
3. CISA does not publish network ports, file names, log indicators, exploit signatures, or other CVE-specific indicators. Preserve and review available authorized maintenance, configuration, and network evidence for unexpected commands, restarts, flight-display data changes, or autopilot-servo behavior, but treat these as investigation leads rather than proof of a CVE exploit. [CISA][icsa]

Do not attempt to access the console or file service, run a script or command, restart a unit, alter displayed flight data, or issue servo commands to test these vulnerabilities.

## Remediation

1. **There is no patch or other vendor remediation available in CISA's advisory.** CISA says Dynon did not respond to its coordination request and encourages users to contact Dynon for support at [support@dynon.com](mailto:support@dynon.com). No fixed version can be claimed from the advisory. [CISA][icsa]
2. Apply CISA's defensive measures only after proper impact analysis and risk assessment: minimize network exposure, ensure control-system devices are not internet-accessible, and place control-system networks and remote devices behind firewalls isolated from business networks. [CISA][icsa]
3. Where remote access is required, CISA recommends more secure methods such as VPNs, while noting that VPNs can have vulnerabilities, must be current, and are only as secure as connected devices. These are exposure-reduction measures, not a vendor-confirmed fix for any of the four CVEs. [CISA][icsa]
4. Maintain the restrictions until Dynon supplies remediation that explicitly covers the affected model and installed version. A firewall, segmentation, or VPN does not remove a vulnerable local service, and an access-control change does not undo prior unauthorized commands.

## Verification

- There is no patched version to verify. Confirm the model and installed version inventory is complete, and keep every SV-HDX1100 or SV-HDX800 at or below 16.7.2.12073 identified as affected until Dynon provides a version-specific remediation.
- After approved network changes, verify that affected devices are not reachable from the internet and that the intended network isolation and remote-access controls operate as designed. Perform the checks under the required safety and operational approval; do not use a console, file-service, scripting, command, display-data, or autopilot-servo probe.
- A clean inventory or network-control test does not establish that a prior attacker did not execute commands, change data, restart a unit, or issue a servo command.

## Compromise response

CISA reports no known public exploitation and publishes no CVE-specific indicators. If suspected malicious activity or unexplained behavior is observed, follow established safety and incident-response procedures, preserve available evidence before changes where safe to do so, and contain access according to the organization's risk assessment. Investigate unauthorized commands, unexpected restarts, unexplained flight-display data changes, and unexpected autopilot-servo behavior in context; the advisory says these are potential impacts, not that they are confirmed indicators. CISA asks organizations observing suspected malicious activity to follow internal procedures and report findings to CISA for tracking and correlation. Contact Dynon at [support@dynon.com](mailto:support@dynon.com) for product support. [CISA][icsa]

## Sources

- [CISA ICSA-26-344-03][icsa] — initial release 2026-12-10. Affected models and firmware, all four vulnerability descriptions, CVSS 3.1 scores and vectors, no available remediation, recommended defensive measures, reporter credit, and CISA's statement that no known public exploitation has been reported to it.
- [CVE-2026-126927](https://www.cve.org/CVERecord?id=CVE-2026-126927), [CVE-2026-126928](https://www.cve.org/CVERecord?id=CVE-2026-126928), [CVE-2026-126929](https://www.cve.org/CVERecord?id=CVE-2026-126929), and [CVE-2026-126930](https://www.cve.org/CVERecord?id=CVE-2026-126930) — the CVE links supplied by the CISA advisory.
- [CISA KEV JSON feed][kev] — catalog 2026.12.11, checked 2026-12-14; none of the four CVEs is listed.

[icsa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-03
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
