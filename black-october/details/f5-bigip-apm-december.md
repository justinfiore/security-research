# F5 BIG-IP APM: VDI remote code execution

**Last updated:** 2026-12-10 (America/New_York)

[Main F5 BIG-IP APM summary](../black-october-2026.md#f5-big-ip-apm-vdi-remote-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-145717](https://www.cve.org/CVERecord?id=CVE-2026-145717) affects BIG-IP when Access Policy Manager (APM) is provisioned and a Virtual Desktop Infrastructure (VDI) profile is configured. An unauthenticated remote attacker can send undisclosed requests that cause the Traffic Management Microkernel (TMM) to execute attacker-supplied code. F5 describes this as a data-plane issue, not control-plane exposure. F5, the CNA, rates it **Critical: CVSS 3.1 9.8** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and **CVSS 4.0 9.3** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`). [F5 CNA record][cna]

**CISA KEV:** [CVE-2026-145717](https://www.cve.org/CVERecord?id=CVE-2026-145717) Listed — added 2026-12-09, federal due date 2026-12-12. [What KEV means](../black-october-2026.md#what-cisa-kev-means). CISA requires forensic triage under its directive; ransomware campaign use is unknown. The due date applies to U.S. federal civilian agencies, and is an urgency signal for other organizations. [KEV feed][kev]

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
| Private discovery or report | Unknown | F5 credits Magnus Stubman of Mandiant; the CNA record does not give a discovery or report date. [F5 CNA][cna] |
| Public announcement | 2026-12-09 15:00 UTC | F5 CNA `datePublic`; the CVE record was published at 15:39:21 UTC. [F5 CNA][cna] |
| Engineering hotfixes | By 2026-12-09, time unknown | F5's CNA identifies the branch-specific fixed builds below; CERT-FR's December 9 advisory lists the corresponding engineering hotfix files. [F5 CNA][cna]; [CERT-FR][certfr] |
| CISA KEV addition | 2026-12-09, time unknown | CISA's listing reflects known exploitation, not the date exploitation began. Federal due date: 2026-12-12. [KEV feed][kev] |

## Detection

1. Inventory all BIG-IP appliances and virtual editions, their running versions and hotfix builds, including both members of HA pairs. Identify whether APM is provisioned and whether a VDI profile is configured. Map the associated virtual servers and network paths, including internet exposure; prioritize reachable instances. APM alone, or an unrelated BIG-IP module alone, does not establish this flaw's configuration condition.
2. The [F5 CNA record][cna] identifies affected starting points at 21.1.0, 17.5.0 and 17.1.0; [CERT-FR][certfr] describes the affected 17.5.0–17.5.1 and 17.1.0–17.1.3 lines. Compare exact running builds against the hotfixes below, not just the major version. F5 did not evaluate versions past End of Technical Support, and the record's default status is unknown: consult F5 about other or unsupported builds rather than treating them as unaffected.
3. Preserve and review available APM, virtual-server access, system, authentication, configuration-change and TMM logs for unexpected requests, unusual connections, unexplained restarts or administrative changes. These are investigation leads, not specific signatures of this CVE. [CERT-FR][certfr] says F5 provides indicators of compromise in [K000163963][advisory]; obtain the current indicators from F5 or support and compare them with preserved evidence. The advisory content was inaccessible during this review, so specific indicators cannot be independently verified here.

Missing logs or indicators do not prove a system is clean, nor does a version inventory establish compromise. CISA lists active exploitation, but the exploit requests and exploitation start date are not established by the accessible CNA record.

## Remediation

Prioritize exposed, matching deployments. Install the correct F5 engineering hotfix for the running branch and build, with F5 Support's guidance where the upgrade path is unclear. The CNA lists the following fixed builds; CERT-FR independently names the corresponding `Hotfix-BIGIP-…-ENG.iso` files. These are **branch-specific alternatives**, not a single ordered range across all branches. [F5 CNA][cna]; [CERT-FR][certfr]

| Affected line | Fixed engineering hotfix builds in CNA notation |
|---|---|
| 21.1.0 | `21.1.0.4.0.48.3-EHF` |
| 17.5.0–17.5.1 | `17.5.1.11.0.177.12-EHF` or `17.5.1.10.0.104.35-EHF` |
| 17.1.0–17.1.3 | `17.1.3.7.0.57.4-EHF` or `17.1.3.6.0.17.20-EHF` |

Confirm the applicable upgrade path and exact package for the installed base or custom hotfix with [F5's hotfix considerations][hotfix] or F5 Support; the hotfix considerations page was also inaccessible in this review. Do not assume a hotfix for one branch applies to another. Plan HA failover and maintenance, preserve a known-good configuration and recovery plan, and follow F5's installation and boot instructions. A rollback to a vulnerable boot image restores exposure.

Until patched, the CNA says to **contact F5 Support for an iRule mitigation**. Obtain and apply it through F5's instructions; the CNA does not publish the rule or establish that it replaces patching. Restrict access to the affected service where operationally feasible, or discontinue its use if a vendor mitigation is unavailable. CISA's [required action and forensic triage guidance][kev] apply to federal agencies; follow the [BOD 26-04 implementation guidance](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk) for those requirements.

## Verification

After installation and any required reboot or failover, check the **running** version and engineering hotfix on every active and standby appliance against F5's selected build, not merely the downloaded or installed image. Verify HA synchronization and failover, the APM/VDI configuration, intended access restrictions and ordinary authorized VDI login and application traffic. If using the interim iRule, confirm its attachment and expected benign traffic behavior with F5's guidance. Do not send exploit probes to production. Functional success alone neither proves the fix nor rules out prior compromise.

## Compromise response

Treat exposed affected systems as potentially compromised. Preserve volatile and persistent evidence, relevant remote logs, configuration and support diagnostics before disruptive changes where feasible; coordinate incident response and F5 Support without delaying urgent containment. Review F5's current indicators, access and authentication history, configuration and account changes, outbound connections, and downstream systems or credentials reachable from the device. If compromise is suspected, isolate as appropriate, investigate scope, rebuild or recover using trusted images and configurations, and rotate potentially exposed credentials or keys according to the incident plan. Patching alone does not remove an attacker or establish that the device was never compromised.

## Sources

- [F5 CNA CVE record][cna] — public time, impact, severity, affected version entries, fixed builds and support-provided iRule mitigation; accessed 2026-12-10.
- [F5 K000163963][advisory] — authoritative product advisory and indicators; direct read on 2026-12-10 returned a loading/CSS error rather than advisory text. Consult F5 Support or an authenticated session for its current instructions.
- [F5 K000164487][hotfix] — engineering hotfix considerations; direct read on 2026-12-10 likewise returned a loading/CSS error. Exact build-to-build upgrade mappings were not independently verified.
- [CERT-FR advisory CERTFR-2026-AVI-1712][certfr] — affected APM lines, hotfix filenames and reference to F5's indicators, 2026-12-09.
- [CISA KEV JSON feed][kev] — catalog `2026.12.09`, checked 2026-12-10; listing, required action, due date, forensic triage and ransomware status.

[cna]: https://cveawg.mitre.org/api/cve/CVE-2026-145717
[advisory]: https://my.f5.com/manage/s/article/K000163963
[hotfix]: https://my.f5.com/manage/s/article/K000164487
[certfr]: https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
