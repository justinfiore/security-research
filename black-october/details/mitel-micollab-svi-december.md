# Mitel MiCollab and MiVB SVI: actively exploited vulnerabilities

[Back to main guide](../black-october-2026.md#mitel-micollab-and-mivb-svi-exploited-vulnerabilities)

Mitel's [MISA-2026-0015](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015), revision 2.0, reports active exploitation of vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI). Mitel rates the overall severity **Critical**; it does not give a numeric CVSS score or name CVEs. Security updates are in development; its available hardening reduces exposure but is not a security update.

Mitel does not identify the affected component, attack method, authentication requirements, or specific consequences. The worst-case outcome is therefore not established. Systems reachable from untrusted networks are of particular concern, but reachability alone does not establish compromise.

**Last updated:** 2026-12-10 (America/New_York)

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Mitel reports active exploitation. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date | Notes |
| --- | --- | --- |
| Discovery or private report | Unknown | Mitel does not disclose the date or when exploitation began. |
| Earlier MiCollab AWV advisory | 2026-11-16, time/TZ unknown | [MISA-2026-0012](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012) covers five identified CVEs; see the [separate guide](micollab.md). |
| Public announcement and mitigation | 2026-12-02, time/TZ unknown | [MISA-2026-0015](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015) revision 1.0 reports active exploitation and provides hardening through KB000129466. |
| Hardening-script compatibility expanded | 2026-12-10, time/TZ unknown | Advisory revision 2.0 adds MiCollab hardening-script support for v10.2 SP1 FP2 and v9.8 SP3 FP2. |
| Further alert | 2026-12-03, time/TZ unknown | [CERT-FR](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018) distinguishes the December advisory from the earlier AWV CVEs. |
| Security updates | Not yet available in the checked advisory | Mitel says updates are in development for the affected products; no fixed release or release date is specified. |

## Detection

1. Inventory MiCollab and MiVB SVI separately, including managed, test and disaster-recovery instances. Record running product versions, support status, network exposure and hardening state. Mitel lists **MiCollab 10.3 (10.3.0.18) and earlier** and **MiVB SVI R2.1.0.9 and earlier** as affected. Its assessment covers supported versions only; exclusion of end-of-support versions is not evidence that they are safe.
2. Review firewall, gateway, load balancer and product configuration to identify access from untrusted networks and who can reach each interface. Confirm access paths with the service owner. The advisory does not name the vulnerable service or inputs, so exposure review cannot identify every attack path.
3. Review available product, authentication, host and gateway logs for unexplained access, configuration changes, new accounts or anomalous activity; preserve relevant evidence. Mitel publishes no advisory-specific indicators or safe exploit test. Missing logs, no matches, or a hardened configuration do not establish that prior compromise did not occur.

The earlier [MiCollab AWV guide](micollab.md) describes five CVEs and incident indicators. Those indicators are investigative leads for that earlier campaign, **not confirmed indicators for MISA-2026-0015 or MiVB SVI**. The advisory does not establish whether its vulnerabilities overlap with or are independent of the earlier CVEs; do not attribute the earlier incident to this advisory without additional evidence.

## Remediation

- Without delay, follow [KB000129466](https://mitel.service-now.com/mitel?id=kb_article&sys_id=c05111a3c3389f5032e32c65e00131d9): for MiCollab, update to v10.3 and apply its configuration hardening guidance and scripts as appropriate. Revision 2.0 adds hardening-script compatibility for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2; confirm the applicable KB procedure before use. For MiVB SVI, update to the current R2.1.0.9 version and apply its hardening guidance as appropriate. These listed builds are still in the affected ranges, not fixed releases.
- Mitel says the restrictions are **service impacting** for both products. Assess operational risk with the service owner, plan a maintenance window and recovery procedure, and restrict untrusted-network access where feasible without assuming that network restrictions alone eliminate risk. Follow vendor instructions for any restart and rollback; do not undo hardening merely to restore functionality without assessing exposure.
- Monitor the advisory and KB for security updates and install the appropriate vendor update when released. Applying the earlier KB000129195 AWV patch remains relevant to its five CVEs, but the December advisory does not say it fixes these unnamed vulnerabilities. Hardening and updating do not remove an existing compromise.
- The KB returned no article text in this review; its detailed steps and prerequisites could not be independently verified. If access is unavailable, contact a Mitel Authorized Partner or Mitel Product Support rather than guessing at commands or settings.

## Verification

- Confirm the running product and build in the supported administrative interface, not just an installer or package inventory. Record applied hardening and its outcome against the current vendor KB with the operator or partner; where evidence is unavailable, mark the status unknown.
- Review effective access rules and use authorized, benign connection checks from representative trusted and untrusted locations to confirm intended restrictions. Test required calling, conferencing and other affected functionality with service owners. Avoid exploit probes on production systems.
- Once an update is released, verify the running build and update status against its branch-specific vendor instructions, including any required restart. Recheck exposure and function; do not treat the currently listed builds or a successful service test as proof of a fix or clean system.

## Compromise response

Escalate suspected compromise to incident response and Mitel or an authorized partner. Preserve relevant logs, configuration, snapshots and system evidence before changes where operationally safe, noting timestamps and chain of custody. Investigate product and host activity, gateway access, identity and service accounts, downstream systems and possible persistence or unauthorized changes. Scope and contain affected systems in coordination with communications owners; rotate potentially exposed credentials and recover from trusted sources as appropriate. Apply available mitigation and eventual fixes during recovery, but independently investigate and remediate persistence and affected accounts. Neither clean logs nor mitigation proves an environment was never compromised.

## Sources

- [Mitel MISA-2026-0015](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015), revision 2.0, 2026-12-10: affected versions, Critical severity, exploitation, hardening, expanded MiCollab hardening-script compatibility, and updates in development.
- [Mitel KB000129466](https://mitel.service-now.com/mitel?id=kb_article&sys_id=c05111a3c3389f5032e32c65e00131d9): vendor hardening instructions; article content was not accessible in this review. Mitel directs users without access to an authorized partner.
- [Mitel MISA-2026-0012](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012): earlier MiCollab AWV advisory, separately tracked in [the AWV guide](micollab.md).
- [CERT-FR CERTFR-2026-ALE-018](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018): distinction between the earlier CVEs and the December advisory, and earlier-campaign investigative leads.
