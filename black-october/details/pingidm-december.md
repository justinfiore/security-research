# PingIDM: policy execution and permission bypass

**Last updated:** 2026-12-10 (America/New_York)

[Main PingIDM summary](../black-october-2026.md#pingidm-policy-execution-and-permission-bypass) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-80325](https://www.cve.org/CVERecord?id=CVE-2026-80325) allows an authenticated user to execute arbitrary scripts on the IDM server through policy object validation, potentially taking control of the application. [CVE-2026-80326](https://www.cve.org/CVERecord?id=CVE-2026-80326) allows a lower-privileged user to bypass managed-object field permissions by copying objects, potentially elevating privileges or taking control. Ping Identity, the CNA, rates **each CVSS 4.0 9.3 Critical**, vector `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:N`.

| PingIDM versions, inclusive | 80325: Policy | 80326: Managed Objects |
|---|---|---|
| 8.1.0–8.1.1, 8.0.0–8.0.2, 7.5.0–7.5.3, 7.4.0–7.4.3, 7.3.0–7.3.3 | Affected | Affected |
| 7.2.0–7.2.2, 7.1.0–7.1.6, 7.0.0–7.0.4 | Not listed as affected in CNA record | Affected |

The CNA records default other versions to unaffected, but their deployment-specific guidance matters: for **80325**, fresh installations of 8.1.2, 8.0.3 and 7.5.4 are unaffected by default; upgrades to these versions also require a configuration update. The public **80326** record does not identify a fixed version or configuration. Do not treat the 80325 version or policy configuration guidance as a verified fix for 80326. [CNA records: 80325](https://cveawg.mitre.org/api/cve/CVE-2026-80325), [80326](https://cveawg.mitre.org/api/cve/CVE-2026-80326).

**CISA KEV:** [CVE-2026-80325](https://www.cve.org/CVERecord?id=CVE-2026-80325) and [CVE-2026-80326](https://www.cve.org/CVERecord?id=CVE-2026-80326) listed — each added 2026-12-04, federal due date 2026-12-07. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | The CNA credits Bruno Mendes; no private discovery date is established in its records. |
| Public announcement | 2026-12-01 17:00 UTC | Public date in both CNA records. |
| CVE publication | 2026-12-02 20:46:50 UTC (80325); 20:48:10 UTC (80326) | [80325](https://cveawg.mitre.org/api/cve/CVE-2026-80325); [80326](https://cveawg.mitre.org/api/cve/CVE-2026-80326). |
| Patch availability | Date unknown | For 80325, the CNA names new-install defaults in 8.1.2, 8.0.3 and 7.5.4 and requires a configuration update for upgrades. The exact 80326 fix and branch availability could not be verified. |
| CISA KEV | 2026-12-04, time/TZ unknown | Both added based on active exploitation; federal due date 2026-12-07. [CISA alert](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog). |

## Detection

1. Inventory all PingIDM instances, including containers, clustered nodes and non-public deployments. Compare the actual running build with each CVE's ranges above; record unknown versions separately. Identify reachable REST endpoints, authenticated roles, integration accounts and routes to the policy and managed-object services. A version match establishes applicability, not exploitation.
2. Read the effective `conf/access.json` and any deployed custom authorization configuration. For 80325, look for non-admin roles with broad `policy/*` access, including other overlapping rules: Ping says any passing access rule allows a request, and these rules govern direct HTTP calls, not internal script calls. Compare with [Ping's policy endpoint guidance](https://docs.pingidentity.com/pingidm/8.1/auth-guide/authorization-and-roles.html#restrict-policy-endpoint-access). For 80326, inventory delegated managed-object field permissions and users who can work with those objects; a policy endpoint review alone does not assess this flaw.
3. Preserve and review available [audit events](https://docs.pingidentity.com/pingidm/8.1/audit-guide/audit-log-topics.html): access, activity, authentication and configuration, along with gateway and host logs. Default JSON file locations include `openidm/audit/access.audit.json`, `activity.audit.json`, `authentication.audit.json` and `config.audit.json`. Correlate unusual policy validation requests, managed-object copy or modification activity, privileged role or field changes, unexpected scripts and service-account activity with user, time and source. These are investigation leads, not specific indicators or proof of exploitation.
4. Check log retention, configured topics and forwarding before interpreting gaps. Missing logs, benign-looking requests or no matching events do not establish that a system is uncompromised; the public sources do not establish a definitive detection signature.

## Remediation

1. Prioritize both issues immediately. CISA directs organizations to apply vendor mitigations, follow applicable BOD 26-04 and forensic-triage requirements, or discontinue use if mitigations are unavailable; evaluate internet exposure. The federal due date applies to U.S. federal civilian agencies and is an urgency signal for others. Ransomware use is **unknown**, and CISA marks forensic triage required for both. [KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
2. For **80325**, use Ping's supported upgrade path and consult [SECADV202607](https://support.pingidentity.com/s/article/PingIDM-SECADV202607). The CNA identifies 8.1.2, 8.0.3 and 7.5.4 as unaffected by default for new installations, but upgrades need a configuration update. Ping's [upgrade preparation](https://docs.pingidentity.com/pingidm/8/upgrade-guide/before-you-upgrade.html) specifically directs users reusing `conf/access.json` to review policy endpoint rules. Ping's [authorization documentation](https://docs.pingidentity.com/pingidm/8.1/auth-guide/authorization-and-roles.html#restrict-policy-endpoint-access) says to narrow non-admin `policy/*` rules to required resources, generally `policy/managed/*`, and use a dedicated internal role for integrations needing other policy resources. Review all overlapping rules and operational dependencies; do not grant broad policy access to roles assigned to unprivileged users. Confirm branch-specific instructions with Ping, especially for older branches.
3. For **80326**, obtain the exact fixed release, upgrade path and any required configuration from Ping support. The advisory requires sign-in and its fix details were not independently verified here; the public CNA record names no fixed release. **The 80325 configuration change does not establish protection against 80326.** Until Ping confirms remediation, restrict exposure and unnecessary accounts or access as a defense-in-depth containment measure, assess operational impact, and consider isolating or discontinuing the affected service if a verified mitigation is unavailable. Do not represent these restrictions as a vendor-verified fix.
4. Before changes, back up the deployment, configuration and databases, preserve audit logs, and test the supported migration and rollback plan. Deploy and restart or recreate every affected node as required by the chosen update procedure; rolling back to an affected build or old broad access rules can restore exposure. Patching does not undo prior compromise.

## Verification

- On every running node, confirm the deployed build and effective configuration, not just a downloaded package or image tag. Compare 80325 upgrades against Ping's configuration instructions, including all matching policy rules. For 80326, retain Ping's explicit confirmation of the fix and configuration for the deployed branch; otherwise status remains unverified.
- In a controlled staging environment, use authorized test identities and harmless normal workflows to check intended policy validation, legitimate integrations and expected role-based access. Review managed-object field permissions against approved roles. These functional controls do not prove either vulnerability is absent; do not run exploit probes against production.
- Confirm audit collection and forwarding operate after deployment, and investigate missing coverage separately. Record node versions, configuration review, test results and any residual uncertainty.

## Compromise response

Preserve logs, configuration snapshots and relevant host evidence before alteration where feasible. Investigate authentication and access history, policy and script changes, managed objects and role assignments, scheduled tasks, and downstream provisioning or synchronization. Scope potentially affected identity stores and connected applications; contain suspicious accounts and hosts, revoke sessions, and rotate exposed credentials or secrets according to the incident plan. Restore trusted configurations and verify downstream privileges before returning service. Follow [CISA forensic triage guidance](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk) where applicable. Do not assume a patch removes persistence or repairs downstream changes.

## Sources

- Ping CNA records: [CVE-2026-80325](https://cveawg.mitre.org/api/cve/CVE-2026-80325), [CVE-2026-80326](https://cveawg.mitre.org/api/cve/CVE-2026-80326).
- [Ping vendor advisory SECADV202607](https://support.pingidentity.com/s/article/PingIDM-SECADV202607) — support login required; detailed fix and detection instructions could not be inspected. [PingIDM downloads](https://product-downloads.pingidentity.com/browse/idm/featured).
- Ping documentation: [authorization and policy endpoint access](https://docs.pingidentity.com/pingidm/8.1/auth-guide/authorization-and-roles.html#restrict-policy-endpoint-access), [upgrade preparation](https://docs.pingidentity.com/pingidm/8/upgrade-guide/before-you-upgrade.html), and [audit topics](https://docs.pingidentity.com/pingidm/8.1/audit-guide/audit-log-topics.html). Documentation is version-specific; confirm instructions for the deployed branch.
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.09, checked 2026-12-10; [CISA alert](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog).
