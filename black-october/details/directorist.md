# WordPress: Directorist lets a Subscriber enumerate orders

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#wordpress-directorist-lets-a-subscriber-enumerate-orders) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**CIRCL rates [CVE-2026-152132](https://www.cve.org/CVERecord?id=CVE-2026-152132) CVSS 4.0 7.1 High.** The vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N`. Directorist for WordPress is affected through **8.7.3**. An authenticated user with the Subscriber role can retrieve the complete order database from `/wp-json/directorist/v1/orders` when the `customer` parameter is omitted. The record says the orders controller replaces the parent capability check with a logged-in-user check and does not limit that query to the current user. Exposed order records can include transaction IDs, payment amounts, currencies, gateways, statuses, customer user IDs, and listing IDs. CIRCL classifies the issue as CWE-284, Improper Access Control.

The CNA record says that the vendor stated on 2026-12-12 that the latest Directorist release fixes the four reported issues, but it identifies **no fixed release number**. The official WordPress.org listing currently offers Directorist 8.13.1. Its changelog says that 8.9.5 fixed an order-REST security issue, but it does not name CVE-2026-152132. Treat the fixed release as unconfirmed; do not link this CVE to 8.9.5 or assume a particular release is fixed merely because it is newer than 8.7.3.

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
| First vendor contact attempt | 2026-10-30 13:53:57 UTC | CIRCL requested a security contact about four Directorist reports. [CVE record][cve] |
| Technical report sent | 2026-11-06 10:28:37 UTC | CIRCL sent the descriptions, affected versions, and proof of concept. [CVE record][cve] |
| Vendor says fixes are in progress | 2026-11-08 06:48:52 UTC | The vendor said its development and security teams were reviewing the reports and working on fixes. [CVE record][cve] |
| Vendor says an upcoming release will fix the reports | 2026-12-01 03:54:09 UTC | No release number was supplied. [CVE record][cve] |
| Vendor says the latest release is fixed | 2026-12-12 07:00:05 UTC | The vendor supplied no specific release number. [CVE record][cve] |
| **Public CVE record** | **2026-12-15 07:46:51 UTC** | CIRCL published CVE-2026-152132 with CVSS 4.0 7.1 High. [CVE record][cve] |
| **Last updated** | **2026-12-17 (America/New_York)** | WordPress.org now offers 8.13.1; its 8.9.5 order-REST changelog entry does not identify this CVE. |

## Detection

Inventory Directorist on each WordPress site without calling the affected endpoint:

```sh
wp plugin get directorist --fields=name,status,version
```

If WP-CLI is unavailable, read the `Version:` header in the installed plugin's main PHP file through trusted site administration or a filesystem snapshot. A Directorist installation through 8.7.3 is within the CNA's affected range. A site without Directorist is outside this issue. The source does not establish that an inactive copy cannot be loaded by another component, so treat an installed inactive copy as needing review.

Do not query `/wp-json/directorist/v1/orders` to test for this flaw: the described test can retrieve other users' order and transaction data. The available sources do not publish logs, indicators of compromise, or observed exploitation. Missing logs or no unexpected order access does not prove the endpoint was not accessed.

## Remediation

1. The CNA records the vendor's direction to update Directorist to the latest available version, but neither the CNA record nor the official WordPress.org listing identifies a fixed release for this CVE. Obtain confirmation of the fixed version from wpWax before treating an upgrade as remediation.
2. Until that version is confirmed, follow the CNA's stated workaround: restrict the affected functionality to trusted users only. The source does not prescribe a specific WordPress, web-server, WAF, or code configuration; do not infer one from this guide.
3. The source does not say that an update or access restriction revokes data already returned to an unauthorized Subscriber.

## Verification

- Record the installed Directorist version and retain vendor confirmation that it is the release that fixes CVE-2026-152132. A version above 8.7.3 alone is not verification because the authoritative record supplies no fixed floor.
- Confirm the intended trusted-user restriction is in effect using the site's normal administrative controls, without requesting the orders endpoint as a Subscriber.
- Do not use a request that retrieves orders to prove the issue is fixed.

## Compromise response

The reviewed sources do not report exploitation or publish indicators. If an affected installation allowed Subscriber accounts, preserve relevant WordPress, web-server, and application access records according to the organization's incident-response process; investigate unexpected access to the orders endpoint and unexpected Subscriber accounts. Review order and payment metadata that such an account could have read, and assess notification and recovery obligations with the appropriate security, privacy, and payment stakeholders. Absence of a matching request in incomplete logs is not proof that no data was exposed.

## Sources

- [CIRCL CNA record for CVE-2026-152132][cve] — published 2026-12-15. CVSS 4.0 7.1 High and vector; affected Directorist versions through 8.7.3; authenticated Subscriber order enumeration; transaction and customer metadata; CWE-284; disclosure timeline; vendor's latest-release statement with no specific version; and the trusted-users workaround.
- [wpWax Directorist listing on WordPress.org][listing] — official plugin listing, read 2026-12-17 and modified 2026-12-16. It offers version 8.13.1; its 8.9.5 changelog says it fixed an order-REST security issue, but neither it nor the listing identifies CVE-2026-152132 or a fixed release number for it.
- [Directorist 8.7.3 orders-controller source][source] — official WordPress.org plugin-repository reference supplied by the CNA record for the affected controller.
- [CISA KEV JSON][kev] — catalog 2026.12.09, checked 2026-12-16. CVE-2026-152132 is not listed.

[cve]: https://cveawg.mitre.org/api/cve/CVE-2026-152132
[listing]: https://wordpress.org/plugins/directorist/
[source]: https://plugins.trac.wordpress.org/browser/directorist/tags/8.7.3/includes/rest-api/Version1/class-orders-controller.php
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
