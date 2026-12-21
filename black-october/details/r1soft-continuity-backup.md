# ConnectWise R1Soft and Continuity Backup: agent authentication bypass

**Last updated:** 2026-12-21 (America/New_York)

[Main ConnectWise R1Soft and Continuity Backup summary](../black-october-2026.md#connectwise-r1soft-and-continuity-backup-agent-authentication-bypass) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**ConnectWise, the CNA, rates [CVE-2026-155756](https://www.cve.org/CVERecord?id=CVE-2026-155756) CVSS 3.1 9.8 Critical.** The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. Predictable pseudorandom values in the R1Soft Server Backup and Continuity Backup Manager agent-authentication process may let an unauthenticated remote party authenticate as a trusted Backup Manager and execute commands with the affected agent's privileges. Exploitation requires network access to the agent service. [ConnectWise bulletin][bulletin] [CNA record][cve]

The affected Linux Server Backup Agent versions are before **6.18.8.275**; affected Windows Server Backup Agent versions are before **6.18.8.274**. ConnectWise's R1Soft remediation first moves Server Backup Manager to **6.18.8.275**, then moves each protected agent to its platform's fixed floor. For Continuity Backup, ConnectWise says it will deploy the updated agent to partners' systems. [ConnectWise disclosure][disclosure]

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-21). The reviewed ConnectWise bulletin, disclosure, and CNA record do not report in-the-wild exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | The reviewed ConnectWise primary sources do not establish a private report or discovery date. |
| **Public bulletin and disclosure** | **2026-12-18; time/TZ unknown** | ConnectWise published the Critical bulletin and disclosure for CVE-2026-155756. [Bulletin][bulletin] [Disclosure][disclosure] |
| **Fixed releases available** | **2026-12-18; time/TZ unknown** | R1Soft Server Backup Manager 6.18.8.275, Linux Agent 6.18.8.275 or later, and Windows Agent 6.18.8.274 or later address the issue. ConnectWise will deploy the Continuity Backup agent update. [Bulletin][bulletin] |
| CISA KEV check | 2026-12-21 | CVE-2026-155756 is not listed in catalog 2026.12.18. [KEV JSON][kev] |
| **Last updated** | **2026-12-21 (America/New_York)** | Added from the ConnectWise bulletin, disclosure, CNA record, and KEV feed. |

## Detection

- Inventory every R1Soft Server Backup Manager and every Linux and Windows Server Backup Agent, including protected servers that are not normally internet-facing. Record the platform and complete installed version. Linux agents before **6.18.8.275** and Windows agents before **6.18.8.274** are affected. [Bulletin][bulletin]
- Identify every network path that can reach an agent service on **TCP 1167**. The vendor says exploitation requires network access to the agent service and identifies publicly exposed clients as the immediate containment case. Record the authorized Backup Manager systems that need this access. [Disclosure][disclosure]
- Continuity Backup partners should confirm with ConnectWise that the managed agent update has been deployed and identify any agents still below the applicable fixed version. ConnectWise's stated remediation is vendor deployment, not a partner-run agent update. [Bulletin][bulletin]
- ConnectWise's reviewed primary sources do not publish indicators of compromise or a CVE-specific log signature. Review available agent, Manager, and network records for unexpected access to TCP 1167 or commands executed by an affected agent, but treat a match as an investigation lead rather than proof. Missing records or no suspicious result cannot establish that the flaw was not exploited.

## Remediation

1. **Apply interim containment now:** restrict inbound **TCP 1167** with firewall controls so only authorized Backup Manager systems on trusted management networks can reach each agent. This limits the network-access condition; it is not a replacement for the fixed versions. [Disclosure][disclosure]
2. **R1Soft Server Backup Manager:** upgrade the Manager to **6.18.8.275** first. Then upgrade each protected Linux Server Backup Agent to **6.18.8.275 or later** and each protected Windows Server Backup Agent to **6.18.8.274 or later**. [Bulletin][bulletin]
3. **Continuity Backup:** ConnectWise says no partner action is required for deployment because it will deploy the updated Server Backup Agent to partners' systems. Confirm the deployment and fixed platform-specific agent version with ConnectWise; retain the TCP 1167 restriction until that confirmation is complete. [Bulletin][bulletin]
4. The reviewed ConnectWise sources do not specify a restart, rollback, or additional workaround. Do not substitute an unverified version label, firewall rule, or upgrade order for the vendor's stated fixed versions.

## Verification

- For R1Soft, confirm the Server Backup Manager reports **6.18.8.275** and each protected Linux agent reports **6.18.8.275 or later** or each protected Windows agent reports **6.18.8.274 or later**. Reconcile inventory records with the hosts actually protected by the Manager. [Bulletin][bulletin]
- For Continuity Backup, confirm ConnectWise completed the managed agent deployment and that every agent meets the applicable Linux or Windows fixed floor. [Disclosure][disclosure]
- Verify firewall policy permits inbound TCP 1167 only from the identified authorized Backup Manager systems and blocks other sources. Confirm ordinary authorized backup-management activity still functions after the access-control change.
- Do not send authentication-bypass or command-execution probes to production. Version, deployment, firewall, and ordinary functional checks establish remediation state; they do not establish that historical exploitation did not occur.

## Compromise response

ConnectWise's reviewed primary sources provide no indicators of compromise and no vendor evidence of in-the-wild exploitation. They establish that a successful unauthenticated authentication can execute commands with the affected agent's privileges. An unexpected connection to TCP 1167 or unexplained agent command execution during the exposure period is therefore an incident lead, not proof of exploitation. [Bulletin][bulletin] [Disclosure][disclosure]

- Preserve available Manager, agent, and network records before changing or retiring them. Identify exposed agents, their reachable management paths, and unexpected command activity during the exposure period.
- Restrict TCP 1167 to authorized Backup Manager systems while investigating, then apply or confirm the fixed versions. Updating does not establish what commands may already have run.
- If investigation establishes unauthorized command execution, follow the organization's incident-response process for the affected host and credentials or systems reachable with the agent's privileges. Obtain product-specific investigation support from ConnectWise as needed.

## Sources

- [ConnectWise R1Soft and Continuity Backup security bulletin][bulletin] — published 2026-12-18; severity, CVSS 3.1 vector, affected agent versions, fixed versions, TCP 1167 containment, R1Soft upgrade order, and Continuity Backup deployment responsibility.
- [ConnectWise disclosure for CVE-2026-155756][disclosure] — published 2026-12-18; authentication condition, network-access requirement, command-execution impact, fixed versions, and interim firewall mitigation.
- [CVE-2026-155756 CNA record][cve] — ConnectWise CNA description, CWE-337, CVSS 3.1 9.8 Critical, and references.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, checked 2026-12-21; CVE-2026-155756 is not listed.

[bulletin]: https://www.connectwise.com/company/trust/security-bulletins/2026-12-18-r1soft-vulnerability-bulletin
[disclosure]: https://github.com/ConnectWise-Advisories/Disclosures/tree/main/CVE-2026-155756
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-155756
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
