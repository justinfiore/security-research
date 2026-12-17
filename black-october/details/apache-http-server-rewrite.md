# Apache HTTP Server: encoded question marks in rewrite backreferences

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2024-38474](https://www.cve.org/CVERecord?id=CVE-2024-38474) affects Apache HTTP Server 2.4.0 through 2.4.59 when `mod_rewrite` rules capture and unsafely substitute user-controlled backreferences.** Apache rates the issue Important. CISA-ADP rates it CVSS 3.1 8.1 High (`CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:H`); NVD and Red Hat use 9.8, so the issuer remains material. An encoded question mark can let an attacker execute a script in a configuration-permitted directory that has no direct URL, or disclose source intended to run only as CGI. Apache says the fix can make unsafe rules fail unless they explicitly use `UnsafeAllow3F`. [Apache advisory][advisory] [Apache CNA JSON][cna]

**CISA KEV:** Listed — added 2026-12-16, federal due date 2026-12-19. CISA's listing is evidence of exploitation in the wild; it does not identify a configuration, victim, or indicator. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Reported to Apache | 2024-04-01; time/TZ unknown | Apache names Orange Tsai of DEVCORE as finder. [Advisory][advisory] |
| Fix and Apache HTTP Server 2.4.60 | 2024-07-01; time/TZ unknown | Apache fixed the 2.4.x branch in r1918561 and released 2.4.60. [Advisory][advisory] |
| CVE published | 2024-07-01 18:14:47 UTC | Apache CNA record. [CVE record][cve] |
| CISA KEV addition | 2026-12-16 | Federal due date 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory Apache HTTP Server instances, their installed package versions, and whether `mod_rewrite` is loaded. A downstream package may have backported the fix, so use the supplier's advisory rather than comparing only its upstream-looking version string.
2. Review `RewriteRule` directives that capture request input and substitute it into a path or URI. The condition is not simply that a site enables rewriting: the Apache advisory identifies unsafe capture-and-substitution rules.
3. Identify CGI-enabled directories and directories allowed by the configuration but not directly URL-reachable. Those are the impacts Apache names.
4. Preserve access and error logs before changing the service. Apache has not published request signatures or indicators for this CVE; no matching log entry does not prove the server was not reached.

## Remediation

1. Upgrade an upstream Apache HTTP Server installation to **2.4.60 or later**. Use the vendor-fixed package for distribution or appliance builds, then restart `httpd` or `apache2`; a running process retains its old module.
2. Test rewriting before and after the deployment. Apache says some rules that capture and substitute unsafely now fail unless configured with `UnsafeAllow3F`. Do not add that flag merely to preserve behavior: review whether the rule should accept an encoded question mark first.
3. There is no Apache workaround in the advisory. Red Hat says disabling `mod_rewrite` is possible where it is unnecessary, but it found no practical general mitigation; treat that as a deployment-specific service change, not a substitute for updating. [Red Hat][redhat]
4. Do not roll back to an affected package to resolve a rewrite regression. Correct the rule or obtain supplier support instead.

## Verification

- Confirm the installed upstream build is 2.4.60 or later, or that the supplier identifies the installed backport as fixed.
- Confirm the restarted service loads the intended package and that normal application rewrite paths still work.
- Review affected rules for unnecessary `UnsafeAllow3F`; do not send an encoded-question-mark exploit to production as a test.

## Compromise response

- Treat an internet-reachable affected deployment as a possible compromise because CISA has listed active exploitation. Preserve logs and relevant site configuration before cleanup.
- Investigate unexpected CGI execution, unfamiliar files in script directories, source-file responses, and configuration changes. These are investigation leads based on the stated impact, not vendor-published indicators.
- If evidence supports unauthorized execution or disclosure, rotate credentials and secrets available to the web-server account and rebuild from a known-good deployment. Updating prevents this path; it does not remove a file or account an attacker already created.

## Sources

- [Apache HTTP Server 2.4 vulnerability advisory][advisory] — Apache's Important rating, affected range, 2.4.60 fix, rewrite compatibility note, report and release dates.
- [Apache CNA JSON][cna] and [CVE record][cve] — CVE identity, affected range, CISA-ADP score and publication data.
- [Red Hat CVE record][redhat] — downstream assessment and its conditional-configuration and mitigation qualifications.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16; listing and federal due dates.

[advisory]: https://httpd.apache.org/security/vulnerabilities_24.html
[cna]: https://httpd.apache.org/security/json/CVE-2024-38474.json
[cve]: https://www.cve.org/CVERecord?id=CVE-2024-38474
[redhat]: https://access.redhat.com/security/cve/CVE-2024-38474
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
