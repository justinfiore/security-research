# Apache Roller: an Atom entry reads a file, and a link creates an administrator

**Last updated:** 2026-12-07 (America/New_York)

[Back to Roller summary](../black-october-2026.md#apache-roller-an-atom-entry-reads-a-file-and-a-link-creates-an-administrator) · [Changelog](../../CHANGELOG.md)

Apache Roller is a Java blog server. Release 6.1.7, announced November 11, fixes fifteen flaws. Two are at 7.0 or higher. The December 2 release **6.1.8 fixes 22 additional vulnerabilities** affecting 6.1.7 and, in most cases, earlier versions. Apache recommends every installation upgrade to 6.1.8. [Release announcement][post618] · [Apache advisory][adv618]

**Apache rates [CVE-2026-134176](https://www.cve.org/CVERecord?id=CVE-2026-134176) Critical, CVSS 3.1 9.8** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). Roller 6.1.6 through 6.1.7 accepts a request-controlled installer page title as a message key; Struts can evaluate part of an unknown key as an OGNL expression. An unauthenticated attacker can run commands with one request even after setup is complete; logged-in weblog owners can also use other authoring pages. Haruna Genri reported it. This is distinct from the exploited XML-RPC flaw below. Apache's December advisory does not report exploitation of this new flaw.

The same [advisory][adv618] gives these additional CVSS 3.1 scores and conditions; all are fixed in 6.1.8. Apache's qualitative rating is shown separately from its numerical score:

| CVE | Apache rating; CVSS 3.1 | Affected versions and conditions |
|---|---|---|
| [CVE-2026-138302](https://www.cve.org/CVERecord?id=CVE-2026-138302) | Important; 8.8 | 5.0.0–6.1.7: any registered user can modify and take over another account, including a global administrator, through profile form parameters. |
| [CVE-2026-134184](https://www.cve.org/CVERecord?id=CVE-2026-134184) | Important; 7.5 | 5.1.2–6.1.7: unauthenticated OpenID discovery XXE can read server files or request other hosts, even when OpenID login is disabled. |
| [CVE-2026-134186](https://www.cve.org/CVERecord?id=CVE-2026-134186) | Important; 7.5 | 5.1.2–6.1.7: unauthenticated long comments can exhaust CPU during banned-word checks. |
| [CVE-2026-134626](https://www.cve.org/CVERecord?id=CVE-2026-134626) | Important; 7.5 | 5.1.2–6.1.7: command execution when an administrator uses Ping Now and an attacker controls the configured ping target's error reply or its plain-HTTP traffic. |
| [CVE-2026-134187](https://www.cve.org/CVERecord?id=CVE-2026-134187) | Important; 7.4 | 5.1.2–6.1.7: the LDAP external-login placeholder can authenticate a known user when AtomPub or XML-RPC is enabled, or after switching from LDAP to database login. |
| [CVE-2026-134743](https://www.cve.org/CVERecord?id=CVE-2026-134743) | Moderate; 7.5 | 6.1.6–6.1.7: long comments can exhaust CPU when HTML comments are enabled, which is not the default. |

Apache also rates three other 6.1.8 issues Important despite CVSS 3.1 scores below 7: [CVE-2026-129487](https://www.cve.org/CVERecord?id=CVE-2026-129487) and [CVE-2026-134185](https://www.cve.org/CVERecord?id=CVE-2026-134185) (both 6.1, XSS), and [CVE-2026-129486](https://www.cve.org/CVERecord?id=CVE-2026-129486) (5.4, template editing when custom themes are disabled). The advisory lists the other twelve as Moderate or Low, with their individual ranges and prerequisites.

**Apache rates [CVE-2026-105153](https://www.cve.org/CVERecord?id=CVE-2026-105153) CVSS 3.1 7.7 High** (`CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N`). The advisory says Important. An account with no weblog permissions submits an Atom entry. The parser allows external parameter entities and external DTD subsets, so the server reads a file it can read or requests a URL the attacker names. The parse happens before the per-weblog authorization check and before the check of whether AtomPub is enabled, so a default installation is reachable. Affected: 4.0 through 6.1.6. Kaya Emre Arikan reported it.

**Apache rates [CVE-2026-118411](https://www.cve.org/CVERecord?id=CVE-2026-118411) CVSS 3.1 8.8 High** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H`). The advisory says Important. The request-token check applied only to POST, and administrative actions also accepted GET. A logged-in administrator who opens a link the attacker controls runs one, including creating an administrator. Affected: 5.0.1 through 6.1.6. The CVE record was still Reserved on November 12; the score and the range are from the advisory. hataehoon reported it.

A third flaw, [CVE-2026-123374](https://www.cve.org/CVERecord?id=CVE-2026-123374), is the other one Apache rates Important: the XML-RPC client deserializes a weblog-update ping response, so the ping target can run code. The advisory gives no number. It affects 4.0 through 6.1.6. David Joudelat reported it.

On November 17 Apache published [CVE-2026-129448](https://www.cve.org/CVERecord?id=CVE-2026-129448) and rates it **CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). The advisory says it is the same vulnerability as [CVE-2026-82384](https://www.cve.org/CVERecord?id=CVE-2026-82384), which listed only 6.1.5. The new record covers **4.0.0 through 6.1.4**: the XML-RPC endpoint accepts vendor extension types and deserializes them before authenticating the requester, so a remote attacker with no account can run code. Apache writes: "This issue is being actively exploited." The fix it names is **6.1.6 or later**, which disables the extension types and rejects XML-RPC requests when the feature is disabled. The recommended 6.1.8 is past that floor. Turning XML-RPC off in the administration UI is not enough on an older build, because the request is deserialized before that setting is checked. Until the upgrade, set `enabledForExtensions` to `false` in `WEB-INF/web.xml`, or remove the `/roller-services/xmlrpc` servlet mapping, and restart. n0mi1k found it and Matt Raible reported the wider range. CISA added it to KEV on 2026-11-20.

The project lists twelve more, nine Moderate and three Low. None of those is 7.0 or higher. 6.1.7 is the fix for all fifteen. Planet is off by default after the upgrade, and the entry editor applies the Limited role to each entry.

**CISA KEV:** Listed — [CVE-2026-129448](https://www.cve.org/CVERecord?id=CVE-2026-129448) was added 2026-11-20, federal due date 2026-11-23. CISA requires mitigations per the vendor and forensic triage under BOD 26-04. Ransomware use is Unknown. [CVE-2026-82384](https://www.cve.org/CVERecord?id=CVE-2026-82384), the same flaw on 6.1.5, is not listed separately. The other CVEs described above and all 22 in the 6.1.8 advisory are not listed (catalog 2026.12.04, checked 2026-12-07). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Project post | 2026-11-10; time unknown | Dave Johnson says 6.1.7 fixes fifteen flaws and to upgrade now. The advisories were not up yet. [Post][post] |
| **Public announcement and fix** | **2026-11-11 03:14 UTC** | The CVE-2026-105153 advisory. The 8.8 advisory is timestamped 03:17 UTC and the deserialization advisory 03:18 UTC the same day. [Advisory][adv105153] |
| **CVE-2026-129448** | **2026-11-17 11:02:58 UTC** | Apache says the XML-RPC deserialization flaw, the same one as CVE-2026-82384, covers 4.0.0 through 6.1.4 and is being actively exploited. Fixed in 6.1.6. [Advisory][adv129448] |
| **CISA KEV** | **2026-11-20; catalog released 17:48:39 UTC** | CVE-2026-129448 added. Federal due date 2026-11-23. CVE-2026-82384 is not listed separately. [KEV][kev] |
| **6.1.8 release and advisory** | **2026-12-02 17:24:09 -0500** | Apache's advisory describes 22 fixes, including the Critical installer RCE; the release announcement gives December 2 without a time. [Advisory][adv618] · [Release][post618] |
| **Private discovery** | **Unknown** | The reviewed advisories name reporters but do not establish discovery dates. |
| **Last updated** | **2026-12-07 (America/New_York)** | Added the 6.1.8 fixes and upgrade guidance. |

## Detection

1. **Version.** Inventory the deployed WAR and running instance, not just the downloaded package. 6.1.6–6.1.7 are affected by the installer RCE, and 6.1.7 is affected by all 22 December issues; earlier versions vary by issue. 6.1.7 fixes the November 11 flaws and is past the 6.1.6 floor Apache names for CVE-2026-129448, but does not fix the December issues. CVE-2026-129448 covers 4.0.0 through 6.1.4, and CVE-2026-82384 covers 6.1.5.
2. **AtomPub and XML-RPC.** Turning AtomPub off does not take a server out of CVE-2026-105153. Turning XML-RPC off in the administration UI does not take a server through 6.1.5 out of the deserialization flaw. Both advisories say the request is parsed before that check.
3. **Accounts.** Any authenticated account can submit the Atom entry. The deserialization flaw needs no account. The CVE-2026-118411 CSRF flaw needs an administrator to open a link; the separate CVE-2026-138302 account takeover needs a registered user.
4. **Investigate, do not probe.** Review available web and application logs for unexpected installer and profile requests, suspicious authoring actions, outbound ping targets and unusual command execution, alongside account and privilege changes. Retention, logging and attacker behavior limit these checks; absent entries do not prove absence of compromise. No specific indicator is provided in the December advisory.

## Remediation

1. Upgrade to **6.1.8 or later** and redeploy/restart the running application. Apache recommends 6.1.8 for all 22 December issues; older releases are not patched in place. 6.1.6 fixes the earlier XML-RPC deserialization flaw, and 6.1.7 fixes the November 11 flaws, but neither is sufficient for the December release.
2. Until the upgrade, set `enabledForExtensions` to `false` in `WEB-INF/web.xml`, or remove the `/roller-services/xmlrpc` servlet mapping, and restart. That is Apache's temporary step for CVE-2026-129448. It does not close the Atom flaw, the link flaw or the new installer RCE.
3. Read the [6.1.8 release notes][changes618] first and test custom themes and forms. Check **Absolute URL to site** under Server Admin > Configuration, especially behind proxies; template render limits, macro scope and accepted form parameter names have changed. If moving from before 6.1.7, also note Planet is off by default and the entry editor applies the Limited role to each entry.
4. Confirm the search index rebuild completes after upgrading from before 6.1.7: the project says it happens in the background at first startup and the old index holds commenter email addresses. Back up configuration and data before upgrading; rolling back to a vulnerable build restores exposure.
5. The upgrade does not show whether an entry already read a file, a request already ran code, or an administrator account was already created.

## Verification

- Confirm the running Roller and deployed artifact report 6.1.8 or later after restart, including each node.
- Check a weblog, administrator login, configured site URL, and necessary custom templates and forms with benign inputs. Do not submit an exploit-shaped installer request, Atom entry or link.

## Compromise response

Apache says CVE-2026-129448 is being actively exploited and publishes no indicator: no address, no request, and no file name.

- Review administrator accounts created or changed while an affected build through 6.1.7 was running.
- On 6.1.6–6.1.7 investigate possible command execution, unexpected profile changes and administrator account takeovers; preserve logs and host evidence, contain affected systems, and rotate exposed credentials as warranted. Patching alone cannot undo prior access.
- A server through 6.1.5 that was reachable on `/roller-services/xmlrpc` before the upgrade is the one Apache says is being exploited. The upgrade does not show whether a request already ran code.
- The upgrade does not remove an account already created or a file already read. Rotate a credential that file held.

## Sources

- [CVE-2026-105153 advisory][adv105153] — David M. Johnson, 2026-11-11 03:14 UTC. Important, CVSS 3.1 7.7. Affected 4.0 through 6.1.6. Fixed in 6.1.7.
- [CVE-2026-118411 advisory](https://lists.apache.org/thread/q2h1r9v5qqofxh8qds58dtqrhf85ll60) — 2026-11-11 03:17 UTC. Important, CVSS 3.1 8.8. Affected 5.0.1 through 6.1.6.
- [CVE-2026-123374 advisory](https://lists.apache.org/thread/577orljt8673gcvcv6nvwo2tnvykyxmt) — 2026-11-11 03:18 UTC. Important, no numeric score. Affected 4.0 through 6.1.6.
- [Project post][post] — November 10, 2026. Lists all fifteen with the project's severity and the behavior changes.
- [CVE-2026-105153](https://www.cve.org/CVERecord?id=CVE-2026-105153) — Apache CNA, published 2026-11-11. Same 7.7 score.
- [CVE-2026-129448 advisory][adv129448] — Arnout Engelen, 2026-11-17 11:02:58 UTC. Critical, CVSS 3.1 9.8. Same flaw as CVE-2026-82384. Affected 4.0.0 through 6.1.4. "This issue is being actively exploited." Fixed in 6.1.6.
- [Apache 6.1.8 advisory][adv618] — Dave Johnson for the Apache Roller PMC, 2026-12-02 17:24:09 -0500; severity, affected ranges, conditions and fixes for all 22 CVEs.
- [6.1.8 project announcement][post618] and [release notes][changes618] — upgrade and behavior changes.
- [CISA KEV][kev] — catalog 2026.12.04, checked 2026-12-07. CVE-2026-129448 was added 2026-11-20, due 2026-11-23; the other checked CVEs are not listed.

[adv105153]: https://lists.apache.org/thread/w7dsz19261myrcwx8ssbwr67hc1wfosj
[adv129448]: https://seclists.org/oss-sec/2026/q4/731
[post]: https://rollerweblogger.org/project/entry/apache-roller-6-1-7
[post618]: https://rollerweblogger.org/project/entry/apache-roller-6-1-8
[adv618]: https://seclists.org/oss-sec/2026/q4/982
[changes618]: https://github.com/apache/roller/blob/roller-6.1.8/CHANGES.md
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
