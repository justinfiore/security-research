# WatchGuard System Manager: an exposed management endpoint accepts no login

**Last updated:** 2026-12-11 (America/New_York)

WatchGuard published [CVE-2026-142511](https://www.cve.org/CVERecord?id=CVE-2026-142511) on 2026-12-08. WatchGuard, the CNA, rates it **Critical, CVSS 4.0 9.9** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:N`). The Management Server agent interface in **WatchGuard System Manager 12.0 through before 2026.5** lacks authentication. A remote attacker who can reach its exposed management endpoint, without credentials, can retrieve sensitive configuration data and modify server configuration or credential-store entries. WatchGuard identifies CWE-306 (missing authentication for a critical function) and CWE-862 (missing authorization). This is WatchGuard System Manager's Management Server, not a Firebox running Fireware OS and not the AuthPoint gateway.

WatchGuard's solution is **WatchGuard System Manager 2026.5**. It says it is not aware of exploitation in the wild. The advisory does not name the endpoint's port, a workaround, indicators of compromise, or a more specific exposure condition; do not infer those details from a different WatchGuard product.

**CISA KEV:** Not listed (catalog 2026.12.10, checked 2026-12-11). WatchGuard says it is not aware of exploitation in the wild. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | Neither the WatchGuard advisory nor the CVE record provides a discovery or report date. |
| **Public announcement and fix** | **2026-12-08; time/TZ unknown** | WatchGuard published the advisory and named WatchGuard System Manager 2026.5 as the solution. [WatchGuard advisory][advisory] |
| CVE record published | 2026-12-08; time/TZ unknown | The WatchGuard CNA record lists Published and Updated as 2026-12-08. [CVE record][cve] |
| **Last updated** | **2026-12-11 (America/New_York)** | New item. |

## Detection

1. Inventory hosts that run **WatchGuard System Manager Management Server**. Do not count a Firebox appliance merely because it is managed by System Manager, or an AuthPoint Authentication Gateway. Record the version of the running Management Server, not only the version planned for deployment.
2. Treat **12.0 through 2026.4** as affected. WatchGuard lists 2026.5 and later as not affected. For versions older than 12.0, the advisory establishes neither affected nor unaffected status; move them to a supported release after confirming the path with WatchGuard.
3. Identify whether the Management Server agent interface is reachable from networks or hosts that do not require management access. The advisory says exploitation uses an *exposed management endpoint* but does not name its port, protocol, default listener, or configuration prerequisites. Use the documentation and configuration for the deployed System Manager version rather than guessing a port or scanning production systems with an exploit request.
4. WatchGuard publishes no request signature, log query, indicator of compromise, or detection utility for this CVE. Review Management Server and surrounding network logs for management-interface connections from unexpected source addresses, and review configuration and credential-store changes that cannot be tied to an authorized administrator or change record. Missing logs or a clean review does not prove the endpoint was not reached or that sensitive data was not retrieved.

## Remediation

1. Upgrade every affected **WatchGuard System Manager** installation to **2026.5 or later**. Follow WatchGuard's supported upgrade process and retain a backup and recovery path before changing the Management Server.
2. WatchGuard lists no workaround. Until the upgrade is complete, restrict the Management Server agent interface at the network boundary to the specific administrator and management-system networks that require it. This reduces exposure; it does not add the missing authentication and is not a vendor-provided fix.
3. Do not assume that a Fireware OS update fixes this issue. The affected product and solution in the advisory are WatchGuard System Manager and System Manager 2026.5, respectively.
4. Preserve relevant logs and a configuration backup before upgrading if an affected endpoint was exposed. Installing 2026.5 prevents new exploitation through this flaw; it does not restore configuration data already read or reverse server or credential-store changes already made.

## Verification

- Confirm each running Management Server reports **2026.5 or later** after the upgrade and restart required by the supported upgrade procedure.
- Confirm normal, authorized management functions still work from an approved management network.
- Confirm the Management Server agent interface is not reachable from networks that do not need management access, using authorized network-policy and connectivity checks appropriate to the deployed version.
- Do not send an unauthenticated request or exploit probe to test the vulnerability in production.

## Compromise response

- If the Management Server agent interface was exposed while it ran an affected version, preserve Management Server logs, configuration backups, and relevant firewall or network logs before making changes. WatchGuard says an attacker could read sensitive configuration data and modify server configuration or credential-store entries.
- Review server configuration and credential-store changes, administrative access, and management-interface connections for activity that cannot be accounted for. A version upgrade alone does not establish that the prior state was trustworthy.
- Rotate credentials or secrets stored in the Management Server only when review indicates they may have been exposed or changed, following an incident-response plan. The advisory does not enumerate the credential-store contents, so do not assume a particular secret type was affected.
- Escalate unexplained changes or evidence of unauthorized access to WatchGuard support or an incident-response provider. Rebuild or restore configuration from a reviewed source when integrity cannot be established.

## Sources

- [WatchGuard PSIRT advisory][advisory] — Critical CVSS 4.0 9.9 score and vector; affected System Manager range; 2026.5 solution; impact; weakness types; publication date; and WatchGuard's statement that it knows of no exploitation.
- [CVE record][cve] — WatchGuard CNA record, published and updated 2026-12-08; description; product status; CVSS vector; and the vendor-advisory reference.
- [CISA KEV JSON feed][kev] — CVE-2026-142511 is absent from catalog 2026.12.10, checked 2026-12-11.

[advisory]: https://psirt.watchguard.com/CVE-2026-142511/
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-142511
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
