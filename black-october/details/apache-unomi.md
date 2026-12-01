# Apache Unomi: a GraphQL subscription needs no login

**Last updated:** 2026-12-01 (America/New_York)

[Main guide](../black-october-2026.md#apache-unomi-a-graphql-subscription-needs-no-login)

The Apache Software Foundation posted two Unomi advisories on 2026-11-29 at 08:04 UTC. Apache rates [CVE-2026-126628](https://www.cve.org/CVERecord?id=CVE-2026-126628) **Critical, CVSS 4.0 9.3**. The vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`. The weakness is missing authentication for a critical function. A GraphQL WebSocket upgrade could complete without authentication, so a client who can reach an enabled GraphQL endpoint opens subscriptions with no login. GraphQL is disabled by default, and an installation that does not enable it is outside this one.

The same post names [CVE-2026-126634](https://www.cve.org/CVERecord?id=CVE-2026-126634) as **Important, CVSS 4.0 8.8**. The vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:H/VA:N/SC:N/SI:N/SA:N`. The public context endpoint filters personalization contents before evaluating them, and in affected versions that filtered list was not written back onto the request. A rejected value could still be evaluated when another content variant was accepted. Apache says the expression allow-list still applies on a default installation, and that this is not unrestricted remote code execution.

Apache names the same fixes for both: **3.1.0** on the 3.x line and **4.0.0** on the 4.x line. The 3.1.0 tag is 2026-11-13 and the 4.0.0 tag is 2026-11-22, so both fixes shipped before the announcement. CVE-2026-126628 affects 2.0.0 before 3.1.0 and 4.0.0-rc1 before 4.0.0. CVE-2026-126634 starts one release earlier, at 1.5.2. Neither advisory reports exploitation. NVD has not scored either. The CVE records were published on 2026-11-30: CVE-2026-126628 at 10:58:02 UTC and CVE-2026-126634 at 10:58:21 UTC. Each carries the same score and the same affected ranges as the advisory.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01) for either. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| GraphQL fix committed | 2026-09-04 09:58:35 UTC | Commit `4d4d739` on master. The 3.0.x backport, `8a46581`, is 2026-09-30. [Commit](https://github.com/apache/unomi/commit/4d4d73922d08de2bf9433f8eea3414a5a414b1cb) |
| Filter fix committed | 2026-09-23 04:18:05 UTC | Commit `a51bf3c` on master. The 3.0.x backport, `12a7603`, is 2026-10-14. [Commit](https://github.com/apache/unomi/commit/a51bf3c9ebf4aea42e7dd39d0f5607cefd25d1bd) |
| **Fix released** | **2026-11-13 15:51:02 UTC** | Tag `unomi-root-3.1.0`. 4.0.0 is 2026-11-22 08:39:59 UTC. 3.1.1 is 2026-11-27. Both fixes are in 3.1.0. |
| **Public announcement** | **2026-11-29 08:04:38 UTC** | CVE-2026-126628 at 08:04:38 UTC, CVSS 4.0 9.3. CVE-2026-126634 at 08:04:59 UTC, CVSS 4.0 8.8. [Post][graphql] |
| CVE records published | 2026-11-30 10:58:02 UTC | CVE-2026-126628. CVE-2026-126634 is 10:58:21 UTC. Same scores and ranges. |
| **Last updated** | **2026-12-01 (America/New_York)** | The CVE records are published. The fixes are unchanged. |

## Detection

Read the running Unomi version. The distribution archive and the Karaf banner both print it.

| Line | CVE-2026-126628 | CVE-2026-126634 | Fixed |
|---|---|---|---|
| 1.x | Not in the named range | 1.5.2 and later | 3.1.0 or later |
| 2.x | 2.0.0 and later | 2.0.0 and later | 3.1.0 or later |
| 3.x | Before 3.1.0 | Before 3.1.0 | 3.1.0 or later |
| 4.x | 4.0.0-rc1 | 4.0.0-rc1 | 4.0.0 or later |

A 1.x release before 1.5.2 is outside both ranges Apache names. CVE-2026-126628 applies only where GraphQL is enabled, and Apache says it is disabled by default. An installation that does not enable GraphQL is still inside CVE-2026-126634. A version you cannot read is unknown, not safe. Reading the version changes no state.

## Remediation

1. Upgrade the line you run and restart. 1.x, 2.x, and 3.x go to **3.1.0 or later**. 4.x goes to **4.0.0 or later**. The [downloads page](https://unomi.apache.org/download.html) is the vendor's distribution.
2. An installation that enables GraphQL and cannot move yet should turn GraphQL off. That removes CVE-2026-126628 and leaves CVE-2026-126634.

Apache names no other workaround.

## Verification

- The running build reports 3.1.0 or later, or 4.0.0 or later.
- Do not open a GraphQL subscription without credentials to test it.

## Compromise response

Neither advisory reports exploitation. The upgrade does not show whether a subscription was opened before the restart, or whether a rejected personalization value was evaluated. A GraphQL subscription from a client that never logged in is the place to look on an installation that had GraphQL enabled.

## Sources

- [CVE-2026-126628 advisory](https://unomi.apache.org/security/cve-2026-126628.txt) — Apache, posted 2026-11-29 08:04:38 UTC. CVSS 4.0 9.3. Affected 2.0.0 before 3.1.0 and 4.0.0-rc1 before 4.0.0, and only when GraphQL is enabled. GraphQL is disabled by default. Fixed in 3.1.0 and 4.0.0. [Mailing list][graphql].
- [CVE-2026-126634 advisory](https://unomi.apache.org/security/cve-2026-126634.txt) — Apache, posted 2026-11-29 08:04:59 UTC. CVSS 4.0 8.8. Affected 1.5.2 before 3.1.0 and 4.0.0-rc1 before 4.0.0. The expression allow-list still applies on a default installation. Not unrestricted remote code execution. [Mailing list][filter].
- [unomi-root-3.1.0](https://github.com/apache/unomi/releases/tag/unomi-root-3.1.0) — tagged 2026-11-13 15:51:02 UTC. [4.0.0](https://github.com/apache/unomi/releases/tag/unomi-root-4.0.0) is 2026-11-22 08:39:59 UTC. Both fixes are ancestors of both tags.
- [CVE-2026-126628 record](https://www.cve.org/CVERecord?id=CVE-2026-126628) — published 2026-11-30 10:58:02 UTC. CVSS 4.0 9.3. Affected 2.0.0 before 3.1.0 and 4.0.0-rc1 before 4.0.0. [CVE-2026-126634](https://www.cve.org/CVERecord?id=CVE-2026-126634) is 10:58:21 UTC, CVSS 4.0 8.8, affected from 1.5.2.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, checked 2026-12-01. Neither CVE is listed.

[graphql]: https://www.openwall.com/lists/oss-security/2026/11/29/1
[filter]: https://www.openwall.com/lists/oss-security/2026/11/29/2
