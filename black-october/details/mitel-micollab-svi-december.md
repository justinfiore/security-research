# Mitel MiCollab and MiVB SVI: actively exploited vulnerabilities

[Back to main guide](../black-october-2026.md#mitel-micollab-and-mivb-svi-exploited-vulnerabilities)

Mitel's [MISA-2026-0015](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015), revision 3.0, names 15 CVEs affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI). Mitel confirms active exploitation of eight: [CVE-2026-146888](https://www.cve.org/CVERecord?id=CVE-2026-146888), [CVE-2026-146879](https://www.cve.org/CVERecord?id=CVE-2026-146879), [CVE-2026-146868](https://www.cve.org/CVERecord?id=CVE-2026-146868), [CVE-2026-146859](https://www.cve.org/CVERecord?id=CVE-2026-146859), [CVE-2026-146857](https://www.cve.org/CVERecord?id=CVE-2026-146857), [CVE-2026-155117](https://www.cve.org/CVERecord?id=CVE-2026-155117), [CVE-2026-155111](https://www.cve.org/CVERecord?id=CVE-2026-155111), and [CVE-2026-155112](https://www.cve.org/CVERecord?id=CVE-2026-155112). Mitel rates the overall advisory **Critical** and has released fixes; its service-impacting hardening remains an additional exposure-reduction measure.

The CVE records and Mitel identify the affected components and conditions. CVE-2026-146868 is an authenticated arbitrary-file-upload issue in MiCollab Client Service that also affects MiVB SVI. CVE-2026-155117 needs authenticated local access to NuPoint Unified Messaging (NPM). The remaining six KEV CVEs affect MiCollab's Audio, Web and Video Conferencing (AWV) component: CVE-2026-146888, CVE-2026-155111, and CVE-2026-146879 can be exploited without authentication under their stated conditions; CVE-2026-155112 needs authentication; and CVE-2026-146857 and CVE-2026-146859 need administrative privileges. The advisory describes code execution, command execution, or unauthorized conferencing access depending on the CVE. It does not establish that any particular reachable system has been compromised.

**Last updated:** 2026-12-19 (America/New_York)

**CISA KEV:** All eight Mitel-confirmed exploited CVEs above were added on **2026-12-18**, with a **2026-12-21** due date. CISA records known ransomware use as Unknown for all eight, and requires forensic triage for all except CVE-2026-146879. Follow the vendor update and the applicable [CISA BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) requirements. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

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
| CVEs, technical detail and fixes published | 2026-12-17, time/TZ unknown | Advisory revision 3.0 names the 15 CVEs, adds descriptions and CVSS 3.1 scores, and identifies fixed releases. |
| Further alert | 2026-12-03, time/TZ unknown | [CERT-FR](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018) distinguishes the December advisory from the earlier AWV CVEs. |
| KEV additions | 2026-12-18 | CISA added the eight Mitel-confirmed exploited CVEs; the due date is 2026-12-21. |
| Security updates | Available | Mitel says the issues are corrected in MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-6, or later releases. |

## Detection

1. Inventory MiCollab and MiVB SVI separately, including managed, test and disaster-recovery instances. Record running product versions, support status, network exposure and hardening state. Mitel lists **MiCollab 10.3 (10.3.0.18) and earlier** and **MiVB SVI R2.1.0.9-5 and earlier** as affected. Its assessment covers supported versions only; exclusion of end-of-support versions is not evidence that they are safe.
2. Review firewall, gateway, load balancer and product configuration to identify access from untrusted networks and who can reach AWV, MiCollab Client Service, and NPM. Confirm access paths with the service owner. The CVE prerequisites identify likely exposure paths but do not make reachability proof of exploitation.
3. Complete CISA-required forensic triage for CVE-2026-146888, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111, and CVE-2026-155112. Review available product, authentication, host and gateway logs for unexplained access, configuration changes, new accounts or anomalous activity; preserve relevant evidence. Mitel publishes no advisory-specific indicators or safe exploit test. Missing logs, no matches, or a hardened configuration do not establish that prior compromise did not occur.

The earlier [MiCollab AWV guide](micollab.md) describes five different CVEs and incident indicators. Those indicators are investigative leads for that earlier campaign, **not confirmed indicators for MISA-2026-0015 or MiVB SVI**. Do not attribute the earlier incident to these eight CVEs without additional evidence.

## Remediation

- Without delay, upgrade MiCollab to **10.3 HF1 (10.3.0.105) or later** and MiVB SVI to **R2.1.0.9-6 or later**. Mitel says these releases correct the issues in this advisory. MiCollab 10.3 HF1 also remediates the vulnerabilities previously addressed in MISA-2026-0012.
- Mitel says the restrictions are **service impacting** for both products. Assess operational risk with the service owner, plan a maintenance window and recovery procedure, and restrict untrusted-network access where feasible without assuming that network restrictions alone eliminate risk. Follow vendor instructions for any restart and rollback; do not undo hardening merely to restore functionality without assessing exposure.
- Apply the hardening configuration and scripts in [KB000129466](https://mitel.service-now.com/mitel?id=kb_article&sys_id=c05111a3c3389f5032e32c65e00131d9) as appropriate to the deployment. Revision 2.0 adds MiCollab hardening-script compatibility for v10.2 SP1 FP2 and v9.8 SP3 FP2; confirm the applicable KB procedure before use. Hardening and updating do not remove an existing compromise.
- The KB returned no article text in this review; its detailed steps and prerequisites could not be independently verified. If access is unavailable, contact a Mitel Authorized Partner or Mitel Product Support rather than guessing at commands or settings.

## Verification

- Confirm the running product and build in the supported administrative interface, not just an installer or package inventory. Record applied hardening and its outcome against the current vendor KB with the operator or partner; where evidence is unavailable, mark the status unknown.
- Review effective access rules and use authorized, benign connection checks from representative trusted and untrusted locations to confirm intended restrictions. Test required calling, conferencing and other affected functionality with service owners. Avoid exploit probes on production systems.
- Verify the running build and update status against the vendor instructions, including any required restart: MiCollab 10.3 HF1 (10.3.0.105) or later, and MiVB SVI R2.1.0.9-6 or later. Recheck exposure and function; do not treat a successful service test as proof of a clean system.

## Compromise response

Escalate suspected compromise to incident response and Mitel or an authorized partner. Preserve relevant logs, configuration, snapshots and system evidence before changes where operationally safe, noting timestamps and chain of custody. Investigate product and host activity, gateway access, identity and service accounts, downstream systems and possible persistence or unauthorized changes. Scope and contain affected systems in coordination with communications owners; rotate potentially exposed credentials and recover from trusted sources as appropriate. Apply available mitigation and eventual fixes during recovery, but independently investigate and remediate persistence and affected accounts. Neither clean logs nor mitigation proves an environment was never compromised.

## Sources

- [CISA Known Exploited Vulnerabilities catalog JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog version 2026.12.18, released 2026-12-18: the eight Mitel CVEs added 2026-12-18, 2026-12-21 due date, required action, ransomware-use and forensic-triage fields.
- [Mitel MISA-2026-0015](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015), revision 3.0, 2026-12-17: active-exploitation confirmation, CVE descriptions and scores, affected builds, fixes, and hardening guidance.
- [Mitel KB000129466](https://mitel.service-now.com/mitel?id=kb_article&sys_id=c05111a3c3389f5032e32c65e00131d9): vendor hardening instructions; article content was not accessible in this review. Mitel directs users without access to an authorized partner.
- [CVE-2026-146888](https://www.cve.org/CVERecord?id=CVE-2026-146888), [CVE-2026-146879](https://www.cve.org/CVERecord?id=CVE-2026-146879), [CVE-2026-146868](https://www.cve.org/CVERecord?id=CVE-2026-146868), [CVE-2026-146859](https://www.cve.org/CVERecord?id=CVE-2026-146859), [CVE-2026-146857](https://www.cve.org/CVERecord?id=CVE-2026-146857), [CVE-2026-155117](https://www.cve.org/CVERecord?id=CVE-2026-155117), [CVE-2026-155111](https://www.cve.org/CVERecord?id=CVE-2026-155111), and [CVE-2026-155112](https://www.cve.org/CVERecord?id=CVE-2026-155112): MITRE CVE records published 2026-12-18; affected products, prerequisites, impacts, and fixed-version metadata.
- [Mitel MISA-2026-0012](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012): earlier MiCollab AWV advisory, separately tracked in [the AWV guide](micollab.md).
- [CERT-FR CERTFR-2026-ALE-018](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018): distinction between the earlier CVEs and the December advisory, and earlier-campaign investigative leads.
