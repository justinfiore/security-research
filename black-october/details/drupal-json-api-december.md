# Drupal core JSON:API: actively exploited restricted-data disclosure

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-154269](https://www.cve.org/CVERecord?id=CVE-2026-154269)** is a restricted-data and value access-control flaw in Drupal core's optional **JSON:API** module. Drupal rates it **Critical, 17/25** (`AC:None/A:None/CI:Some/II:None/E:Exploit/TD:Default`) and states that it is **being exploited in the wild**. The vendor says JSON:API does not sufficiently check access to restricted data and values; sites without that module installed are not vulnerable. The CVE record is still Reserved, so it does not yet provide a CNA CVSS score or affected-version data.

| Affected Drupal core | Fixed release | Support note |
| --- | --- | --- |
| Earlier than 10.6.24 | **10.6.24** | Drupal 10 is end of life, but Drupal exceptionally released this security fix; move to Drupal 11.4 or later promptly. |
| 11.0.0 through 11.4.x before 11.4.15 | **11.4.15** | Drupal 11.3 and earlier are end of life. |
| 11.5.0 | **11.5.1** | |
| 12.0.0 | **12.0.1** | |

**CISA KEV:** Not listed (catalog 2026.12.16, checked 2026-12-17). Drupal reports observed exploitation outside KEV. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | Drupal credits the listed reporters and Anthropic's OSS Scanner, but does not establish a private-report date. [SA-CORE-2026-020][drupal] |
| **Public advisory and fixes** | **2026-12-16; time/TZ unknown** | SA-CORE-2026-020 was published as Critical 17/25; Drupal says exploitation is in the wild and released 10.6.24, 11.4.15, 11.5.1, and 12.0.1. [SA-CORE-2026-020][drupal] |
| CVE status checked | 2026-12-17; time/TZ unknown | The assigned CVE remains Reserved. [CVE record][cve] |
| **Last updated** | **2026-12-17 (America/New_York)** | New guide. |

## Detection

From each Drupal project root, inventory the deployed core version and whether JSON:API is enabled:

```sh
composer show drupal/core drupal/core-recommended 2>/dev/null | grep -E '^(name|versions)'
vendor/bin/drush status --field=drupal-version
vendor/bin/drush pm:list --status=enabled --filter=jsonapi
```

- A core version in the table's affected range **and** an enabled JSON:API module is exposed according to Drupal.
- No enabled JSON:API module removes this advisory's vulnerable component, but does not replace the upgrade: Drupal identifies another web-services module, such as GraphQL, as a separate component that must receive its own updates.
- Drupal publishes no request pattern, IOC, or log query for this issue. Review web and application logs for unexpected JSON:API access to restricted resources, but absence of a matching request cannot prove that restricted data was not disclosed.
- Drupal Steward blocks some, not all, known vectors. Steward coverage is not clearance.

## Remediation

1. Update core to **10.6.24**, **11.4.15**, **11.5.1**, or **12.0.1**, as applicable. Prefer moving Drupal 10 deployments to a supported Drupal 11 branch after the emergency update; Drupal 11.3 and lower receive no security coverage.
2. If an immediate update is impossible, uninstall JSON:API until it can be updated, as Drupal directs. Assess dependent integrations before doing so and use the documented Drupal deployment/rollback process.
3. Do not rely on Drupal Steward or restricting a known route as a complete mitigation; Drupal says Steward does not block all attack vectors.
4. Apply available security updates for other installed web-services modules independently.

## Verification

- Confirm the deployed core package, not merely the build workspace, is at or above the fixed release for its branch.
- Confirm the normal deployment/database-update process completed and authenticated integrations that require JSON:API still work as intended.
- If JSON:API was removed as an interim control, verify it is disabled in production and has no reachable integration endpoint before recording that state.
- Do not request restricted data to test the issue.

## Compromise response

Treat the vendor's exploitation statement as an urgent reason to investigate potentially exposed data. Preserve relevant web, Drupal, reverse-proxy, authentication, and API-gateway logs before rotation or retention expiry; identify JSON:API requests that accessed restricted entities or fields; and assess downstream use of any exposed data. Revoke or rotate credentials, tokens, reset links, and other secrets that may have been readable through affected data, notify affected data owners according to incident policy, and review access-control changes. Updating stops this documented access path but cannot retract data already disclosed.

## Sources

- [Drupal SA-CORE-2026-020][drupal] — Critical 17/25 rating, affected/fixed versions, JSON:API scope, observed exploitation, Steward limitation, exceptional Drupal 10 release, and uninstall guidance.
- [CVE-2026-154269][cve] — fresh read 2026-12-17; Reserved, with no published CNA score or technical record.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, checked 2026-12-17; CVE-2026-154269 is not listed.

[drupal]: https://www.drupal.org/sa-core-2026-020
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-154269
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
