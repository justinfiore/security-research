# Tinyauth: a forwarded URL skips the login

**Last updated:** 2026-11-30 (America/New_York)

[Main Tinyauth summary](../black-october-2026.md#tinyauth-a-forwarded-url-skips-the-login) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-09-07 steveiliop56 published [GHSA-vx8c-f5hh-c8pf](https://github.com/tinyauthapp/tinyauth/security/advisories/GHSA-vx8c-f5hh-c8pf). GitHub, the CNA, rates [CVE-2026-137182](https://www.cve.org/CVERecord?id=CVE-2026-137182) **CVSS 3.1 9.1 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N`. The CVE record was published on 2026-11-30. MOHITSINGHPAPOLA is credited as the reporter. The advisory does not report exploitation.

Tinyauth sits in front of other applications and answers Nginx's forward-auth request at `/api/auth/nginx`. That endpoint used the `X-Original-URL` header the client sent when it decided which application's rules to apply. A request with no login can name another application's public path and be let through. A signed-in user who is allowed into one application can name that application and reach one they are not allowed into. The advisory says this applies to Nginx and Nginx Proxy Manager configurations that do not overwrite or remove the header. A configuration that never sends `X-Original-URL`, and instead uses `X-Forwarded-Host`, `X-Forwarded-Proto`, and `X-Forwarded-Uri`, is outside the path the advisory describes.

The CVE record says Tinyauth is affected from **5.0.5 until 5.2.0**, and fixed in **5.2.0**. The GitHub advisory's package range is written as a Go pseudo-version and does not match that. Use the release versions in the CVE record and on the advisory's patched-versions line. **5.2.0** was tagged on 2026-09-07.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-30). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Fix committed | 2026-08-25; time unknown | Commit `847d832`. The endpoint no longer trusts the client header. [Commit](https://github.com/tinyauthapp/tinyauth/commit/847d8325c70b64775fdeaf61343c75fdac855009) |
| **Fix released** | **2026-09-07 17:15:01 UTC** | Tag v5.2.0. The release notes do not name this advisory. [Release](https://github.com/tinyauthapp/tinyauth/releases/tag/v5.2.0) |
| Advisory published | 2026-09-07; time/TZ unknown | GHSA-vx8c-f5hh-c8pf. Critical, CVSS 3.1 9.1. [Advisory][ghsa] |
| **Public announcement** | **2026-11-30 17:59:40 UTC** | GitHub published the CVE record. [CVE-2026-137182](https://www.cve.org/CVERecord?id=CVE-2026-137182) |

## Detection

Read the Tinyauth version. **5.2.0 and later** is outside the range the record names. **5.0.5 through 5.1.3** is inside it. A deployment that does not use `/api/auth/nginx`, or whose Nginx configuration already clears `X-Original-URL`, is outside the path the advisory describes. Reading the version changes no state.

A container image tag is not the running binary. Check the version the process reports, not only the tag in the compose file.

## Remediation

1. Upgrade to **Tinyauth 5.2.0 or later** and restart the process.
2. Until that version is running, the advisory says to clear the client header in the Nginx location that forwards the authorization request:

   ```nginx
   proxy_set_header X-Original-URL "";
   ```

   Keep supplying `X-Forwarded-Host`, `X-Forwarded-Proto`, and `X-Forwarded-Uri`. The advisory says this stopgap does not fit a configuration that needs a proxy-generated `X-Original-URL`.

## Verification

- The running Tinyauth is **5.2.0 or later**.
- Do not send a crafted `X-Original-URL` to test it.

## Compromise response

The advisory does not report exploitation. The upgrade does not show whether a request already reached an application it should not have. Review access logs on the applications Tinyauth protects for requests that arrived without a login the application expected.

## Sources

- [GHSA-vx8c-f5hh-c8pf][ghsa] — published 2026-09-07 by steveiliop56. Critical, CVSS 3.1 9.1. Affected from 5.0.5 through 5.1.3. Patched in 5.2.0. Reporter MOHITSINGHPAPOLA. The advisory's Go module range does not match these release versions.
- [CVE-2026-137182](https://www.cve.org/CVERecord?id=CVE-2026-137182) — published 2026-11-30 17:59:40 UTC. GitHub is the CNA. CVSS 3.1 9.1, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N`. Affected from 5.0.5 until 5.2.0.
- [Tinyauth 5.2.0 release](https://github.com/tinyauthapp/tinyauth/releases/tag/v5.2.0) — tagged 2026-09-07 17:15:01 UTC. The notes do not name the advisory.
- [Fix commit `847d832`](https://github.com/tinyauthapp/tinyauth/commit/847d8325c70b64775fdeaf61343c75fdac855009) — linked from the CVE record.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.27, released 2026-11-27T18:03:12.5733Z, checked 2026-11-30. Not listed.

[ghsa]: https://github.com/tinyauthapp/tinyauth/security/advisories/GHSA-vx8c-f5hh-c8pf
