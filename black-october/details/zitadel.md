# ZITADEL: a login with no factor still gets a token

**Last updated:** 2026-12-02 (America/New_York)

[Main ZITADEL summary](../black-october-2026.md#zitadel-a-login-with-no-factor-still-gets-a-token) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-13 ZITADEL published [GHSA-3gwf-ph53-v73c](https://github.com/zitadel/zitadel/security/advisories/GHSA-3gwf-ph53-v73c). The project rates it **CVSS 3.1 7.4 High**. The vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`. VulnCheck later published [CVE-2026-140412](https://www.cve.org/CVERecord?id=CVE-2026-140412) and rates the same flaw **CVSS 4.0 9.1 Critical**. The project's own score is the one this guide uses for the floor. The GitHub advisory names no CVE. The record was published 2026-12-01. NVD has not scored it.

ZITADEL completed an OIDC or SAML login request without checking that the session had actually authenticated. Through the hosted Login V2, a caller who knows a user's login name finishes the request with a session on which no factor was verified, when that user has two or more linked identity providers, or when the organization turns local authentication off and offers two or more. The same gap is reachable directly: the completion endpoints trusted an `x-zitadel-login-client` header that any signed-in user of the instance can set. The project says that reaches tokens or a SAML response for the victim at any application of that instance. **4.0.0 through 4.20.2** are affected, including release candidates. **4.20.3** fixes it. ZITADEL v2 and v3 are outside the range the advisory names. Only a deployment that authenticates users through ZITADEL is affected.

The record's CVSS 4.0 score of 9.1 is VulnCheck's, not the project's. The two scores disagree, and both stay visible.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02). The advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement and fix** | **2026-11-13 14:28 UTC** | GHSA-3gwf-ph53-v73c. CVSS 3.1 7.4. Fixed in 4.20.3. [Advisory][ghsa] |
| CVE record | 2026-12-01; time unknown | VulnCheck is the CNA. CVSS 4.0 9.1. The GitHub advisory names no CVE. |

## Detection

The instance runs ZITADEL **4.0.0 through 4.20.2** and authenticates users through OIDC or SAML. Reading the version changes no state. A version you cannot read is unknown, not safe. A deployment that does not use ZITADEL for login is outside it.

## Remediation

1. Upgrade to **4.20.3 or later**.
2. A custom login client that sent `x-zitadel-login-client` while running as a user without the `session.link` permission gets "permission denied" after the upgrade. Grant it the `IAM_LOGIN_CLIENT` role, which is the role the hosted login already uses.
3. There is no configuration that closes the gap on an unpatched version. A reverse proxy that strips `x-zitadel-login-client` covers only the direct path, and only where the login UI does not rely on that header. The hosted Login V2 path stays.

## Verification

- The instance reports 4.20.3 or later.
- Do not try to finish a login with an unverified session to test it.

## Compromise response

The advisory does not report exploitation. The upgrade does not show whether a token was already issued. Review sign-ins for sessions that have no verified factor, and revoke a token you cannot account for.

## Sources

- [GHSA-3gwf-ph53-v73c][ghsa] — published 2026-11-13T14:28:45Z. ZITADEL rates it CVSS 3.1 7.4. 4.0.0 through 4.20.2, fixed in 4.20.3. The advisory names no CVE.
- [CVE-2026-140412](https://www.cve.org/CVERecord?id=CVE-2026-140412) — published 2026-12-01. VulnCheck is the CNA. CVSS 4.0 9.1 and CVSS 3.1 7.4. CWE-287.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Not listed.

[ghsa]: https://github.com/zitadel/zitadel/security/advisories/GHSA-3gwf-ph53-v73c
