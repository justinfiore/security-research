# Veeam Backup & Replication and Agent for Linux: authorization bypass and local privilege escalation

**Last updated:** 2026-12-09 (America/New_York)

[Main Veeam summary](../black-october-2026.md#veeam-backup--replication-and-agent-for-linux-authorization-bypass-and-local-privilege-escalation) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-108142](https://www.cve.org/CVERecord?id=CVE-2026-108142) — Veeam CVSS 4.0 9.1 Critical; [CVE-2026-105477](https://www.cve.org/CVERecord?id=CVE-2026-105477) — Veeam CVSS 4.0 7.3 High.** CVE-2026-108142 allows an unauthenticated attacker to bypass authorization on the CDP Coordinator Service in affected Windows-based Veeam Backup & Replication and Veeam Software Appliance deployments. CVE-2026-105477 allows a local privilege escalation only on Veeam Agent for Linux installations managed by Backup & Replication. The same bulletin also fixes [CVE-2026-108140](https://www.cve.org/CVERecord?id=CVE-2026-108140) and [CVE-2026-108141](https://www.cve.org/CVERecord?id=CVE-2026-108141), both Veeam/HackerOne CVSS 4.0 5.9 Medium: a Restore Operator who controls a NAS share can write files on the backup server through a relative path traversal. Those two are below this guide's High threshold and do not change the fixed builds.

Veeam expanded KB4948 on 2026-12-01 with additional Critical, High and Medium issues fixed in the 13.1.2 release. **13.0.3 does not fix those added issues**, and 12.3.2 P4 does not fix CVE-2026-108146. See the issue and branch distinctions below.

**CISA KEV:** Not listed (catalog 2026.12.08, checked 2026-12-09) for the CVEs described in this guide. Veeam's bulletin does not report active exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Additional issues](#additional-issues)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private discovery | Unknown | Veeam's bulletin identifies HackerOne as the report source but does not establish a private-report date. |
| Public bulletin and fixed releases | 2026-10-27; time/TZ unknown | Veeam published KB4948 with affected ranges and fixed builds. [Veeam KB4948][veeam] |
| Bulletin expansion | 2026-12-01; time/TZ unknown | Veeam disclosed additional vulnerabilities addressed in the 2026-10-27 13.1.2 release, with distinct 13.0 and 12.x fix availability. [Veeam KB4948][veeam] |

## Additional issues

The following are Veeam's CVSS 4.0 scores and descriptions from [KB4948][veeam]. For all Backup & Replication and Enterprise Manager issues in these tables, Veeam lists 13.1.1.18 and earlier 13 builds as affected and **no 13.0.x fix**; upgrade 13.0.x to 13.1.2 or later. Unless otherwise noted, Backup & Replication issues affect both Windows-based deployments and the Veeam Software Appliance.

| CVE | Veeam severity | Conditions and impact | 12.x status |
|---|---|---|---|
| [CVE-2026-108557](https://www.cve.org/CVERecord?id=CVE-2026-108557) | High 8.6 | Any authenticated role, including Backup Viewer, can execute code on the mount server as the Mount Service account. | Not affected. |
| [CVE-2026-108556](https://www.cve.org/CVERecord?id=CVE-2026-108556) | High 7.1 | Local code execution as the Backup & Replication service account can escalate to root; applies to the appliance and Linux-based Backup & Replication. | Not affected. |
| [CVE-2026-108146](https://www.cve.org/CVERecord?id=CVE-2026-108146) | High 8.5 | A low-privileged role such as Backup Operator or Security Administrator can execute commands on managed Linux hosts using stored SSH credential privileges. | 12.3.2.4934 and earlier 12 builds affected; **no 12.x fix**. Upgrade to a fixed 13.x build. |
| [CVE-2026-108145](https://www.cve.org/CVERecord?id=CVE-2026-108145) | Critical 9.4 | Backup Operator can execute commands on the backup server as the Veeam Backup Service. | Not affected. |
| [CVE-2026-108144](https://www.cve.org/CVERecord?id=CVE-2026-108144) | Critical 9.5 | An unauthenticated remote attacker can gain Backup Administrator privileges on a Windows backup server while Enterprise Manager registration is pending. | Not affected. |
| [CVE-2026-108143](https://www.cve.org/CVERecord?id=CVE-2026-108143) | High 7.7 | An attacker controlling a managed backup infrastructure host can gain Backup Administrator access to the backup server. | Not affected. |
| [CVE-2026-108139](https://www.cve.org/CVERecord?id=CVE-2026-108139) | Medium 6.9 | An unauthenticated remote attacker can cause the Backup Service to deserialize untrusted data on a Windows backup server. | Not affected. |
| [CVE-2026-108138](https://www.cve.org/CVERecord?id=CVE-2026-108138) | Medium 5.1 | Backup Administrator can determine whether arbitrary files exist on the backup server and disclose certificate metadata. | Not affected. |
| [CVE-2026-105479](https://www.cve.org/CVERecord?id=CVE-2026-105479) | Critical 9.3 | An attacker holding an Updater token can execute commands as root on Linux-based backup servers and the appliance. | Not affected. |

The following additionally affect 12.3.2.4854 and earlier 12 builds; Veeam identifies **12.3.2 P4 (build 12.3.2.4934)** as a fix for these issues, as well as **13.1.2 (build 13.1.2.57)**. Unsupported product versions were not tested but are likely affected and should be considered vulnerable. The 12.x fix for these issues does not fix CVE-2026-108146.

| CVE | Veeam severity | Conditions and impact |
|---|---|---|
| [CVE-2026-93028](https://www.cve.org/CVERecord?id=CVE-2026-93028) | High 7.1 | A low-privileged Enterprise Manager user can download files restored by another user. |
| [CVE-2026-93027](https://www.cve.org/CVERecord?id=CVE-2026-93027) | Critical 9.4 | Backup Viewer or Backup Operator can misuse stored SSH credentials, including executing commands as root on managed Linux hosts; an incomplete fix for [CVE-2026-21670](https://www.cve.org/CVERecord?id=CVE-2026-21670). |
| [CVE-2026-93025](https://www.cve.org/CVERecord?id=CVE-2026-93025) | Critical 9.4 | Backup Viewer can recover credentials saved in the configuration database. |
| [CVE-2026-93023](https://www.cve.org/CVERecord?id=CVE-2026-93023) | High 8.2 | Backup Operator can expose stored credentials' NTLM challenge-response for offline password cracking. |
| [CVE-2026-93022](https://www.cve.org/CVERecord?id=CVE-2026-93022) | High 7.1 | A low-privileged user such as Backup Viewer can disclose the backup server machine account's NTLM hash. |
| [CVE-2026-93020](https://www.cve.org/CVERecord?id=CVE-2026-93020) | Medium 5.1 | An Enterprise Manager administrator can probe internal hosts and ports via SMTP settings validation. |
| [CVE-2026-87905](https://www.cve.org/CVERecord?id=CVE-2026-87905) | High 8.5 | Backup Viewer can disclose the backup server machine account's NTLMv2 hash. |
| [CVE-2026-87904](https://www.cve.org/CVERecord?id=CVE-2026-87904) | Critical 9.4 | Backup Operator can execute code as SYSTEM on the backup server. |
| [CVE-2026-87903](https://www.cve.org/CVERecord?id=CVE-2026-87903) | High 7.5 | Restore Operator can execute scripts as SYSTEM on the backup server. |

Two additional Medium agent flaws, [CVE-2026-93021](https://www.cve.org/CVERecord?id=CVE-2026-93021) (Linux) and [CVE-2026-87906](https://www.cve.org/CVERecord?id=CVE-2026-87906) (Mac), each scored 5.3, allow a local non-root member of the `veeam` group to read and modify exported backup data and potentially escalate to root. Veeam lists Agent for Linux 13.1.1.4 and earlier 13 builds and Agent for Mac 13.1.1.3 and earlier 13 builds, and agents distributed with Backup & Replication 12.3.2.4854 and earlier 12 builds, as affected. Fixes are Linux agent **13.1.2.11**, Mac agent **13.1.2.3**, and Backup & Replication **12.3.2 P4** for the 12.x distribution; no 13.0.x fix is planned. Unsupported versions were not tested but are likely affected and should be considered vulnerable.

## Detection

1. Inventory Windows- and Linux-based Veeam Backup & Replication, Enterprise Manager and Veeam Software Appliance deployments, including isolated backup-management hosts. For CVE-2026-108142, treat 13.1 through **13.1.1.18** and 13.0 through **13.0.2.29** as affected. Veeam states 12.x is not affected for that issue; check the additional issues above separately.
2. Inventory Veeam Agent for Linux only where it is managed by a Backup & Replication instance. For CVE-2026-105477, treat 13.1 through **13.1.1.4** as affected; Veeam states 13.0.x and 6.x are not affected.
3. Confirm the running product build through trusted management inventory or the product's supported version reporting, not merely an installer already downloaded to a host. Missing inventory or an unsupported deployment is **unknown**, not safe.
4. Record management-service reachability, Enterprise Manager registration state, role assignments, managed hosts, SSH credentials and Updater-token access. Inventory Linux and Mac agents separately for the additional agent issues. The original Medium path-traversal issues require a Restore Operator and an attacker-controlled NAS share; they affect 13.0 before 13.0.3 and 13.1 before 13.1.2, and Veeam states 12.x is not affected. Review audit and process logs for unexpected restores, role changes and commands; these are investigative leads, not specific indicators. The bulletin supplies no indicators of compromise and does not establish that any of these flaws has been exploited.

## Remediation

1. Follow Veeam's supported maintenance procedure and update affected Backup & Replication, Enterprise Manager and appliance installations to **13.1.2 (build 13.1.2.57)** or a later supported fixed build. **13.0.3 (build 13.0.3.63)** fixes the original CDP bypass and NAS traversal issues but not the later additions; there is no 13.0.x patch for those additions.
2. For the listed 12.x issues with a 12.x fix, install **12.3.2 P4 (build 12.3.2.4934)**; it does not fix CVE-2026-108146. For that issue Veeam offers no 12.x fix: upgrade to **13.1.2 or later**, not merely 13.0.3.
3. Update managed Linux agents affected by CVE-2026-105477 to **13.1.2 (build 13.1.2.11)**. For the additional Linux and Mac agent issues, use the component-specific or 12.x distribution fixes above.
4. Restrict management access to trusted administrative networks and review least-privilege role assignments during rollout. These measures reduce exposure but do not replace the fixed builds.
5. Plan and validate the update through normal backup/change-management procedures, including supported rollback planning. Ensure the management plane and protected backup/recovery workflows remain available; do not assume updating one server updates managed agents.

## Verification

- Confirm running component builds against the issue-specific targets above: 13.0.3 is insufficient for the December additions, and 12.3.2 P4 is insufficient for CVE-2026-108146. Confirm Linux and Mac agent versions separately.
- Exercise a normal authorized backup and recovery workflow in the approved maintenance window. Verify management-service exposure remains limited to intended administrative networks.
- Do not attempt authorization bypass or privilege-escalation proof-of-concept requests against production systems.

## Compromise response

Preserve Backup & Replication audit logs, Windows event/process telemetry, service configuration, agent-management records and network-flow evidence before cleanup. Investigate unexpected authorization changes, backup-job modifications, recovery activity, administrative accounts and changes to protected data. Rotate credentials and rebuild affected systems where the investigation establishes compromise; patching prevents the documented flaws but cannot prove prior management-plane activity was benign.

## Sources

- [Veeam KB4948][veeam] — CVSS scores, affected deployment types, affected ranges and fixed builds.
- [CVE-2026-108142][cve108142] and [CVE-2026-105477][cve105477] — CVE records.
- [Veeam KB4738](https://www.veeam.com/kb4738), [KB4696](https://www.veeam.com/kb4696), [Linux agent builds](https://www.veeam.com/kb2681), and [Mac agent builds](https://www.veeam.com/kb4354) — vendor release and build references.
- [CISA KEV JSON feed][kev] — catalog 2026.12.08 status.

[veeam]: https://www.veeam.com/kb4948
[cve108142]: https://www.cve.org/CVERecord?id=CVE-2026-108142
[cve105477]: https://www.cve.org/CVERecord?id=CVE-2026-105477
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
