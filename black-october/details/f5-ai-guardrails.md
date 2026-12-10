# F5 AI Guardrails and Red Team: server-side request forgery

**Last updated:** 2026-12-10 (America/New_York)

[Back to main guide](../black-october-2026.md#f5-ai-guardrails-and-red-team-server-side-request-forgery)

[CVE-2026-144435](https://www.cve.org/CVERecord?id=CVE-2026-144435) affects the F5 AI Guardrails and Red Team web interface. F5's CNA record identifies versions **10.102.0.7 through versions before 10.160.5.1** as affected; its default status for other versions is unknown. The described attack requires the non-default `CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL` setting to be `True` and an authenticated attacker with high-level web-interface administrative access. The attacker may cause HTTP requests to local-network services, potentially accessing them. F5 reports that the vulnerability has been exploited; neither the start of exploitation nor the affected organizations are specified in the record.

**Severity:** F5 rates it **High, CVSS 4.0 8.5** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`) and **Medium, CVSS 3.1 6.5** (`CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:U/C:H/I:H/A:N`). These are different scoring systems, not interchangeable ratings. [F5 CNA record](https://cveawg.mitre.org/api/cve/CVE-2026-144435).

**CISA KEV:** [CVE-2026-144435](https://www.cve.org/CVERecord?id=CVE-2026-144435) listed — added 2026-12-09, federal due date 2026-12-23. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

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
| Discovery | Unknown | F5 credits itself as finder and records internal discovery, but gives no discovery date. [CNA record](https://cveawg.mitre.org/api/cve/CVE-2026-144435). |
| Public disclosure | 2026-12-09 15:00 UTC | F5's CNA `datePublic`; record published at 15:39:25 UTC. [CNA record](https://cveawg.mitre.org/api/cve/CVE-2026-144435). |
| Patch availability | Unknown | The CNA affected range ends before 10.160.5.1, but does not state a patch release date or supported upgrade path. Confirm availability and fixed builds with F5. |
| CISA KEV addition | 2026-12-09, time unknown | [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); this is not the exploitation start date. |
| Federal due date | 2026-12-23 | [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json). |

## Detection

1. Inventory AI Guardrails and Red Team instances, including provider-managed deployments. Identify the **running** version and web-interface exposure, and check the effective `CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL` value on each instance. Compare with the CNA range; unknown version, configuration, or provider status is **unknown**, not unaffected. Ask the provider for evidence where access is unavailable.
2. Review high-level administrator accounts, role assignments, authentication events, and management access. Determine who can reach the interface and whether the non-default setting was enabled during the investigation period, not merely whether it is enabled now.
3. Where available, correlate administrative sessions and workflow/configuration changes with application, proxy, firewall and destination-service logs for unexpected HTTP requests originating from the product to local services. Check destination, time, account and authorization against expected workflows. These are investigative leads, not published CVE-specific indicators or proof of exploitation; logging may not contain every field.

No absence of suspicious logs proves absence of exploitation: logging, retention, configuration history and network visibility may be incomplete. The CNA record supplies no specific indicators or detection signatures.

## Remediation

- Prioritize the affected deployments. The CNA range ends before **10.160.5.1**; this is a boundary, not by itself confirmation of a specific supported patch or upgrade route. Consult [F5 advisory K000163962](https://my.f5.com/manage/s/article/K000163962) or F5 support for the fixed build, availability, branch-specific instructions and hosted-service status. The advisory body was inaccessible during this review, so its patch instructions could not be independently verified.
- The CNA lists **no workaround**. As defense in depth, restrict web-interface access and high-level administrative privileges to trusted, authorized users, require strong authentication, and restrict unnecessary outbound access to local services. If operationally feasible, disable the non-default setting after assessing impact: this removes the described attack condition, but is not a vendor-confirmed workaround and does not replace a verified fix. Preserve evidence before changing an instance under investigation.
- Follow F5's supported deployment procedure, including any required restart or redeployment; avoid rolling back to an affected build. Plan change and recovery procedures with F5 rather than assuming a restart alone fixes the issue.
- CISA directs agencies to apply vendor mitigations in accordance with [BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) and its [forensic triage guidance](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk), follow applicable cloud guidance, or discontinue the product if mitigations are unavailable; evaluate internet exposure and patching requirements. The due date is a federal civilian agency deadline and an urgency signal for others. The feed marks ransomware use **Unknown** and forensic triage required **No** for this entry; that does not preclude investigation.

## Verification

- Obtain the running build/version from each instance or its provider after any change, and confirm with F5 that the deployed build is fixed and supported. An installation record or image tag alone does not establish what is running. Check every replica and retain the evidence.
- Verify the effective configuration, administrator access and outbound restrictions after restart or redeployment. Test ordinary authorized workflows and connectivity to a benign, operator-controlled service as appropriate; do not run exploit probes against production. A successful functional test does not establish absence of compromise.

## Compromise response

Preserve relevant configuration history, administrator authentication and audit records, network logs and destination-service logs according to incident procedures. Investigate anomalous privileged sessions and local HTTP requests, identify potentially accessed services and data, and assess whether credentials or tokens were exposed. Contain affected access, rotate potentially compromised credentials as appropriate, and recover affected systems from trusted sources. Coordinate with F5 and the incident-response team; patching alone does not undo prior access or establish the scope of an incident.

## Sources

- [F5-authored CNA record](https://cveawg.mitre.org/api/cve/CVE-2026-144435) — affected range, conditions, scores, exploitation statement and workaround status.
- [F5 advisory K000163962](https://my.f5.com/manage/s/article/K000163962) — direct vendor advisory; its body returned a loading/CSS error during this review.
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog version 2026.12.09, checked 2026-12-10; listing, due date, action, ransomware and triage fields.

**Last updated:** 2026-12-10 (America/New_York)
