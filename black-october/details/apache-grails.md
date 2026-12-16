# Apache Grails Spring Security REST: encrypted JWTs authenticate without a signature

**Last updated:** 2026-12-16 (America/New_York)

[Main guide](../black-october-2026.md#apache-grails-spring-security-rest-encrypted-jwts-authenticate-without-a-signature)

[CVE-2026-129701](https://www.cve.org/CVERecord?id=CVE-2026-129701) is an encrypted-JWT signature-verification flaw in `org.apache.grails:grails-spring-security-rest`. Apache rates it Important; the CISA ADP rates it **CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). When `grails.plugin.springsecurity.rest.token.storage.jwt.useEncryptedJwt` is enabled, an unauthenticated attacker with the application's RSA public key can encrypt a JWT for that key and authenticate as any user because the plugin accepted it without a signature. The plugin also deserializes the token's `principal` claim, which can permit code execution if a usable class is on the application's classpath. Applications using the default signed JWTs are not affected.

The affected ASF artifact is 7.0.0-M4 through 7.0.17, 7.1.0 through 7.1.7, 7.2.0 through 7.2.4, and 8.0.0-M1 through 8.0.0. The older `org.grails.plugins:spring-security-rest` artifact from 1.5.0.M3 through 7.0.0-M3 is also affected, but Apache says it will receive no fix.

**CISA KEV:** Not listed (catalog 2026.12.09, checked 2026-12-16). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery | Unknown | Apache credits buiih (GitHub: buihuyyy), but the notice does not give a report date. |
| **Public announcement and fixes** | **2026-12-15 08:38:04 UTC** | Apache announced the flaw and the fixed releases: 7.0.18, 7.1.8, 7.2.5, and 8.0.1. [Apache advisory][apache] · [Openwall copy][openwall] |
| **CVE published** | **2026-12-15 11:11:11 UTC** | Apache CNA record published. [CVE record][cve-json] |
| CISA ADP enrichment | 2026-12-15 18:11:53 UTC | CISA ADP added the CVSS 3.1 9.8 Critical score and SSVC enrichment; Apache's own severity is Important. [CVE record][cve-json] |
| **Last updated** | **2026-12-16 (America/New_York)** | Added the Apache notice, CVE record, fixed branches, and KEV status. |

## Detection

1. Inventory the deployed dependency and every shaded or bundled copy, not only a build file. This applies to the ASF coordinate `org.apache.grails:grails-spring-security-rest`; its affected and fixed floors are:

   | Release line | Affected versions | Fixed version |
   |---|---|---|
   | 7.0 | 7.0.0-M4 through 7.0.17 | 7.0.18 |
   | 7.1 | 7.1.0 through 7.1.7 | 7.1.8 |
   | 7.2 | 7.2.0 through 7.2.4 | 7.2.5 |
   | 8.0 | 8.0.0-M1 through 8.0.0 | 8.0.1 |

2. Check the effective runtime configuration for `grails.plugin.springsecurity.rest.token.storage.jwt.useEncryptedJwt`. The vulnerability's encrypted-JWT path requires that setting to be enabled. The default signed-JWT configuration is not affected, but an unknown configuration is not evidence of safety.
3. Separately identify the legacy `org.grails.plugins:spring-security-rest` coordinate. Apache names 1.5.0.M3 through 7.0.0-M3 as affected and says no fix will be released for it.
4. Review authentication and application logs retained from the period an affected encrypted-JWT configuration was reachable for unexpected user authentication, privilege use, and application or host activity. Apache supplies no request indicator, token value, address, or log signature. Missing logs or no matching entries cannot rule out impersonation or code execution.

## Remediation

1. Upgrade `org.apache.grails:grails-spring-security-rest` on the branch you run to **7.0.18**, **7.1.8**, **7.2.5**, or **8.0.1**, respectively. Rebuild and redeploy the application, including every node and image that bundles the dependency, then restart the running service.
2. Do not treat a different Grails module version as evidence that this dependency is fixed. Verify the resolved Spring Security REST artifact in the deployed build.
3. The old `org.grails.plugins:spring-security-rest` line has no fix. Plan migration to the ASF-maintained artifact and keep its encrypted-JWT endpoint unavailable to untrusted clients until it is replaced; an in-place version upgrade on that legacy coordinate is not remediation.
4. The fixed builds reject tokens issued before the upgrade. Plan a coordinated reauthentication: users must sign in again, and applications that cache or forward the old tokens must obtain replacements. Patching does not establish whether an attacker already impersonated a user or executed code.

## Verification

- Confirm each running deployment resolves `org.apache.grails:grails-spring-security-rest` to the fixed version for its release line and was rebuilt and restarted after the dependency change.
- Confirm the legacy `org.grails.plugins:spring-security-rest` artifact is no longer deployed, where it was in use.
- Exercise a normal sign-in and authorized application flow after the rollout. Confirm operationally that pre-upgrade tokens require users to sign in again; do not submit an attacker-crafted encrypted JWT as a production test.

## Compromise response

Apache's notice does not report exploitation and supplies no indicators of compromise. On a deployment that had encrypted JWTs enabled while affected, preserve and review available authentication, application, and host logs for unexpected account use and execution. Investigate suspicious activity as both account impersonation and potential application-process code execution; contain affected systems and rotate credentials or secrets reachable from that process where evidence warrants. An upgrade does not invalidate a conclusion that earlier tokens were accepted, remove any persistence, or undo actions taken through an impersonated account.

## Sources

- [Apache Grails advisory][apache] — Mattias Reichel, 2026-12-15 08:38:04 UTC. Apache rates the issue Important; names the affected artifact ranges, `useEncryptedJwt` condition, legacy unsupported coordinate, fixed versions, and invalidation of pre-upgrade tokens.
- [Openwall copy][openwall] — primary Apache notice distributed to oss-security at the same time.
- [CVE-2026-129701 record][cve] and [official JSON][cve-json] — Apache CNA, published 2026-12-15 11:11:11 UTC. Names CWE-347 and CWE-502, affected Maven coordinates, and CISA ADP's CVSS 3.1 9.8 Critical enrichment.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.09, checked 2026-12-16. CVE-2026-129701 is not listed.

[apache]: https://lists.apache.org/thread.html/zp06lyrqodptzl94x7gpo95x13yhhv40
[openwall]: http://www.openwall.com/lists/oss-security/2026/12/15/24
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-129701
[cve-json]: https://cveawg.mitre.org/api/cve/CVE-2026-129701
