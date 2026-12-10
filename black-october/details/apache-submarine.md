# Apache Submarine: API authorization rules can be bypassed

**Last updated:** 2026-12-07 (America/New_York)

[Main Submarine summary](../black-october-2026.md#apache-submarine-api-authorization-rules-can-be-bypassed) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-129817](https://www.cve.org/CVERecord?id=CVE-2026-129817) is an improper authentication flaw in Apache Submarine: Apache says API authorization rules can be bypassed. **All versions** are affected. Apache rates it **Critical** without a numeric score in its CNA record. CISA-ADP separately rates it **CVSS 3.1 9.8 Critical**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. That vector scores confidentiality, integrity and availability impact as High; Apache's advisory does not describe specific operations, exploit details, or a particular endpoint.

Submarine is a retired machine-learning platform. Apache says it does not plan a fixed release and recommends finding an alternative or restricting instance access to trusted users. Restriction is a mitigation, not a patch. The advisory does not establish what access or other conditions are required for a bypass beyond the API authorization issue.

**CISA KEV:** [CVE-2026-129817](https://www.cve.org/CVERecord?id=CVE-2026-129817) is not listed (catalog 2026.12.04, checked 2026-12-07). Apache's advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Project retired | 2024-05; exact day not established here | The Attic says the move was completed in 2024-07. [Apache Attic][attic] |
| Private discovery/report | Unknown | Apache credits Gjoko Krstic; no discovery or report date is given. [Advisory][advisory] |
| **Public announcement** | **2026-11-27 13:32:52 UTC** | Apache rates the issue Critical, affects all versions and plans no fix. [Advisory][advisory] |
| CVE record published | 2026-11-27 14:46:58 UTC | Apache CNA; marked unsupported when assigned. [CVE JSON][cve] |
| Patch availability | No fixed release planned as of the advisory | Apache recommends an alternative or restricting instance access to trusted users. [Advisory][advisory] |

## Detection

1. Inventory deployed Submarine instances in asset records, deployment configurations and container images; the CNA record also identifies the Maven artifact `org.apache.submarine:server-core`. Check what is actually running, not just a source dependency. All versions named by Apache are affected; an unknown version is not evidence of safety.
2. Determine who can reach each instance and its API, including internal users and any externally reachable paths. Review access controls outside the instance; the advisory does not identify a particular vulnerable endpoint or supply a test.
3. Review available API and access logs for unexpected access or operations. Apache supplies no indicators of compromise or distinctive log signature. Log gaps or no suspicious entries do not prove absence of exploitation.

## Remediation

1. Replace Submarine with an appropriate maintained alternative and decommission the retired instance when migration is complete. Apache plans no fixed version, so upgrading within Submarine is not a vendor-provided fix.
2. If it must remain in use, restrict access to the instance to trusted users, as Apache recommends. Enforce that restriction outside the affected application, and treat it as a temporary risk reduction, not a fix for the authorization flaw.
3. Before removal, preserve needed configuration and data and plan the migration. Do not restore an exposed Submarine instance as a rollback without reinstating the access restriction. Neither restriction nor migration establishes whether the API was previously abused.

## Verification

- Confirm the retired deployment is decommissioned, or verify the external access restriction covers every running instance and API access path using authorized, benign checks.
- Verify required workflows on the replacement with ordinary inputs. Do not attempt an authentication bypass against production.

## Compromise response

If untrusted users could reach an affected instance, preserve available access and application logs and investigate unexpected operations and access. Assess potentially exposed data and credentials in the specific deployment, contain suspicious activity, and rotate credentials where warranted. The advisory gives no exploit signature; lack of matching evidence does not establish that compromise did not occur.

## Sources

- [Apache advisory][advisory] — Arnout Engelen, 2026-11-27 13:32:52 UTC. Critical; all versions affected; no fix planned; alternative or trusted-user restriction recommended. Credits Gjoko Krstic.
- [Apache CNA and CISA-ADP CVE record][cve] — CNA identifies CWE-287, the affected Maven artifact and textual Critical rating. CISA-ADP supplies CVSS 3.1 9.8 and, on 2026-12-03, an SSVC assessment of exploitation `none`; this is not proof that exploitation has not occurred.
- [Apache Attic: Submarine][attic] — project retired in May 2024, move completed in July 2024.
- [CISA KEV JSON][kev] — catalog 2026.12.04, released 2026-12-04T18:49:17.5459Z, checked 2026-12-07; CVE-2026-129817 not listed.

[advisory]: https://www.openwall.com/lists/oss-security/2026/11/27/9
[cve]: https://cveawg.mitre.org/api/cve/CVE-2026-129817
[attic]: https://attic.apache.org/projects/submarine.html
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
