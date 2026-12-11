# ZITADEL: a login with no factor still gets a token

**Last updated:** 2026-12-11 (America/New_York)

[Main ZITADEL summary](../black-october-2026.md#zitadel-a-login-with-no-factor-still-gets-a-token) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-13 ZITADEL published [GHSA-3gwf-ph53-v73c](https://github.com/zitadel/zitadel/security/advisories/GHSA-3gwf-ph53-v73c). The project rates it **CVSS 3.1 7.4 High**. The vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`. VulnCheck later published [CVE-2026-140412](https://www.cve.org/CVERecord?id=CVE-2026-140412) and rates the same flaw **CVSS 4.0 9.1 Critical**. The project's own score is the one this guide uses for the floor. The GitHub advisory names no CVE. The record was published 2026-12-01. NVD has not scored it.

ZITADEL completed an OIDC or SAML login request without checking that the session had actually authenticated. Through the hosted Login V2, a caller who knows a user's login name finishes the request with a session on which no factor was verified, when that user has two or more linked identity providers, or when the organization turns local authentication off and offers two or more. The same gap is reachable directly: the completion endpoints trusted an `x-zitadel-login-client` header that any signed-in user of the instance can set. The project says that reaches tokens or a SAML response for the victim at any application of that instance. **4.0.0 through 4.20.2** are affected, including release candidates. **4.20.3** fixes it. ZITADEL v2 and v3 are outside the range the advisory names. Only a deployment that authenticates users through ZITADEL is affected.

The record's CVSS 4.0 score of 9.1 is VulnCheck's, not the project's. The two scores disagree, and both stay visible.

On 2026-12-01, ZITADEL released [4.20.8][release-4-20-8]. It is the recommended minimum for this guide: it includes the earlier login-completion fix and the three security issues below. The release also tightens existing checks; see [Remediation](#remediation) before upgrading.

- **Login V2 MFA bypass ([GHSA-qqv8-37gw-ww2q][ghsa-mfa], High):** An attacker with a user's first factor could add a passkey or another authenticator while the user still had an enrolled second factor that had not been verified. The new passkey could then satisfy MFA. This affects hosted Login V2 OIDC or SAML logins in **4.0.0 through 4.20.4**, including release candidates; Login V1 is not affected. **4.20.5** fixes it, and 4.20.8 includes that fix. Force MFA and disallowing passkeys did not mitigate the unpatched flaw.
- **Project-role escalation ([GHSA-qx3g-qf45-rmvq][ghsa-project], Critical):** A user who could create a project through Management API V1 could name `IAM_OWNER` or `SYSTEM_OWNER` as an initial project-administrator role, then receive instance-wide Admin API or System API authority. This affects **4.2.0 through 4.20.7** where Management API V1 and the Admin API or System API are exposed. **4.20.8** fixes it.
- **Duplicate-user-ID escalation ([GHSA-68mv-8rxc-2rrr][ghsa-user-id], Critical):** A user manager could create a service user with the ID of a user in another organization, then issue credentials or add an identity-provider link that authenticated as that user. This affects self-chosen service-user IDs through the Management API or User API v2 in **4.15.2 through 4.20.7**. **4.20.8** fixes it. Human-user creation is not the route described by the advisory.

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
| MFA-bypass advisory | 2026-11-18 20:48 UTC | GHSA-qqv8-37gw-ww2q. Fixed in 4.20.5. [Advisory][ghsa-mfa] |
| CVE record | 2026-12-01; time unknown | VulnCheck is the CNA. CVSS 4.0 9.1. The GitHub advisory names no CVE. |
| **4.20.8 release and two escalation advisories** | **2026-12-01 09:54 UTC** | GHSA-qx3g-qf45-rmvq and GHSA-68mv-8rxc-2rrr are fixed in 4.20.8. [Release][release-4-20-8] · [project-role advisory][ghsa-project] · [user-ID advisory][ghsa-user-id] |

## Detection

Reading the version changes no state. A version you cannot read is unknown, not safe.

- **4.0.0 through 4.20.2** that authenticate users through OIDC or SAML have the no-factor login issue. A deployment that does not use ZITADEL for login is outside that issue.
- **4.0.0 through 4.20.4** using hosted Login V2 have the MFA-bypass issue when a user already has a second factor. Review recently added passkeys, second factors, and identity-provider links.
- **4.2.0 through 4.20.7** that expose Management API V1 with the Admin API or System API have the project-role escalation issue. Identify users who could create projects, and review project and project-grant memberships that used non-`PROJECT_*` roles.
- **4.15.2 through 4.20.7** that expose the Management API or User API v2 have the duplicate-user-ID issue. Run the advisory's [read-only duplicate-ID query][ghsa-user-id] and investigate an ID with two or more creations that remain after neither the user nor its organization was removed.

## Remediation

1. Upgrade to **4.20.8 or later**. It covers the original no-factor login issue, the Login V2 MFA bypass, and both December 1 escalations.
2. A custom login client that sent `x-zitadel-login-client` while running as a user without the `session.link` permission gets "permission denied" after the original fix. Grant it the `IAM_LOGIN_CLIENT` role, which is the role the hosted login already uses.
3. Account for the 4.20.8 security-check changes:
   - `RequestPasswordReset` with `return_code` now requires `user.write` on the user. Login V2 and custom login UIs using an `IAM_LOGIN_CLIENT` are not affected; an application that sends its own reset email must call it with a service user that has `user.write`.
   - A self-hosted Login V2 external-identity-provider flow now requires its success and failure URLs to use the request's public host, which must be an instance or trusted domain. Add a non-instance login domain as trusted, and have the proxy forward `x-zitadel-public-host` unchanged.
   - SAML attribute queries now return `Unimplemented`; SAML single sign-on is unaffected because attributes remain in the assertion.
   - Initial project administrators now accept only `PROJECT_*` roles. Non-project roles on project and project-grant memberships, including pre-upgrade memberships, are ignored when permissions are resolved.
   - Creating a self-chosen user ID now fails if any user on the instance already uses it. While an ID remains duplicated, issuing a personal access token, key, or client secret, and adding an identity-provider link through User API v2, fail until it is cleaned up.
4. There is no configuration that closes the original no-factor, MFA-bypass, or duplicate-ID gaps on an unpatched version. A reverse proxy that strips `x-zitadel-login-client` covers only the direct original path, and only where the login UI does not rely on that header. Limit `ORG_PROJECT_CREATOR`, organization-owner, and user-management privileges to trusted users as partial protection for the two escalation issues.

## Verification

- The instance reports 4.20.8 or later.
- Custom password-reset callers, self-hosted Login V2 identity-provider domains and proxies, and SAML attribute-query consumers have been checked for the documented 4.20.8 behavior changes.
- Existing project or project-grant memberships with a non-`PROJECT_*` role no longer resolve that role, and known duplicate IDs are cleaned up before new credentials or links are needed.
- Do not try to finish a login with an unverified session, enroll an authenticator without the enrolled second factor, or create a duplicate ID to test the fixes.

## Compromise response

The advisories do not report exploitation. The upgrade does not show whether a token was already issued. Review sign-ins for sessions that have no verified factor; remove recently added authenticators or identity-provider links that users do not recognize; and revoke tokens you cannot account for.

For each duplicate user ID, review its memberships, user grants, keys, personal access tokens, client secrets, and linked identity providers. Delete the affected user ID, recreate the legitimate user with a new ID and its required roles, and review the affected organizations' audit logs when an untrusted actor created the duplicate. Do not reuse the old ID while any other organization that created it still exists. Also review project and project-grant memberships that may have carried instance or system roles before 4.20.8.

## Sources

- [GHSA-3gwf-ph53-v73c][ghsa] — published 2026-11-13T14:28:45Z. ZITADEL rates it CVSS 3.1 7.4. 4.0.0 through 4.20.2, fixed in 4.20.3. The advisory names no CVE.
- [GHSA-qqv8-37gw-ww2q][ghsa-mfa] — published 2026-11-18T20:48:24Z. High. 4.0.0 through 4.20.4, including release candidates, fixed in 4.20.5.
- [GHSA-qx3g-qf45-rmvq][ghsa-project] — published 2026-12-01T10:20:28Z. Critical. 4.2.0 through 4.20.7, fixed in 4.20.8.
- [GHSA-68mv-8rxc-2rrr][ghsa-user-id] — published 2026-12-01T10:22:44Z. Critical. 4.15.2 through 4.20.7, fixed in 4.20.8; includes investigation and cleanup instructions.
- [ZITADEL v4.20.8][release-4-20-8] — published 2026-12-01T09:54:26Z. Documents the tightened password-reset, self-hosted Login V2 identity-provider, and SAML attribute-query checks.
- [CVE-2026-140412](https://www.cve.org/CVERecord?id=CVE-2026-140412) — published 2026-12-01. VulnCheck is the CNA. CVSS 4.0 9.1 and CVSS 3.1 7.4. CWE-287.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Not listed.

[ghsa]: https://github.com/zitadel/zitadel/security/advisories/GHSA-3gwf-ph53-v73c
[ghsa-mfa]: https://github.com/zitadel/zitadel/security/advisories/GHSA-qqv8-37gw-ww2q
[ghsa-project]: https://github.com/zitadel/zitadel/security/advisories/GHSA-qx3g-qf45-rmvq
[ghsa-user-id]: https://github.com/zitadel/zitadel/security/advisories/GHSA-68mv-8rxc-2rrr
[release-4-20-8]: https://github.com/zitadel/zitadel/releases/tag/v4.20.8
