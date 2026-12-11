# TeamCity: a signed-in user runs code on the server

**Last updated:** 2026-12-11 (America/New_York)

On November 19 JetBrains' fixed-issues page added a second set. [CVE-2026-132891](https://www.cve.org/CVERecord?id=CVE-2026-132891) is Critical: an external pull request runs code on the server. JetBrains marks it fixed in **2026.2, 2026.1.4, and 2025.11.8**. The November 18 floors, 2026.1.3 and 2025.11.7, leave it in place. The same page lists more than twenty further High flaws in those builds, including Mercurial repository contents, the Kotlin DSL sandbox, and an unauthenticated denial of service through the agent protocol. The CVE record rates CVE-2026-132891 CVSS 3.1 9.8. JetBrains' page says Critical and does not print a number.

[Main TeamCity summary](../black-october-2026.md#teamcity-a-signed-in-user-runs-code-on-the-server) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

JetBrains published a new set of TeamCity On-Premises fixes on November 18, 2026. The fixes are in **2026.1.3** and **2025.11.7**. JetBrains is the CNA. This is not the unauthenticated flaw from July, [CVE-2026-63077](https://www.cve.org/CVERecord?id=CVE-2026-63077), which those same two builds already fixed. TeamCity Cloud is JetBrains' to patch.

| CVE | Score | Fixed in | What a signed-in user can do |
| --- | --- | --- | --- |
| [CVE-2026-132234](https://www.cve.org/CVERecord?id=CVE-2026-132234) | CVSS 3.1 **9.9 Critical**. `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H` | 2026.1.3 and 2025.11.7 | Argument injection in a Mercurial VCS root runs code on the server. |
| [CVE-2026-132237](https://www.cve.org/CVERecord?id=CVE-2026-132237) | 8.8 High | both | A path through the external artifact cache runs code. |
| [CVE-2026-132238](https://www.cve.org/CVERecord?id=CVE-2026-132238) | 7.7 High | 2026.1.3 and **2025.11.8** | A project viewer can read password parameter values. 2025.11.7 does not fix this one. |
| [CVE-2026-132240](https://www.cve.org/CVERecord?id=CVE-2026-132240) | 7.7 High | both | A Maven settings upload is parsed as XML with external entities. |
| [CVE-2026-132239](https://www.cve.org/CVERecord?id=CVE-2026-132239) | 7.6 High | both | A project viewer can use credentials stored for the Kubernetes integration. |
| [CVE-2026-132242](https://www.cve.org/CVERecord?id=CVE-2026-132242) and [CVE-2026-132243](https://www.cve.org/CVERecord?id=CVE-2026-132243) | 7.6 High | both | Stored script, in the Promote build dialog and on the Docker Container Info tab. |
| [CVE-2026-132244](https://www.cve.org/CVERecord?id=CVE-2026-132244) | 8.1 High | both | Stored script on the Disk Usage and Build Time pages. |
| [CVE-2026-132245](https://www.cve.org/CVERecord?id=CVE-2026-132245) | 7.5 High | both | An agent command result can stop the server answering. |

The records were published 2026-11-18. Several more from the same publication are below 7.0, including privilege escalation through a restricted token at 3.1, and they do not change the upgrade. NVD has not scored them separately from the CNA.

**CISA KEV:** [CVE-2026-136858](https://www.cve.org/CVERecord?id=CVE-2026-136858) Listed — added 2026-12-10, federal due date 2026-12-13. CISA's listing means it has reliable evidence of in-the-wild exploitation. The other tracked CVEs—CVE-2026-132234, CVE-2026-132237, CVE-2026-132238, CVE-2026-132239, CVE-2026-132240, CVE-2026-132242, CVE-2026-132243, CVE-2026-132244, CVE-2026-132245, CVE-2026-132891, CVE-2026-132892, CVE-2026-133018, CVE-2026-133080, and CVE-2026-133089—are not listed (catalog 2026.12.10, checked 2026-12-10). CVE-2026-63077 is a different record and is not in this table. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-11-18; time unknown** | The CVE records. Fixed before 2026.1.3 and 2025.11.7. [CVE-2026-132234][cve] |
| Canadian notice | 2026-11-18; time/TZ unknown | AV26-1176 names 2025.11.7 and 2026.1.3 and does not name a CVE. [AV26-1176][ccc] |
| CISA KEV addition | 2026-12-10; time/TZ unknown | CISA added CVE-2026-136858, set a federal due date of 2026-12-13, and marked forensic triage as required. [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) |

## Detection

The build is on the server's Administration page. A 2026.1 build before 2026.1.4, a 2025.11 build before 2025.11.8, or any build before 2026.2 is inside CVE-2026-132891. A 2026.1 build before 2026.1.3, or a 2025.11 build before 2025.11.7, is also inside the November 18 9.9 flaw.

## Remediation

1. Upgrade TeamCity On-Premises to **2026.3**, **2026.2.3**, or **2026.1.7**. [CVE-2026-136858](https://www.cve.org/CVERecord?id=CVE-2026-136858), published 2026-12-02, is CVSS 3.1 9.1: an unauthenticated attacker who can reach the server over HTTP impersonates an authorized build agent. JetBrains' advisory, dated December 2, says every on-premises version is affected and that TeamCity Cloud is already corrected. CISA added the CVE to KEV on December 10 and directs organizations to apply mitigations in accordance with vendor instructions and perform forensic triage. A server that cannot move yet installs the supported security patch plugin, which covers 2021.2 and later and does not require a restart. 2026.2.2 and 2026.1.6 leave this one in place. The earlier floor still matters for the November set: [CVE-2026-133080](https://www.cve.org/CVERecord?id=CVE-2026-133080), published 2026-11-19, is CVSS 3.1 8.8: Maven repository settings run code, on 2026.2 before 2026.2.2 and on every build before 2026.1.6. [CVE-2026-133089](https://www.cve.org/CVERecord?id=CVE-2026-133089) is CVSS 3.1 8.1: the TFS helper process exposes a command server with no login, on the same ranges. 2026.2.1 and 2026.1.5 leave both. JetBrains' bug-fix post says 2026.2.2 fixes 40 security problems and 2026.1.6 fixes 38. [CVE-2026-133018](https://www.cve.org/CVERecord?id=CVE-2026-133018), also published 2026-11-19, is CVSS 3.1 8.8: a UI-patches callback in the Kotlin DSL sandbox runs code, fixed earlier, in 2026.2.1 and 2026.1.5. 2026.2.0 fixes [CVE-2026-132892](https://www.cve.org/CVERecord?id=CVE-2026-132892) and leaves that one. 2026.1.4 and 2025.11.8 fix the pull-request flaw, CVE-2026-132891, and leave both. The CVE record rates CVE-2026-132892 CVSS 3.1 8.1 and says it is resolved only in 2026.2. 2025.11 has no build named for CVE-2026-133018, CVE-2026-133080, CVE-2026-133089, or CVE-2026-136858.
2. TeamCity Cloud needs nothing from you.
3. JetBrains publishes no workaround for this set.

## Verification

- The Administration page shows 2026.3, 2026.2.3 or later, or 2026.1.7 or later. 2026.2.2 and 2026.1.6 still contain CVE-2026-136858 unless the security patch plugin is installed. 2026.2.1 and 2026.1.5 still contain CVE-2026-133080 and CVE-2026-133089. 2025.11.8 still contains CVE-2026-132892, and no 2025.11 build is named for CVE-2026-133018, CVE-2026-133080, CVE-2026-133089, or CVE-2026-136858.
- A project still builds. Do not send a Mercurial root built to inject an argument.

## Compromise response

CISA marks CVE-2026-136858 for forensic triage. Follow its [Forensics Triage Requirements](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk) and JetBrains' vendor guidance to determine the scope of compromise; patching alone does not establish whether the server was compromised. Assess whether unauthorized build-agent registration or impersonation could have affected builds, build secrets, results, or artifacts, and preserve relevant evidence for the investigation.

A VCS root or an artifact-cache setting that nobody added is a lead, and finding none does not clear the server.

## Sources

- [CVE-2026-132234][cve] — JetBrains, published 2026-11-18. CVSS 3.1 9.9. Fixed before 2026.1.3 and 2025.11.7.
- [CVE-2026-132891](https://www.cve.org/CVERecord?id=CVE-2026-132891) — JetBrains, published 2026-11-19. CVSS 3.1 9.8. The fixed-issues page says Critical and names 2026.2, 2026.1.4, and 2025.11.8. External pull requests.
- [JetBrains, fixed security issues](https://www.jetbrains.com/privacy-security/issues-fixed/) — the vendor's list of resolved issues and versions. CVE-2026-132892 is resolved only in 2026.2.
- [CVE-2026-132892](https://www.cve.org/CVERecord?id=CVE-2026-132892) — JetBrains, published 2026-11-19. CVSS 3.1 8.1. Affected from 0 before 2026.2.
- [Canadian Centre AV26-1176][ccc] — November 18, 2026. TeamCity before 2025.11.7 and before 2026.1.3.
- [CVE-2026-136858](https://www.cve.org/CVERecord?id=CVE-2026-136858) — JetBrains, published 2026-12-02. CVSS 3.1 9.1. Authentication bypass during agent registration. Fixed before 2026.3, 2026.2.3, and 2026.1.7.
- [JetBrains advisory](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/) — December 2, 2026. Every on-premises version. A security patch plugin covers 2021.2 and later. Cloud needs nothing.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.10, checked 2026-12-10. CVE-2026-136858 was added with a 2026-12-13 federal due date; the entry directs readers to JetBrains' advisory and CISA's forensic-triage guidance.
- [CISA Forensics Triage Requirements](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk) — guidance linked from the KEV entry for determining compromise scope.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-132234
[ccc]: https://www.cyber.gc.ca/en/alerts-advisories/jetbrains-security-advisory-av26-1176
