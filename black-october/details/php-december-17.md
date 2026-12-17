# PHP: December 17 Critical security release advance notice

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

PHP announced a security release for **2026-12-17 between 14:00 and 14:30 UTC**. It says the release affects **all supported PHP versions**, that the highest severity is **Critical**, and that Critical issues require non-default configuration or uncommon setups. At the time of this review (10:06 UTC), PHP had not published the affected CVEs, technical details, or fixed version numbers; its downloads page did not yet identify the release. Do not substitute the November 19 builds documented in the [previous PHP release guide](php-november-19.md) for the forthcoming December release.

**CVEs:** No CVE IDs have been published for this release. PHP says those details will accompany the release.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. PHP has not reported exploitation. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Advance notice** | **2026-12-16; time/TZ unknown** | PHP scheduled all-supported-branch security releases for 2026-12-17, 14:00–14:30 UTC, with the highest severity Critical. [PHP archive][php] |
| Planned public release | 2026-12-17, 14:00–14:30 UTC | PHP says fixed versions and technical details will be published alongside the releases. |
| Review | 2026-12-17 10:06 UTC | The release window had not begun; no fixed versions or CVE IDs were published. [PHP downloads][downloads] |
| **Last updated** | **2026-12-17 (America/New_York)** | New advance-notice guide. |

## Detection

1. Inventory the PHP runtime serving each application, not only an administrator's CLI binary. Record the SAPI, package source, version, FPM pool or web-server integration, and container/image digest where applicable.
2. Identify every deployment on a currently supported PHP branch and its package vendor. PHP's announcement applies to all supported upstream versions, but it does not yet identify a vulnerable range or a configuration condition.
3. Review the official release announcement after the scheduled window. Until PHP publishes fixed versions and CVEs, version comparison cannot establish whether a deployment is patched or whether a particular configuration is exposed.

## Remediation

1. Prepare a normal supported upgrade path now: preserve deployment configuration, identify the distribution/container image update that carries the next PHP build, and schedule worker reloads or service restarts.
2. When PHP publishes the release, install the vendor-supported fixed build for the branch in use, or the distribution's documented backport, then restart PHP workers and redeploy immutable images as appropriate.
3. Do not claim that an unannounced configuration change mitigates these issues. PHP has not published a temporary mitigation, affected setting, or CVE-specific workaround in the advance notice.

## Verification

- After publication, compare the **running web runtime** and its package changelog with PHP's named fixed release or the distribution's backport advisory.
- Restart or redeploy every PHP worker and confirm the application passes its ordinary health checks.
- Do not probe unknown vulnerabilities or try speculative configuration changes to test exposure.

## Compromise response

PHP has not disclosed a vulnerability mechanism, indicators, or exploitation evidence. Preserve relevant web, PHP, authentication, and deployment logs under the organization's retention policy if a later advisory identifies an exposure window. A future upgrade closes the disclosed path; it cannot establish that earlier requests did not exploit it. Use the eventual CVE-specific guidance rather than treating this advance notice as evidence of compromise.

## Sources

- [PHP news archive][php] — 2026-12-16 advance notice: all supported versions, Critical highest severity, non-default/uncommon condition, planned 2026-12-17 14:00–14:30 UTC release, and commitment to publish technical details and fixed versions with the release.
- [PHP downloads][downloads] — fresh read at 2026-12-17 10:06 UTC; no December 17 fixed builds or CVE details were identified before the planned release window.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, checked 2026-12-17. No release CVE exists to query.

[php]: https://www.php.net/archive/2026.php#2026-12-16-1
[downloads]: https://www.php.net/downloads.php
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
