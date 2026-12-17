# Oracle VM VirtualBox: December 2026 security fixes

**Last updated:** 2026-12-17 (America/New_York)

Oracle's December 2026 Critical Security Patch Update identifies **Oracle VM VirtualBox 7.2.22** as affected by fifteen Core vulnerabilities. Ten are High under Oracle's CVSS 3.1 scoring: [CVE-2026-127413](https://www.cve.org/CVERecord?id=CVE-2026-127413), [CVE-2026-127414](https://www.cve.org/CVERecord?id=CVE-2026-127414), [CVE-2026-127421](https://www.cve.org/CVERecord?id=CVE-2026-127421), [CVE-2026-127422](https://www.cve.org/CVERecord?id=CVE-2026-127422), [CVE-2026-127423](https://www.cve.org/CVERecord?id=CVE-2026-127423), [CVE-2026-127425](https://www.cve.org/CVERecord?id=CVE-2026-127425), [CVE-2026-127426](https://www.cve.org/CVERecord?id=CVE-2026-127426), [CVE-2026-127427](https://www.cve.org/CVERecord?id=CVE-2026-127427), [CVE-2026-127572](https://www.cve.org/CVERecord?id=CVE-2026-127572), and [CVE-2026-127573](https://www.cve.org/CVERecord?id=CVE-2026-127573). Oracle's highest score is 8.6. [Oracle risk matrix][matrix]

Four of the fifteen can be exploited remotely without authentication. Three are RDP denial-of-service issues (CVE-2026-127413, CVE-2026-127427, and CVE-2026-127572, each 7.5); CVE-2026-127426 is an adjacent-network confidentiality issue (7.4). The highest-scored issue, CVE-2026-127421 (8.6), requires local access and user interaction. Do not describe the whole release as unauthenticated remote code execution. [Oracle advisory][advisory] [Oracle risk matrix][matrix]

Oracle's download repository provides **VirtualBox 7.2.24** packages. The vendor's public December risk matrix names 7.2.22 as affected but does not publish a CVE-by-CVE fixed-version statement; upgrade to 7.2.24 and confirm the installed release with Oracle's release artifacts. [Oracle download repository][downloads]

**CISA KEV:** Not listed (catalog 2026.12.16, checked 2026-12-17). No reviewed Oracle source reports active exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Oracle December CSPU | 2026-12-15; time/TZ unknown | Oracle published fifteen VirtualBox Core CVEs affecting 7.2.22. [Oracle advisory][advisory] [Oracle risk matrix][matrix] |
| VirtualBox 7.2.24 packages available | 2026-12; exact date/time not established | Oracle's download repository publishes 7.2.24 packages for supported host platforms. [Oracle download repository][downloads] |
| KEV status checked | 2026-12-17 | None of the fifteen CVEs was listed in catalog 2026.12.16. [KEV feed][kev] |

## Detection

1. Inventory every VirtualBox host and record the installed version with `VBoxManage --version`; include build suffixes in the inventory. A downloaded installer, VM image, or extension pack is not proof of the running host build.
2. Treat a host running **7.2.22** as affected by the December advisory. The risk matrix does not establish status for earlier, unsupported versions; upgrade those hosts rather than treating them as safe by omission.
3. Identify virtual machines that expose VirtualBox Remote Display Protocol (VRDP/RDP) to untrusted networks. The three network CVEs affect that service, but the vendor's matrix does not provide a safe probe or an indicator of compromise. Do not send malformed RDP traffic to test a production host.
4. Review host and VirtualBox logs for unexplained VM crashes, availability events, or unexpected remote-display connections. Those signals are investigation leads, not unique indicators. Missing logs do not prove that a host was not attacked.

## Remediation

1. Upgrade affected hosts to **VirtualBox 7.2.24** using the appropriate Oracle package or the supported package-manager update for the host operating system. Keep VirtualBox Extension Pack versions matched to the installed VirtualBox version where Oracle's installation guidance requires it. [Oracle download repository][downloads]
2. Until the update is complete, do not expose VRDP/RDP to untrusted networks. Restrict remote-display access to trusted administration networks; this lowers exposure but does not repair the three RDP vulnerabilities.
3. Plan a maintenance window for running virtual machines. Follow the host platform's supported update and rollback procedures, and preserve a known-good VM configuration backup before changing the host software.

## Verification

- Confirm `VBoxManage --version` reports **7.2.24** on every host after the update and that the active VirtualBox processes were restarted or the host was rebooted as required by the platform.
- Confirm required virtual machines start and complete normal, authorized guest and remote-display workflows. Do not use a proof of concept or malformed RDP traffic as a validation method.
- Recheck the exposed-service inventory and firewall rules. Removing public VRDP exposure is defense in depth, not evidence that the software is fixed.

## Compromise response

No CVE-specific compromise indicators or in-the-wild exploitation reports were found in the reviewed Oracle sources. If an affected host experienced unexplained crashes, unexpected remote-display connections, or other suspicious activity, preserve VirtualBox and host logs before cleanup, investigate the host and affected guest VMs under the incident-response process, and rotate credentials or secrets that could have been exposed. Updating prevents the disclosed paths but does not remove persistence or reverse prior access.

## Sources

- [Oracle December 2026 CSPU][advisory] — Oracle Virtualization totals, remote-without-authentication count, highest score, and affected 7.2.22 version.
- [Oracle December 2026 text risk matrix][matrix] — fifteen CVE descriptions, affected version, access requirements, impacts, and CVSS 3.1 scores.
- [Oracle VirtualBox 7.2.24 download repository][downloads] — vendor-hosted 7.2.24 release artifacts.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16 checked 2026-12-17; no entry for the tracked CVEs.

[advisory]: https://www.oracle.com/security-alerts/cspudec2026.html
[matrix]: https://www.oracle.com/security-alerts/cspudec2026verbose.html
[downloads]: https://download.virtualbox.org/virtualbox/7.2.24/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
