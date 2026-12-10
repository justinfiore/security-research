# Zimbra Collaboration Suite: mailbox and authentication flaws

[Back to the main guide](../black-october-2026.md#zimbra-collaboration-suite-mailbox-and-authentication-flaws)

Rapid7's December disclosure and CVE publications describe distinct browser, mailbox, authentication, administration, local privilege-escalation and availability flaws. The 21 Critical/High findings in the December 3 CNA records below are not one vulnerability or one patch. Successful browser attacks can expose mailbox data and enable persistent access; other findings require a valid account, delegated administrator or local service-account access. Do not treat a proof of concept as evidence of in-the-wild exploitation.

**Last updated:** 2026-12-06 (America/New_York)

**CISA KEV:** Not listed (catalog 2026.12.04, checked 2026-12-06) for the 21 CVEs in the table below. Rapid7 demonstrates exploitation in research tests; those demonstrations do not establish in-the-wild exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Findings and applicability](#findings-and-applicability)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date | Evidence |
| --- | --- | --- |
| Private discovery | Unknown | Rapid7 reported 23 findings on 2026-04-17 and 32 more on 2026-08-19; do not assume either date is discovery for every CVE. [Disclosure timeline](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2/). |
| Recovery fix | 2026-09-24 | ZCS 10.1.21 fixes [CVE-2026-137847](https://www.cve.org/CVERecord?id=CVE-2026-137847) according to [Rapid7's patch analysis](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-137847.md). |
| Research publication and proxy patch | 2026-12-02 | [Rapid7 Part 2](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2/) and technical tracker; [10.1.22](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22) patches NGINX, not the outstanding application findings. |
| CNA records | 2026-12-03 | Rapid7 published the CVE records listed below. Publication of records is distinct from the December 2 research announcement. |

## Findings and applicability

Scores below are Rapid7 CNA CVSS 3.1 base scores, not an independent NVD assessment. Each linked CVE record provides its vector; the [researcher's live index](https://github.com/jburgess-r7/zimbra-vulnerability-tracker#vulnerability-index) provides individual technical analyses and package review. Unless otherwise noted, the CNA records list 10.1.0–10.1.21 as affected, while Rapid7's later package review extends the same findings to **10.1.22** and reports no confirmed fix. The CNA records have not reflected that extension; do not interpret their default unaffected status as proof that 10.1.22 is fixed. Other branches and deployments remain unverified, not automatically safe.

| CVE and score | Finding and prerequisites | Version / fix distinction |
| --- | --- | --- |
| [CVE-2026-137834](https://www.cve.org/CVERecord?id=CVE-2026-137834) — 9.3 Critical | Classic appointment resource attendee stored XSS; recipient interaction. | Standard range above; Classic client. |
| [CVE-2026-137835](https://www.cve.org/CVERecord?id=CVE-2026-137835) — 9.3 Critical | Stored XSS in the Attach Mail picker from an email display name; user interaction. | Standard range; Attach Mail Zimlet enabled. |
| [CVE-2026-137836](https://www.cve.org/CVERecord?id=CVE-2026-137836) — 9.3 Critical | XML attachment sanitizer decodes text into active markup; user interaction. | Standard range. |
| [CVE-2026-137837](https://www.cve.org/CVERecord?id=CVE-2026-137837) — 9.3 Critical | XML attachment stylesheet produces active HTML; user interaction. | Standard range. |
| [CVE-2026-137838](https://www.cve.org/CVERecord?id=CVE-2026-137838) — 8.7 High | Standard HTML conversation print stored XSS through message subject; authenticated attacker and user interaction. | Standard range; Standard HTML client. |
| [CVE-2026-137839](https://www.cve.org/CVERecord?id=CVE-2026-137839) — 8.7 High | Standard HTML message print stored XSS through nested share metadata; authenticated attacker and user interaction. | Standard range; Standard HTML client. |
| [CVE-2026-137840](https://www.cve.org/CVERecord?id=CVE-2026-137840) — 8.7 High | Stored XSS through imported document creator metadata in public REST preview; authenticated attacker and user interaction. | Standard range. |
| [CVE-2026-137841](https://www.cve.org/CVERecord?id=CVE-2026-137841) — 8.7 High | Stored XSS through shared contact image fields; authenticated attacker and user interaction. | Standard range; Classic client. |
| [CVE-2026-137843](https://www.cve.org/CVERecord?id=CVE-2026-137843) — 8.1 High | Legacy GrantPermission can grant persistent `loginAs` mailbox delegation; requires authority over the victim account and a local grantee. | Standard range. 10.1.20 fixes the original GrantRights path, **not** this bypass. |
| [CVE-2026-137844](https://www.cve.org/CVERecord?id=CVE-2026-137844) — 8.1 High | Public-share account selection can let an authenticated attacker create a victim app password and control two-factor settings. | Standard range; applicable two-factor and app-password features enabled. |
| [CVE-2026-137845](https://www.cve.org/CVERecord?id=CVE-2026-137845) — 8.1 High | A valid app-specific password can become a full web/SOAP session without a separate second factor through Host-derived authentication context. Direct access to port 7073 is not required. | Standard range; access to a valid app password is a prerequisite, not anonymous login. |
| [CVE-2026-137847](https://www.cve.org/CVERecord?id=CVE-2026-137847) — 7.5 High | Predictable shared recovery-code generator can permit password replacement; separate MFA can still prevent a fresh full session. | 10.1.0–10.1.20 with password recovery enabled; **fixed in 10.1.21** per Rapid7 and CNA. |
| [CVE-2026-137848](https://www.cve.org/CVERecord?id=CVE-2026-137848) — 8.8 High | Scoped delegated administrator can create a global administrator. | Standard range; Archiving and Discovery enabled. |
| [CVE-2026-137849](https://www.cve.org/CVERecord?id=CVE-2026-137849) — 8.1 High | Delegated administrator can read or modify global S3 configuration and credentials. | Standard range; applicable Network HSM and object-store licence features enabled. |
| [CVE-2026-137850](https://www.cve.org/CVERecord?id=CVE-2026-137850) — 7.8 High | Local `zimbra` user can gain ownership of a root file via a service-lifecycle symlink. | Standard range; researcher tested Ubuntu 22.04. |
| [CVE-2026-137851](https://www.cve.org/CVERecord?id=CVE-2026-137851) — 7.3 High | Local privilege escalation via a symlink followed during privileged permission repair. | Standard range; Ubuntu 22.04; requires later privileged maintenance. |
| [CVE-2026-137852](https://www.cve.org/CVERecord?id=CVE-2026-137852) — 7.3 High | Local privilege escalation via license-daemon package maintenance. | CNA 10.1.7–10.1.21; tracker 10.1.7–10.1.22 on Ubuntu 22.04; later privileged package maintenance required. |
| [CVE-2026-137853](https://www.cve.org/CVERecord?id=CVE-2026-137853) — 7.3 High | Local `zimbra` user can replace an OnlyOffice helper later run by root maintenance. | CNA 10.1.0–10.1.20; 10.1.21/10.1.22 normally make the tree root-owned, but extended `zmfixperms -e` can restore service ownership and reopen the path. No complete fix confirmed. Requires the affected OnlyOffice package and later privileged maintenance. |
| [CVE-2026-137854](https://www.cve.org/CVERecord?id=CVE-2026-137854) — 7.3 High | Local service account can influence root-consumed logrotate configuration during package maintenance. | Standard range; Ubuntu 22.04; later privileged package maintenance required. |
| [CVE-2026-137856](https://www.cve.org/CVERecord?id=CVE-2026-137856) — 7.5 High | Unauthenticated GraphQL mutation aliases can exhaust resources. | Standard range; GraphQL enabled. |
| [CVE-2026-137857](https://www.cve.org/CVERecord?id=CVE-2026-137857) — 7.5 High | Unauthenticated nested AutoDiscover XML causes quadratic processing and can exhaust shared mailboxd workers and CPU. | Standard range; public AutoDiscover route. |

The December 3 CNA records for [CVE-2026-137842](https://www.cve.org/CVERecord?id=CVE-2026-137842), [CVE-2026-137846](https://www.cve.org/CVERecord?id=CVE-2026-137846), and [CVE-2026-137855](https://www.cve.org/CVERecord?id=CVE-2026-137855) rate them Medium (4.7, 6.8 and 4.3 respectively); they are not included in the High/Critical table. Rapid7's Part 2 also covers earlier separate CVEs, including fixed and unfixed calendar and delegation issues; do not apply a fix for one to the others.

## Detection

1. Inventory each mailbox, proxy and feature node, installed package builds, OS, frontend routes, client variants, enabled Zimlets, recovery, app-password and two-factor settings, GraphQL, OnlyOffice, Archiving and HSM. Compare both the CNA scope and the researcher's newer package review. A version banner alone does not prove running packages or feature exposure.
2. Preserve and correlate proxy access and mailbox application logs. For AutoDiscover inspect repeated POSTs to `/Autodiscover/Autodiscover.xml`, CPU/worker saturation and concurrent SOAP/web timeouts; where already retained, inspect XML nesting and repeated `Request` elements offline. For GraphQL inspect request volume, application errors, worker/heap pressure and log growth; ordinary authentication failures are not conclusive. Default access logs do not contain alias counts. See [Rapid7's authentication investigation guide](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/detections/authentication.md).
3. Correlate unusual app-password creation or use, two-factor setting changes, recovery enrollment/reset bursts, logins, delegated-admin actions and newly created global administrators against approved activity. Review stored app passwords, Sieve forwarding and account ACLs. In particular, from an authorized administrative account, Rapid7 documents the read-only LDAP query `/opt/zimbra/bin/zmprov -l sa '(zimbraACE=*loginAs)'`; inspect each account's ACEs and resolve grantees against approved delegation. The ordinary Delegates UI can omit malicious grants. See [Rapid7's stored-state guide](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/detections/README.md).
4. Preserve suspicious original MIME messages, XML attachments and share metadata without opening them in a potentially vulnerable browser. Compare sender and claimed organizer or grantor, and examine markup in relevant fields. Audit local service-account activity, symlinks, package/maintenance events and root-consumed files using the researcher's [host guidance](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/detections/host.md); do not follow suspect links or run altered helpers.

Rapid7's [offline log and message tools](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/detections/README.md) accept exported files and do not connect to Zimbra; review them before use and protect output as sensitive evidence. Logs may omit Host headers, request bodies, XML encodings or actor identity; missing indicators, incomplete retention and a clean tool result cannot prove non-exploitation.

## Remediation

- Apply the latest supported Zimbra releases following [vendor installation instructions](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.0/patch_installation), including 10.1.22's separate NGINX security fixes. Apply 10.1.21 or a later supported release for CVE-2026-137847. Track each remaining CVE in the [researcher tracker](https://github.com/jburgess-r7/zimbra-vulnerability-tracker) and [vendor advisories](https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories); no complete fix is confirmed for the other table entries through 10.1.22, including the conditional 137853 ownership state. Consult Zimbra for affected branches and verified later fixes.
- While awaiting fixes, restrict public routes and administrative interfaces to necessary trusted access, disable unused GraphQL, Zimlets and other features where supported, and assess reverse-proxy request limits and XML structural controls for AutoDiscover and GraphQL-aware operation limits. Rate or body-size limits alone may not prevent algorithmic amplification. Validate normal synchronization and application behavior; mitigations are not equivalent to a patch.
- For the app-password boundary, assess a trusted proxy policy that rejects unexpected Host authorities or normalizes them to the correct service authority. Test all legitimate virtual hosts, ports and clients; blocking direct 7073 access alone is insufficient. Limit or revoke unnecessary app passwords and public shares after assessing operational impact. MFA alone does not prevent use of a stolen app password via the described path.
- Restrict local `zimbra` access and privileged maintenance. Before any root-run repair or package action on a suspected host, preserve evidence and involve incident responders; extended permission repair can reopen 137853 even on 10.1.21/10.1.22. Coordinate ownership corrections and safe recovery with Zimbra rather than executing an unverified recursive repair.
- Follow vendor sequencing, backup and restart instructions; verify every node and service after rollout. A rollback to an affected package can restore exposure, and patching does not remove existing malicious grants, passwords, rules or host persistence.

## Verification

Compare installed package versions and running services on every node with the vendor release and tracker; check actual feature configuration and proxy path rather than relying on a single web banner. Confirm supported service restart/redeployment and check installed OnlyOffice helper and parent-directory ownership against vendor guidance, especially after permission repair. Use benign authorized client login, mail delivery, SOAP and synchronization controls to verify availability and frontend policy; test mitigations in a staging environment. No production exploit, nested-XML exhaustion payload, privilege escalation or credential exchange is needed. Version and functional checks do not establish absence of compromise.

## Compromise response

Preserve relevant logs, message originals, account state and host evidence under incident-handling controls. Scope affected accounts and hosts; review `loginAs` ACEs, forwarding and Sieve rules, app passwords, MFA and recovery settings, sessions, administrative accounts, storage credentials and suspicious package or privileged maintenance activity. Revoke unauthorized grants and sessions, rotate affected credentials and secrets through approved procedures, restore trusted configuration and rebuild hosts if root compromise is suspected. Assess mailbox access and downstream password-reset or email-based trust impacts; preserve chain of custody and check for persistence after recovery. Password changes or session revocation alone do not remove LDAP delegation or forwarding rules.

## Sources

- [Rapid7 Part 2 disclosure and response guidance](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2/); [live technical index and per-CVE analyses](https://github.com/jburgess-r7/zimbra-vulnerability-tracker#vulnerability-index).
- [Rapid7 CNA CVE records](https://www.cve.org/) linked individually in the findings table; scores and affected ranges reflect those records as checked 2026-12-06.
- [Zimbra 10.1.22 release notes](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22); [recovery-code fix analysis](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-137847.md); [OnlyOffice ownership caveat](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-137853.md).
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.04.
