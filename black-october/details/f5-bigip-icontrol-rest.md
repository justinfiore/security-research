# F5 BIG-IP iControl REST: authenticated configuration command execution

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-41225](https://www.cve.org/CVERecord?id=CVE-2026-41225) affects BIG-IP iControl REST. An attacker with network access to the management port or a self IP, a valid account with at least the Manager role, and high privileges can create configuration objects that run arbitrary commands. F5 calls it a control-plane issue, not data-plane exposure. F5 rates standard deployments **CVSS 3.1 7.2 High** and **CVSS 4.0 8.6 High**; appliance mode is **CVSS 3.1 9.1 Critical** because successful exploitation crosses a security boundary. [F5 advisory][f5] [F5 CNA record][cve]

**CISA KEV:** [CVE-2026-41225](https://www.cve.org/CVERecord?id=CVE-2026-41225) Listed — added 2026-12-16, federal due date 2026-12-19. CISA marks forensic triage as required and ransomware campaign use as unknown. The due date applies to U.S. federal civilian agencies and is an urgency signal for other organizations. [What KEV means](../black-october-2026.md#what-cisa-kev-means). [KEV feed][kev]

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
| Public announcement | 2026-05-13 14:00 UTC | F5's CNA `datePublic`; F5's advisory is dated 2026-05-13. [CVE][cve] [F5][f5] |
| Fixed releases | 2026-05-13; time/TZ unknown | F5 lists fixes for 21.x, 17.5.x, and 17.1.x; it lists no update candidate for affected 16.x. [F5][f5] |
| CISA KEV addition | 2026-12-16; time/TZ unknown | CISA lists known exploitation; this is not the date exploitation began. Federal due date: 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory BIG-IP appliances, virtual editions, active/standby HA members, exact builds, and deployment mode. Check whether they are 21.0.0 before 21.0.0.2, 17.5.0 through 17.5.1.5, 17.1.0 through 17.1.3.1, or an affected 16.1.x release. F5 did not evaluate versions past End of Technical Support; do not treat them as unaffected.
2. Identify iControl REST exposure through the management port and every self IP. Review all accounts and remote authentication mappings with Manager or greater roles, especially shared, dormant, service, or unexpectedly privileged accounts. The vulnerability requires this high-privilege authenticated access.
3. Preserve and review available iControl REST/API, audit, authentication, configuration-change, `tmsh`, system, and network logs for unfamiliar privileged access, created or altered configuration objects, command execution, role changes, or management-plane traffic. These are investigation leads, not CVE-specific signatures; F5's advisory does not publish indicators of compromise.

Missing logs or indicators do not prove a device is clean. CISA's KEV listing establishes known exploitation, but not whether an individual device was targeted or when.

## Remediation

Prioritize reachable management-plane systems and installations with Manager-or-greater accounts. Install F5's first fixed release for the applicable branch; a fix on a branch applies to its later releases. [F5][f5]

| Affected branch | First fixed release |
|---|---|
| 21.0.0 | 21.0.0.2 |
| 17.5.0–17.5.1 | 17.5.1.6 |
| 17.1.0–17.1.3 | 17.1.3.2 |
| 16.1.0–16.1.6 | No update candidate; move to a supported branch with a fix |

F5 says the only mitigation that prevents the attack is removing access from users who are not completely trusted. Until the update is deployed, permit management and iControl REST access only from secure, trusted networks and devices; restrict command-line access to trusted users; and block iControl REST through self IPs where that does not break required operations. These controls reduce exposure but do not replace the vendor update for a privileged user who retains access. Plan maintenance and HA failover, preserve configuration backups, and follow F5's supported upgrade path. A rollback to an affected image restores exposure. Federal agencies must follow CISA's required action and forensic-triage guidance. [F5][f5] [KEV feed][kev]

## Verification

After maintenance and any required reboot or failover, verify the **running** build on every active and standby BIG-IP against the table, then confirm HA synchronization, intended management-plane source restrictions, and ordinary authorized administration. Review Manager-or-greater role assignments and confirm approved automation still works. Do not submit command-execution or exploit probes to production. A successful upgrade does not establish that a device was never compromised.

## Compromise response

Treat exposed affected devices as potentially compromised. Preserve diagnostics, configuration snapshots, authentication and API logs, management-plane traffic, and support evidence before disruptive cleanup when feasible. Investigate account and role changes, API/tmsh history, configuration objects, startup configuration, scheduled tasks, outbound connections, and systems or credentials reachable from BIG-IP. If compromise is suspected, contain the device as appropriate, engage F5 Support and incident response, restore from trusted software and configuration, and rotate device, administrator, automation, and downstream credentials. Patching alone does not evict an attacker.

## Sources

- [F5 K000160916][f5] — impact, deployment boundary, affected and fixed branches, mitigations, and EoTS qualification; accessed 2026-12-17.
- [F5 CNA CVE record][cve] — public date, CVSS scores and vectors, affected-product entries, and reporter credit; accessed 2026-12-17.
- [CISA KEV JSON feed][kev] — catalog `2026.12.16`, checked 2026-12-17; listing, due date, required action, forensic-triage, and ransomware fields.

[f5]: https://my.f5.com/manage/s/article/K000160916
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-41225
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
