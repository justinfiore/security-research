# Mitel MiCollab: a conferencing request runs commands before login

**Last updated:** 2026-12-10 (America/New_York)

[Main MiCollab summary](../black-october-2026.md#mitel-micollab-a-conferencing-request-runs-commands-before-login) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-16 Mitel published [MISA-2026-0012](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012) for five flaws in the Audio, Web, and Video Conferencing (AWV) component of MiCollab. Mitel is the scoring party. Revision 2.0, dated 2026-11-24, names the five CVEs next to the internal IDs. The scores and the patch are unchanged. The CVE records, published 2026-11-19 by MITRE, repeat Mitel's scores.

This is separate from [MISA-2026-0015][misa-0015], revision 2.0 dated 2026-12-10. Mitel says distinct, unnamed vulnerabilities affecting **MiCollab** and **MiVoice Business Solution Virtual Instance (MiVB SVI)** are being actively exploited and rates the overall severity Critical. It does not assign CVEs, name the affected services, describe an attack method, or say that the activity uses any of the five MISA-2026-0012 CVEs. For supported products, its MiCollab scope is also **10.3 (10.3.0.18) and earlier**; MiVB SVI is affected through **R2.1.0.9**. Security updates for these separate issues are still in development. Until then, Mitel directs customers to the configuration hardening guidance and scripts in [KB000129466][kb-0015], which requires Mitel access; contact a Mitel Authorized Partner if access is unavailable. The hardening restricts access to affected services and is explicitly service-impacting for both MiCollab and MiVB SVI.

[CVE-2026-133323](https://www.cve.org/CVERecord?id=CVE-2026-133323) (MTLVULN-1864) is **CVSS 3.1 10.0 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:N/I:H/A:H`. Insufficient parameter sanitization lets an unauthenticated attacker run a blind command injection and execute commands in the context of the system. Mitel names integrity and availability. The vector assigns no confidentiality impact.

[CVE-2026-133303](https://www.cve.org/CVERecord?id=CVE-2026-133303) (MTLVULN-1862) is **CVSS 3.1 9.0 Critical**. The vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H`. An unauthenticated attacker who can use pre-staged malicious content performs an XML injection and executes commands. Mitel says exploiting the five together can significantly amplify their impact. It does not publish a chain.

Three more are Medium, all unauthenticated, all through 10.3 (10.3.0.18):

- [CVE-2026-133311](https://www.cve.org/CVERecord?id=CVE-2026-133311) (MTLVULN-1863) is 5.9. Knowing a system-generated identifier, or using pre-staged content, reads sensitive information. Mitel says it does not give unrestricted access to arbitrary files.
- [CVE-2026-133275](https://www.cve.org/CVERecord?id=CVE-2026-133275) (MTLVULN-1861) is 5.3. Insufficient file-type validation uploads an arbitrary file.
- [CVE-2026-133324](https://www.cve.org/CVERecord?id=CVE-2026-133324) (MTLVULN-1877) is 5.3. Improper handling of authentication bypasses the application's authentication controls.

For **MISA-2026-0012**, affected is MiCollab **10.3 (10.3.0.18) and earlier**, supported versions only. A host already on 10.3.0.18 is still affected by those five AWV flaws until the patch in [KB000129195](https://mitel.service-now.com/mitel?id=kb_article&sys_id=3e441c0d97285b10cd1b3a871153afc5) is applied, or the host is upgraded to a later release that includes the update. That knowledge-base article needs a Mitel login. Mitel's MISA-2026-0012 advisory and CERT Santé, on 2026-11-20, report no exploitation and no public proof of concept. Accenture APEX Labs, in a November 2026 report, says otherwise: one victim had web-shell activity before 23:00 UTC on November 15, the day before the advisory. The first command ran 12 minutes after the first request, root followed within 30 minutes, and the LDAP connector account reached a domain controller within 32 minutes. A second MiCollab server has held an HTTPS channel to the same address, 204.76.203.204, since November 9. Accenture has not shown which flaw that second server used. The shell path it names is `/pictures/*/shell.asp`. Local MiCollab logs were edited, so a clean log is not a clean server.

**CISA KEV:** Listed — all five added 2026-11-25. [CVE-2026-133323](https://www.cve.org/CVERecord?id=CVE-2026-133323), [CVE-2026-133303](https://www.cve.org/CVERecord?id=CVE-2026-133303), [CVE-2026-133275](https://www.cve.org/CVERecord?id=CVE-2026-133275), and [CVE-2026-133324](https://www.cve.org/CVERecord?id=CVE-2026-133324) are due 2026-11-28. [CVE-2026-133311](https://www.cve.org/CVERecord?id=CVE-2026-133311) is due 2026-12-09. The required action includes the vendor's mitigations and CISA's forensic triage. Ransomware use is Unknown for all five. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-11-16; time/TZ unknown** | MISA-2026-0012 revision 1.0. Internal IDs only. [Advisory][adv] |
| **CVE numbers on the advisory** | **2026-11-24; time/TZ unknown** | Revision 2.0. The five CVE IDs. Scores and the patch are unchanged. |
| CVE records | 2026-11-19; time/TZ unknown | MITRE. Scores match Mitel's table. |
| CERT Santé notice | 2026-11-20; time/TZ unknown | No exploitation and no public proof of concept. [CERT Santé][sante] |
| **Accenture report** | **2026-11; day not stated on the page** | Web shell before 23:00 UTC on 2026-11-15 at one victim. A second server called 204.76.203.204 from 2026-11-09. [Accenture][apex] |
| **CISA KEV** | **2026-11-25; time/TZ unknown** | All five added. Four are due 2026-11-28. CVE-2026-133311 is due 2026-12-09. Forensic triage is required. [KEV][kev] |
| **MISA-2026-0015 announcement** | **2026-12-02; time/TZ unknown** | Separate, unnamed MiCollab and MiVB SVI vulnerabilities are actively exploited. [Mitel][misa-0015] |
| **MISA-2026-0015 revision 2.0** | **2026-12-10; time/TZ unknown** | Adds MiCollab hardening-script compatibility for 10.2 SP1 FP2 and 9.8 SP3 FP2. Updates remain in development. [Mitel][misa-0015] |

## Detection

Keep the two advisories separate when recording exposure. For MISA-2026-0012, read the MiCollab version and whether the KB000129195 patch is installed. A build that reports 10.3.0.18 and has no record of that patch is inside the affected range. The version string alone does not show the patch. Record whether the AWV component is reachable from outside the network.

For MISA-2026-0015, identify MiCollab systems at 10.3.0.18 or earlier and MiVB SVI systems at R2.1.0.9 or earlier, then record whether they are accessible from untrusted networks. Obtain KB000129466 through Mitel or a Mitel Authorized Partner and record which hardening measures apply and whether they are deployed. The version alone and the KB000129195 patch do not show that the separate MISA-2026-0015 exposure is mitigated. Reading versions and configuration state changes no state.

## Remediation

**MISA-2026-0012 — five AWV CVEs**

1. Upgrade to **MiCollab 10.3 (10.3.0.18)** and apply the patch in **KB000129195**, or upgrade to a later release that includes the security update. The article needs a Mitel login; a partner can apply it.
2. Until that is done, restrict external access to the AWV component, as Mitel describes in the same article.

**MISA-2026-0015 — separate, actively exploited issues**

1. Treat KB000129466 hardening as a separate mitigation, not as the KB000129195 patch. Obtain its guidance from Mitel or a Mitel Authorized Partner; the source requires Mitel access.
2. For MiCollab, update to 10.3 and apply the applicable hardening scripts. Revision 2.0 also supports the MiCollab hardening script on 10.2 SP1 FP2 and 9.8 SP3 FP2. For MiVB SVI, update to the current version and apply the applicable hardening measures.
3. Plan and test the mitigation before deployment: Mitel warns that it restricts access to affected services and is service-impacting to MiCollab and MiVB SVI functionality. Prioritize systems accessible from untrusted networks.
4. Apply the security updates when Mitel releases them; they are still in development as of revision 2.0. Neither mitigation shows whether a command already ran.

## Verification

- The installed build is later than 10.3.0.18, or 10.3.0.18 has the KB000129195 patch recorded.
- For MISA-2026-0015, confirm the applicable KB000129466 hardening measures are deployed and that access to the affected services matches the approved design. A product version or KB000129195 patch alone is not verification for these separate issues.
- Test the expected MiCollab and MiVB SVI functions after hardening, because Mitel says it is service-impacting.
- Do not send a command-injection request.

## Compromise response

For MISA-2026-0012, Mitel and CERT Santé do not report exploitation. Accenture does, for one victim, before the advisory. A server whose AWV component was reachable on an unpatched build should be reviewed for a file under `pictures` named `shell.asp`, for commands nobody ran, and for the LDAP connector account signing in to a domain controller. Look in the proxy or gateway log, not only the MiCollab log. The addresses Accenture names are 204.76.203.204 from November 6 and 204.76.203.216 from November 12. The update does not remove a shell or a directory credential that was already taken. Rotate the LDAP connector password if the account authenticated somewhere it should not have.

MISA-2026-0015 independently confirms active exploitation, but Mitel does not publish technical details or indicators. Do not attribute the Accenture indicators or AWV evidence to the separate MISA-2026-0015 issues without supporting evidence. Escalate suspected compromise to Mitel Product Support and follow the organization’s incident-response process.

## Sources

- [MISA-2026-0012][adv] — Mitel, first issued 2026-11-16, revision 2.0 last updated 2026-11-24. Five AWV flaws. Scores 10.0, 9.0, 5.9, 5.3, and 5.3. Affected: 10.3 (10.3.0.18) and earlier. Revision 2.0 names CVE-2026-133275, CVE-2026-133303, CVE-2026-133311, CVE-2026-133323, and CVE-2026-133324.
- [MISA-2026-0015][misa-0015] — Mitel, first issued 2026-12-02, revision 2.0 last updated 2026-12-10. Separate, unnamed vulnerabilities affecting MiCollab and MiVB SVI are actively exploited; overall severity is Critical. Supported-product scope: MiCollab 10.3 (10.3.0.18) and earlier, and MiVB SVI R2.1.0.9 and earlier. Security updates are in development. Revision 2.0 adds MiCollab hardening-script compatibility for 10.2 SP1 FP2 and 9.8 SP3 FP2. Mitel says the KB000129466 hardening is service-impacting and directs people without access to contact a Mitel Authorized Partner.
- [KB000129466][kb-0015] — Mitel Security Knowledge Base, "MiCollab Security Update, MISA-2026-0015." Access requires Mitel credentials.
- [CVE-2026-133323](https://www.cve.org/CVERecord?id=CVE-2026-133323), [CVE-2026-133303](https://www.cve.org/CVERecord?id=CVE-2026-133303), [CVE-2026-133311](https://www.cve.org/CVERecord?id=CVE-2026-133311), [CVE-2026-133275](https://www.cve.org/CVERecord?id=CVE-2026-133275), [CVE-2026-133324](https://www.cve.org/CVERecord?id=CVE-2026-133324) — MITRE, published 2026-11-19. The scores match Mitel's table.
- [CERT Santé][sante] — 2026-11-20. No known exploitation and no public proof of concept.
- [Accenture APEX Labs][apex] — published November 2026, day not stated. Web shell before 23:00 UTC on 2026-11-15. Indicators 204.76.203.204 and 204.76.203.216, and `/pictures/*/shell.asp`.
- [CISA KEV JSON][kev] — catalog 2026.11.25, released 2026-11-25T19:48:12.4344Z, checked 2026-11-25. All five were added 2026-11-25. CVE-2026-133323, CVE-2026-133303, CVE-2026-133275, and CVE-2026-133324 are due 2026-11-28. CVE-2026-133311 is due 2026-12-09. Ransomware use Unknown.

[adv]: https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012
[misa-0015]: https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015
[kb-0015]: https://mitel.service-now.com/mitel?id=kb_article&sys_id=c05111a3c3389f5032e32c65e00131d9
[sante]: https://cyberveille.esante.gouv.fr/alertes/mitel-cve-2026-133323-2026-11-20
[apex]: https://accenture.github.io/cyber-intelligence/micollab-exploitation/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
