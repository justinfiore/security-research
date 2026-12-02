# ABB Ability Edgenius: a request reaches an internal API with no login

**Last updated:** 2026-12-02 (America/New_York)

[Main ABB Ability Edgenius summary](../black-october-2026.md#abb-ability-edgenius-a-request-reaches-an-internal-api-with-no-login) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 ABB published [7PAA025545](https://library.e.abb.com/public/f459ee4aee63443a82296ebd04ad2af2/7PAA025545_en_A_Vulnerabilities%20in%20ABB%20Ability%20Edgenius%20and%20APM%20Predict.pdf), revision A. ABB, the CNA, rates [CVE-2026-18377](https://www.cve.org/CVERecord?id=CVE-2026-18377) **CVSS 3.1 9.8 Critical** and **CVSS 4.0 9.3 Critical**. The 3.1 vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:H/VA:H/SC:H/SI:H/SA:H`. The record was published 2026-12-01. NVD has not scored it.

A crafted request reaches an internal API of the Edgenius application platform without logging in. ABB says that lets the caller act as a user of an application deployed on the node, read or write data, and affect availability. **Edgenius Gateway and Edgenius Server through 3.2.4.1** are affected, and the component the advisory ties to this one is **Principal Manager**. **3.2.5.0** fixes it. ABB found it in its own penetration testing and says it had received no report of exploitation when the advisory was issued.

The same advisory covers three more, and each one needs a login plus a role:

- [CVE-2026-16010](https://www.cve.org/CVERecord?id=CVE-2026-16010) is CVSS 3.1 **8.0** and CVSS 4.0 **9.4**. A stored asset containing script is served to other users of the Dashboard. Edgenius Dashboard and APM Predict Dashboard.
- [CVE-2026-16011](https://www.cve.org/CVERecord?id=CVE-2026-16011) is 8.0 and **8.9**. A user-configured data source receives authentication information. The same two dashboards.
- [CVE-2026-16012](https://www.cve.org/CVERecord?id=CVE-2026-16012) is **7.1** and **8.4**. A request changes backend behavior, and ABB says that can modify or delete assets. Streaming Calculation Engine and Structuring Tool.

**APM Predict through 25.2.1** is affected by the two dashboard flaws, and **26.1** fixes them. A deployment that does not run the named component has no path for that flaw.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02) for any of the four. ABB says it had received no report of exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement and fix** | **2026-12-01; time/TZ unknown** | 7PAA025545, revision A. CVE-2026-18377 is 9.8 and 9.3. [Advisory][abb] |
| CVE records | 2026-12-01; time unknown | ABB is the CNA. |

## Detection

The product is Edgenius Gateway or Edgenius Server at **3.2.4.1 or earlier**, or APM Predict at **25.2.1 or earlier**. Reading the version changes no state. A version you cannot read is unknown, not safe. A deployment that does not run Principal Manager is outside the path for CVE-2026-18377. The dashboard flaws need Dashboard or APM Predict Dashboard, and CVE-2026-16012 needs Streaming Calculation Engine or Structuring Tool.

## Remediation

1. Update Edgenius Gateway and Edgenius Server to **3.2.5.0**. That release includes the updated Dashboard, Streaming Calculation Engine, Structuring Tool, and Principal Manager.
2. Update APM Predict to **26.1**.
3. Until the update, review the roles granted through Principal Manager. ABB says the roles that reach CVE-2026-16010 and CVE-2026-16011 are Dashboard Seeder, APM Dashboard Seeder, and any custom role with `object_model_create`, `object_model_write`, and `type_definition_create`. Restrict Type Registry and information-model configuration to the engineering users who need it. That narrows the three authenticated flaws. It does not close the unauthenticated path.
4. Keep the node off the public internet, behind a firewall.

## Verification

- The node reports 3.2.5.0 or later, and APM Predict reports 26.1 or later.
- Do not send a crafted request to test the bypass.

## Compromise response

ABB says it had received no report of exploitation. The update does not show whether the internal API was already reached. Review accounts and changes on applications deployed on the node that you cannot account for.

## Sources

- [7PAA025545][abb] — revision A, dated 2026-12-01. Edgenius Gateway and Server through 3.2.4.1, fixed in 3.2.5.0. APM Predict through 25.2.1, fixed in 26.1. CVE-2026-18377 is CVSS 3.1 9.8 and CVSS 4.0 9.3. ABB found the four flaws internally and reports no exploitation.
- [CVE-2026-18377](https://www.cve.org/CVERecord?id=CVE-2026-18377) — published 2026-12-01. ABB is the CNA. CWE-288. An unauthenticated request reaches an internal API.
- [CVE-2026-16010](https://www.cve.org/CVERecord?id=CVE-2026-16010), [CVE-2026-16011](https://www.cve.org/CVERecord?id=CVE-2026-16011), [CVE-2026-16012](https://www.cve.org/CVERecord?id=CVE-2026-16012) — the three authenticated flaws, on the dashboards and the calculation and structuring tools.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. None of the four is listed.

[abb]: https://library.e.abb.com/public/f459ee4aee63443a82296ebd04ad2af2/7PAA025545_en_A_Vulnerabilities%20in%20ABB%20Ability%20Edgenius%20and%20APM%20Predict.pdf
