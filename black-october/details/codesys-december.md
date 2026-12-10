# CODESYS Control: online protocol vulnerabilities

**Last updated:** 2026-12-07 (America/New_York)

[Main CODESYS summary](../black-october-2026.md#codesys-control-multiple-vulnerabilities) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

CODESYS Control runtimes and related engineering and gateway products process online protocol requests. [CODESYS advisory 2026-17][vendor] and [CERT@VDE VDE-2026-169][vde] describe five flaws. The most severe can allow an unauthenticated remote attacker to execute code; the others require authentication and have different effects. Within Development System 3, the affected component is the simulation runtime.

| Vulnerability | Vendor CVSS 3.1 | Condition and impact |
|---|---|---|
| [CVE-2026-127148](https://www.cve.org/CVERecord?id=CVE-2026-127148) | **Critical 9.8**, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` | Improper packet length checks in CmpChannelMgr and CmpChannelMgrEmbedded cause an out-of-bounds write. A remote unauthenticated attacker can execute arbitrary code on the affected product. |
| [CVE-2026-127149](https://www.cve.org/CVERecord?id=CVE-2026-127149) | **High 7.1**, `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:H` | A low-privileged remote user can exploit inadequate authorization in CmpRedundancy to modify redundancy configuration or stop PLC process control. |
| [CVE-2026-127147](https://www.cve.org/CVERecord?id=CVE-2026-127147) | Medium 6.5, `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:N/A:H` | A low-privileged user can trigger an integer underflow in CmpSettings and cause denial of service. |
| [CVE-2026-127150](https://www.cve.org/CVERecord?id=CVE-2026-127150) | Medium 5.5, `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:U/C:L/I:N/A:H` | A highly privileged user can trigger CmpOpenSSL path-traversal read-access checks, potentially revealing whether selected files exist or causing denial of service. |
| [CVE-2026-127146](https://www.cve.org/CVERecord?id=CVE-2026-127146) | Medium 4.3, `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:L/A:N` | A low-privileged user can change the persistence of legitimate debug breakpoints through inadequate authorization in CmpAppBP. |

The [CNA CVE records][cve148] also give CVSS 4.0 **9.3 Critical** for 127148 (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`) and [7.1 High for 127149][cve149] (`CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:L/VA:H/SC:N/SI:N/SA:N`).

**CISA KEV:** Not listed (catalog 2026.12.04, checked 2026-12-07): [CVE-2026-127146](https://www.cve.org/CVERecord?id=CVE-2026-127146), [CVE-2026-127147](https://www.cve.org/CVERecord?id=CVE-2026-127147), [CVE-2026-127148](https://www.cve.org/CVERecord?id=CVE-2026-127148), [CVE-2026-127149](https://www.cve.org/CVERecord?id=CVE-2026-127149), and [CVE-2026-127150](https://www.cve.org/CVERecord?id=CVE-2026-127150). Italy's CSIRT reports a public proof of concept for 127148, not evidence of exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time | Evidence |
|---|---|---|
| Private discovery/report | Unknown | Vendor credits Felix Eberstaller and Luca Borzacchiello; it does not provide a reporting date. [Vendor][vendor] |
| Public advisory | 2026-11-30 11:00; timezone unknown | CERT@VDE initial revision; CODESYS advisory also dated November 30. [CERT@VDE][vde] |
| 3.5.22.50 availability | 2026-11-30; time/TZ unknown | The Development System and Control RTE SL stores list downloadable 3.5.22.50 with advisory 2026-17 fixes. Availability for each other product or OEM package should be confirmed separately. [Development System][store-dev], [RTE SL][store-rte] |
| Public proof of concept reported | 2026-12-04 12:35; timezone unknown | Italy's CSIRT reports a public PoC for 127148; its existence is not proof of real-world exploitation. [CSIRT Italia][csirt] |
| Control SL 4.24.0.0 planned | 2026-12-15; time/TZ unknown | Roadmap date, not a confirmed release; the advisory says December 2026. Check product and OEM availability. [Roadmap][roadmap], [vendor][vendor] |

## Detection

1. Inventory running CODESYS runtimes, engineering workstations, gateways, visualization and embedded/OEM products. Consult the device vendor where a runtime is bundled; installation of a newer engineering tool does not establish that every controller runtime was upgraded.
2. Compare the **running** product and version with the following advisory ranges. The advisory gives the product ranges for the cluster; applicability of individual components on a particular OEM device should be confirmed with its supplier.
   - **3.0.0.0 through before 3.5.22.50:** Control RTE (SL), Control RTE (for Beckhoff CX) SL, Control Win (SL), Runtime Toolkit, Embedded Target Visu Toolkit, Remote Target Visu, Safety SIL2, Gateway, Edge Gateway for Windows, HMI (SL), OPC DA Server SL, PLCHandler, and Development System 3 (simulation runtime).
   - **3.5.0.0 through before 4.24.0.0:** Control for BeagleBone, emPC-A/iMX6, IOT2000, Linux ARM, Linux, PFC100, PFC200, PLCnext, Raspberry Pi and WAGO Touch Panels 600 SL; Virtual Control SL; Edge Gateway for Linux; and TargetVisu for Linux SL.
3. Map online protocol access paths, trusted engineering hosts, remote VPNs and redundancy-enabled controllers. Review available firewall/VPN connection logs, controller and engineering audit logs for unexpected sources, logins, configuration or breakpoint changes, runtime crashes and process interruptions. Correlate with approved maintenance; these are investigation leads, not definitive signatures.
4. Missing logs or no anomalies do not establish safety or rule out compromise. The advisory supplies no reliable exploit-specific IOC or signature; do not probe production controllers with a PoC.

## Remediation

- For the first product group, update to **3.5.22.50** using the [CODESYS Installer, Store or update area][download], or the device supplier's supported package. The store confirms release for Development System and RTE SL, not every downstream device; confirm actual package availability with each supplier.
- For the second group, the vendor identifies **4.24.0.0** as the fix but says its release is planned for December. As checked 2026-12-07, the [roadmap][roadmap] schedules Control SL for 2026-12-15; it is not evidence of a released package for all listed products. Until confirmed and installed, treat affected deployments as unpatched and ask OEMs for their timelines.
- Until fixes can be deployed, follow [vendor mitigations][vendor]: firewall and segment online protocol services, permit only trusted systems and networks, prevent direct Internet and other untrusted access, and use secure VPN and strong authentication for necessary remote access. These reduce exposure but do not repair the flaws or protect against every compromised trusted host.
- Coordinate an OT maintenance window and safety plan, back up and validate controller projects and configurations, and use supported update procedures. Restart or redeploy as required by the product/OEM so the fixed runtime actually runs. Verify process control and redundancy after changes; rollback to an affected build reintroduces exposure and requires the same restrictions.

## Verification

- Check installed **and running** versions on each controller, gateway and engineering simulation runtime after any required restart. Record product, device, supplier package and version against the appropriate range; verify embedded runtimes with the OEM.
- From approved engineering stations, verify normal online connections and intended process control, and test redundancy/failover in a planned safe window. Confirm firewall and VPN rules allow intended sources and deny untrusted paths without disruptive probes.
- A version or connectivity check alone cannot establish that prior compromise did not occur. Do not execute the PoC or send crafted packets to production.

## Compromise response

If suspicious activity is found, coordinate with OT safety and incident responders before isolating or stopping a controller. Preserve relevant controller, engineering, firewall and VPN logs, configurations and forensic images where feasible. Investigate unexpected online sessions, program or redundancy changes, crashes and downstream process effects; compare against known-good baselines. Contain access, rebuild or restore from verified clean images and configurations, and rotate potentially exposed credentials through an approved OT recovery plan. Patching alone does not undo unauthorized code execution or configuration changes.

## Sources

- [CODESYS Security Advisory 2026-17][vendor] — primary vendor advisory, published and last changed 2026-11-30; five CVEs, per-CVE scores, product ranges, mitigation and fix targets.
- [CERT@VDE VDE-2026-169][vde] — CNA advisory, published 2026-11-30 11:00, timezone not stated; affected products and release qualification.
- [CVE-2026-127148][cve148] and [CVE-2026-127149][cve149] — CNA records and CVSS 4.0 vectors.
- [Development System store][store-dev] and [Control RTE SL store][store-rte] — show 3.5.22.50 release on 2026-11-30 and advisory 2026-17 fixes; do not establish every OEM's availability.
- [CODESYS release roadmap][roadmap] — Control SL 4.24.0.0 scheduled 2026-12-15, checked 2026-12-07; a plan can change.
- [CSIRT Italia alert AL04/261204/CSIRT-ITA][csirt] — 2026-12-04; reports a public PoC for 127148.
- [CISA KEV JSON][kev] — catalog 2026.12.04, released 2026-12-04, checked 2026-12-07; none of the five CVEs listed.

[vendor]: https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf
[vde]: https://certvde.com/en/advisories/VDE-2026-169
[cve148]: https://www.cve.org/CVERecord?id=CVE-2026-127148
[cve149]: https://www.cve.org/CVERecord?id=CVE-2026-127149
[store-dev]: https://us.store.codesys.com/codesys.html
[store-rte]: https://us.store.codesys.com/codesys-control-rte-sl-1.html
[roadmap]: https://www.codesys.com/eco-system/up-to-date/release-lifecycle/release-plan-roadmap
[download]: https://www.codesys.com/download/
[csirt]: https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
