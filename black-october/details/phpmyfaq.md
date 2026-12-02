# phpMyFAQ: a captured passkey login is replayed

**Last updated:** 2026-12-02 (America/New_York)

[Main phpMyFAQ summary](../black-october-2026.md#phpmyfaq-a-captured-passkey-login-is-replayed) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-16 phpMyFAQ published [GHSA-9x3h-47wp-hxch](https://github.com/thorsten/phpMyFAQ/security/advisories/GHSA-9x3h-47wp-hxch). The project rates it **CVSS 3.1 7.4 High**. The vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`. VulnCheck later published [CVE-2026-140385](https://www.cve.org/CVERecord?id=CVE-2026-140385) and rates the same flaw **CVSS 4.0 9.1 Critical**. The project's own score is the one this guide uses for the floor. The GitHub advisory names no CVE. The record was published 2026-12-01. NVD has not scored it.

With WebAuthn on, the login compares the fresh challenge with a separate unsigned field instead of the challenge inside the signed assertion. Someone who already holds one valid assertion for a passkey asks for a new challenge and resubmits the old signed data with only that unsigned field changed. The project reproduced a new session on **4.1.11**, and source inspection finds the same mismatch in **4.1.7 through 4.1.11**. **4.1.12** fixes it. The attacker has to obtain an assertion first, by some other means. The test did not take one from a real user. A blocked account is still rejected, and TOTP that is already on stays a second step. An installation that does not enable WebAuthn is outside it.

The record's CVSS 4.0 score of 9.1 is VulnCheck's, not the project's. The two scores disagree, and both stay visible. The earlier advisory GHSA-f534-wv9g-wx2w fixed a challenge that was never stored and lists 4.1.7 as its fix. This one is the comparison that remained after that.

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
| **Public announcement and fix** | **2026-11-16 15:48 UTC** | GHSA-9x3h-47wp-hxch. CVSS 3.1 7.4. Fixed in 4.1.12. [Advisory][ghsa] |
| CVE record | 2026-12-01; time unknown | VulnCheck is the CNA. CVSS 4.0 9.1. The GitHub advisory names no CVE. |

## Detection

The site runs phpMyFAQ **4.1.7 through 4.1.11** with WebAuthn enabled and at least one passkey registered. Reading the version changes no state. A version you cannot read is unknown, not safe. A site that does not enable WebAuthn is outside it.

## Remediation

1. Update to **4.1.12 or later**.
2. The advisory names no workaround. Turning WebAuthn off removes the path and removes passkey login with it.

## Verification

- The site reports 4.1.12 or later.
- Do not replay a captured assertion to test it.

## Compromise response

The advisory does not report exploitation. The update does not show whether an assertion was already replayed. Review sessions you cannot account for, and revoke one that should not exist. A captured assertion from before the update is not usable against 4.1.12.

## Sources

- [GHSA-9x3h-47wp-hxch][ghsa] — published 2026-11-16T15:48:13Z. phpMyFAQ rates it CVSS 3.1 7.4. 4.1.7 through 4.1.11, fixed in 4.1.12. The advisory names no CVE. Credit 한혁 (Akarang), Daejeon University.
- [CVE-2026-140385](https://www.cve.org/CVERecord?id=CVE-2026-140385) — published 2026-12-01. VulnCheck is the CNA. CVSS 4.0 9.1 and CVSS 3.1 7.4. CWE-294.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Not listed.

[ghsa]: https://github.com/thorsten/phpMyFAQ/security/advisories/GHSA-9x3h-47wp-hxch
