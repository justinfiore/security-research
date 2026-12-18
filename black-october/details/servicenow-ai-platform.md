# ServiceNow AI Platform: sandbox escapes and stored plaintext passwords

**Last updated:** 2026-12-18 (America/New_York)

[Main ServiceNow summary](../black-october-2026.md#servicenow-ai-platform-admin-sandbox-escape-and-stored-plaintext-passwords) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

ServiceNow published the October 29 issues below together; two meet this collection's High/Critical bar. The third does not and is recorded only so it is not confused with the others. On December 17, ServiceNow published the separate Critical CVE-2026-138442 sandbox escape.

| Issue | Score | Who can use it | What it does |
|---|---|---|---|
| [CVE-2026-138442](https://www.cve.org/CVERecord?id=CVE-2026-138442): unauthenticated sandbox escape | ServiceNow (CNA) CVSS 4.0 **9.3 Critical** (`AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`) | An unauthenticated network user | Bypass script sandbox restrictions and execute arbitrary code on the affected instance. |
| [CVE-2026-103093](https://www.cve.org/CVERecord?id=CVE-2026-103093): Rhino sandbox escape | ServiceNow (CNA) CVSS 4.0 **9.4 Critical** (`AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`) | An authenticated user with the **admin** role | Bypass Rhino sandbox restrictions and execute arbitrary code on the host operating system. |
| [CVE-2026-103094](https://www.cve.org/CVERecord?id=CVE-2026-103094): plaintext password stored in a system table | ServiceNow (CNA) CVSS 4.0 **7.1 High** (`AV:N/AC:L/AT:P/PR:L/UI:N/VC:H/VI:N/VA:N/SC:H/SI:H/SA:N`). The record title says "Cleartext Storage of OAuth Credentials"; the description says a user's plaintext password. | A user who can read that table and otherwise would not be entitled to the password | A user's plaintext password can be persisted in a system table. |
| [CVE-2026-6877](https://www.cve.org/CVERecord?id=CVE-2026-6877): domain separation bypass in the SR – CSM – Task Plan Templates Store app | ServiceNow (CNA) CVSS 4.0 **5.3 Medium** | An authenticated user with a specific role, and only if that Store app is installed | Create records in domains the user cannot access. Below this collection's admission bar. |

CVE-2026-138442's CNA record says ServiceNow detected **limited exploitation before remediation** and notified customers it identified as affected. Its December batch advisory says ServiceNow "did not identify evidence of malicious exploitation related to these issues." Both are primary ServiceNow statements, but they conflict and ServiceNow has not publicly reconciled them. The CNA statement is specific to CVE-2026-138442; neither source names victims, attackers, dates, or a public exploit.

NVD lists the records as received and has not published its own scores. CISA's October 29 enrichment records Exploitation "none" for both CVE-2026-103093 and CVE-2026-103094. ServiceNow says it did not identify malicious exploitation of the October batch.

**CISA KEV:** Not listed (catalog 2026.12.17, checked 2026-12-18) for CVE-2026-138442, CVE-2026-103093, CVE-2026-103094, or CVE-2026-6877. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery | Unknown | ServiceNow says the issues came from internal testing, customer assessments, or its disclosure and bug-bounty programs. No report date is published. [KB3228994][kb] |
| CVE records published | 2026-10-29 18:54:22 UTC (CVE-2026-103093), 18:40:52 UTC (CVE-2026-103094), 18:49:37 UTC (CVE-2026-6877) | ServiceNow CNA. [CVE-2026-103093][cve093] |
| Public advisory | 2026-10-29; time/TZ unknown | KB3228994 version 1.0, "Initial publication". [KB3228994][kb] |
| CISA exploitation assessment | 2026-10-29 20:36 UTC (CVE-2026-103093) and 20:38 UTC (CVE-2026-103094) | ADP records Exploitation "none". |
| CVE-2026-138442 published | 2026-12-17 19:46:43 UTC | ServiceNow CNA published the 9.3 Critical unauthenticated sandbox escape and states limited exploitation occurred before remediation. [CVE-2026-138442][cve442] |
| December advisory | 2026-12-17; time/TZ unknown | ServiceNow's December batch advisory covers CVE-2026-138442 and says it did not identify evidence of malicious exploitation related to the batch. [December advisory][december] |

## Detection

1. For [CVE-2026-138442][cve442], the CNA lists builds before these as affected: **Yokohama Patch 13 Hot Fix 5a**, **Zurich Patch 10 Hot Fix 4b**, **Zurich Patch 12**, **Zurich Patch 12a**, **Zurich Patch 13**, **Australia Patch 5**, **Australia Patch 5a**, **Australia Patch 6**, **Australia Patch 7**, **Australia Patch 8**, **Brazil Patch 1**, and **Brazil Patch 2**. The December advisory additionally identifies weekly patched releases: Zurich Patch 12/12m/12a/13 **W46 and later**; Australia Patch 5a/5b/5c/6/6m/7/8/9 **W46 and later**; and Brazil Patch 2/2m **W46 and later**. It separately lists Zurich Patch 12a W48 and Australia Patch 5b W48 for November Patching Program participants.
2. Read the instance family and patch from the instance version, not from a ticket that says "September patching." Hosted instances that already received the September Patching Program builds below include both October platform fixes. Self-hosted instances need the same build names installed locally; ServiceNow's self-hosted FAQ (KB3228997) is login-gated, so this guide does not add claims from it.
3. For [CVE-2026-103093][cve093], the CNA lists builds before these as affected: **Yokohama Patch 13 Hot Fix 4a**, **Zurich Patch 10 Hot Fix 3b**, **Zurich Patch 12**, **Zurich Patch 13**, and **Australia Patch 5**. KB3228994 also lists later builds that contain the same fix: Yokohama Patch 13 Hotfix 5a, and Zurich Patch 10 Hotfix 4b.
4. For [CVE-2026-103094][cve094], the fixed floor is wider. The CNA lists builds before: **Xanadu Patch 11 Hot Fix 7a**, **Yokohama Patch 13 Hot Fix 4a**, **Zurich Patch 10 Hot Fix 3a**, **Zurich Patch 11 Hot Fix 1**, **Zurich Patch 11m**, **Zurich Patch 12**, **Zurich Patch 13**, **Australia Patch 2 Hot Fix 3b**, **Australia Patch 4 Hot Fix 1**, **Australia Patch 4m**, and **Australia Patch 5**. A build that fixes only the sandbox escape is not necessarily the password-storage fix on Xanadu or the Australia hotfixes.
5. An instance whose family is older than the ranges above is not automatically safe. The CNA uses "before <fixed build>" inside each named family and does not publish a complete unaffected list for every older family. Treat an unlisted family as unknown until ServiceNow confirms it.
6. [CVE-2026-6877][cve6877] applies only when **SR - CSM - Task Plan Templates** is installed. In the instance, open **now/app-manager**, search for that application, and compare with 2.0.1, 3.0.0, 4.0.0, or 5.0.0. If it is not installed, that Medium issue does not apply. Version 3.0.0 requires Yokohama or later; Xanadu and earlier cannot install it and need a family upgrade. Version 2.0.1 is not a manual install.

There is no public indicator, log query, or scripted check for whether the sandbox escape ran or a password was written to the table. ServiceNow does not name the table. Absence of an alert is unknown, not safe.

## Remediation

1. For CVE-2026-138442, ServiceNow says it deployed the update to hosted instances and provided it to partners and self-hosted customers. For self-hosted instances, promptly apply the update or upgrade to a patched release in [Detection](#detection); the December advisory names the Support-case subject "December 2026 Batched CVE Release."
2. For the October issues, confirm the running release is one of the builds in [Detection](#detection). ServiceNow says hosted instances already on those builds need no further platform action for those three CVEs. If it is not, open a Support case with the subject ServiceNow specifies: "October 2026 Batched CVE Release".
3. For self-hosted instances, install the same family build ServiceNow provided to partners and self-hosted customers. Do not invent a patch number from the hosted hotfix list if your delivery package uses a different name; match the CNA's fixed floor for your family.
4. The October Rhino sandbox escape needs an admin role. Removing unused admin accounts reduces who can reach it, but it is not a substitute for the update, and ServiceNow publishes no configuration workaround. CVE-2026-138442 is unauthenticated, so do not use that control as a mitigation for it.
5. For the password-storage flaw, the update stops the unintended persistence. It does not say whether passwords already written to the table are removed. After the update, treat passwords that may have been readable by a less-privileged user as exposed: reset them and revoke sessions for accounts that could have been read. ServiceNow does not name which accounts or table, so this is a precaution, not a confirmed exposure list.
6. For the Medium Store app, upgrade SR - CSM - Task Plan Templates to 3.0.0 or later, or reach 2.0.1 by upgrading the instance family as KB3228994 describes. Skip this if the app is not installed.

## Verification

- Confirm the instance version string is at or above the fixed floor for CVE-2026-138442 and both October High/Critical CVEs, not only one Critical issue.
- Sign in and load an admin page you already use. Do not attempt a sandbox escape or a password read.

## Compromise response

For CVE-2026-138442, the CNA record reports limited exploitation before remediation, while the batch advisory's no-malicious-exploitation statement conflicts with it. If the affected instance was reachable before its update, preserve relevant instance logs and activity history before cleanup, and open a ServiceNow Support case; ServiceNow says it directly notified customers it identified as affected. Neither source publishes indicators, a victim list, attacker attribution, or a method to establish that this CVE was used.

For the October sandbox escape, ServiceNow says it did not identify malicious exploitation. If an admin account you do not trust was active before its fix, preserve instance logs and the admin's activity history before cleanup, and look for unexpected script includes, scheduled jobs, and new admin users. Updating the platform closes the documented path; it does not show whether that path was used.

For the password flaw, identify accounts whose passwords may have been stored where a less-privileged user could read them, reset those passwords at the identity provider or local account, and invalidate existing sessions. A version check cannot show whether a password row was read.

## Sources

- [ServiceNow KB3228994][kb] — October 29, 2026 advisory: scores, the three issues, hosted fixed builds, and the statement of no identified exploitation.
- [CVE-2026-103093][cve093] — ServiceNow CNA, published 2026-10-29 18:54:22 UTC, CVSS 4.0 9.4 Critical, affected floors, CISA ADP Exploitation "none".
- [CVE-2026-103094][cve094] — ServiceNow CNA, published 2026-10-29 18:40:52 UTC, CVSS 4.0 7.1 High, wider affected floors, CISA ADP Exploitation "none".
- [CVE-2026-6877][cve6877] — ServiceNow CNA, CVSS 4.0 5.3 Medium; included so the Store-app issue is not treated as one of the High/Critical flaws.
- [CVE-2026-138442][cve442] — ServiceNow CNA, published 2026-12-17 19:46:43 UTC, CVSS 4.0 9.3 Critical, affected floors, and the limited-exploitation statement.
- [ServiceNow December advisory][december] — batch advisory's patched weekly releases and its conflicting statement that ServiceNow did not identify evidence of malicious exploitation.
- [CISA KEV JSON feed][kev] — none of the four CVEs listed (catalog 2026.12.17).

[kb]: https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3228994
[cve093]: https://www.cve.org/CVERecord?id=CVE-2026-103093
[cve094]: https://www.cve.org/CVERecord?id=CVE-2026-103094
[cve6877]: https://www.cve.org/CVERecord?id=CVE-2026-6877
[cve442]: https://www.cve.org/CVERecord?id=CVE-2026-138442
[december]: https://trust.servicenow.com/notifications/99cabd23-2770-47ad-9145-bbe85dac7aa4
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
