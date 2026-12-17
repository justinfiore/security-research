# Grafana: frontend-plugin XSS and open redirect

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2025-4123](https://www.cve.org/CVERecord?id=CVE-2025-4123) combines client-side path traversal and an open redirect. An attacker can direct a user to a site hosting a frontend plugin that runs arbitrary JavaScript. Editor permission is not required, and anonymous access enables the XSS path. With the Grafana Image Renderer plugin installed, the open redirect can also produce full-read server-side request forgery. Grafana rates the issue **CVSS 3.1 7.6 High** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:L/A:L`). Grafana says its default Content-Security-Policy blocks the XSS through `connect-src`; that statement does not remove the need to install the fix or assess the Image Renderer condition. [Grafana advisory][grafana] [CVE record][cve]

**CISA KEV:** [CVE-2025-4123](https://www.cve.org/CVERecord?id=CVE-2025-4123) Listed — added 2026-12-16, federal due date 2026-12-30. CISA marks forensic triage as not required and ransomware campaign use as unknown. The due date applies to U.S. federal civilian agencies and is an urgency signal for other organizations. [What KEV means](../black-october-2026.md#what-cisa-kev-means). [KEV feed][kev]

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
| Public advisory and fixes | 2025-05-21; time/TZ unknown | Grafana published the advisory and listed the fixed builds. [Grafana][grafana] |
| CVE published | 2025-05-22 07:44 UTC | Grafana CNA record publication time. [CVE][cve] |
| CISA KEV addition | 2026-12-16; time/TZ unknown | CISA lists known exploitation; this is not the date exploitation began. Federal due date: 2026-12-30. [KEV feed][kev] |

## Detection

1. Inventory self-managed Grafana instances, including exact running version, internet exposure, authentication mode, configured Content-Security-Policy, and whether the Grafana Image Renderer plugin is installed. Anonymous access makes the XSS path work according to Grafana; the Image Renderer changes the impact to include full-read SSRF.
2. Compare the running artifact to Grafana's fixed releases below. Grafana's CNA version entries describe later standard releases differently from the security-build names in the advisory; use the advisory's explicit fixed-build list for the affected maintenance lines and prefer the newest supported Grafana release.
3. Preserve and investigate available reverse-proxy, Grafana, identity-provider, browser-security, and renderer logs for unusual redirects, frontend-plugin loading, unexpected requests from renderer infrastructure, anonymous-session activity, or access to sensitive internal resources. These are leads, not vendor-published indicators of compromise.

Absence of logs, redirects, or renderer requests does not prove the instance was not exploited. CISA's KEV listing establishes known exploitation, not whether a particular Grafana deployment was affected.

## Remediation

Install the newest supported Grafana release. Grafana lists these fixed releases for the vulnerable lines: **10.4.18+security-01, 11.2.9+security-01, 11.3.6+security-01, 11.4.4+security-01, 11.5.4+security-01, 11.6.1+security-01, and 12.0.0+security-01**, or later on the applicable line. Restart or redeploy every Grafana process so it is running the updated artifact. [Grafana][grafana]

Until updated, restrict access to Grafana to authorized users and trusted networks, disable anonymous access where it is not essential, and evaluate whether the Image Renderer plugin is required. These measures reduce reachable attack paths but do not replace the update. Do not treat the default CSP statement as a universal remediation, especially where policy has been changed or Image Renderer is present. Federal agencies must follow CISA's required action. [Grafana][grafana] [KEV feed][kev]

## Verification

Verify the **running** version for every Grafana instance, container, or pod after restart against Grafana's fixed release, and verify normal authorized dashboards, alerts, authentication, and any required renderer function. Confirm intended anonymous-access and renderer-plugin settings. Do not use path-traversal, redirect, XSS, or SSRF payloads against production as a test. Functional success does not rule out prior compromise.

## Compromise response

For exposed affected deployments, preserve Grafana, proxy, authentication, renderer, and relevant cloud or network logs. Investigate administrator and service-account sessions, API keys and tokens, plugin changes, dashboard and data-source configuration, redirect activity, and renderer-originated requests. If compromise or unauthorized reads are suspected, contain the deployment as appropriate, rotate exposed credentials and tokens, rebuild untrusted components from known-good artifacts, and assess data sources reachable by Grafana or its renderer. Patching does not remove an attacker or establish that sensitive resources were not read.

## Sources

- [Grafana CVE-2025-4123 security advisory][grafana] — severity, CVSS vector, exploit conditions, default-CSP qualification, Image Renderer condition, and fixed builds; accessed 2026-12-17.
- [Grafana CNA CVE record][cve] — CVE publication and product-status entries; accessed 2026-12-17.
- [CISA KEV JSON feed][kev] — catalog `2026.12.16`, checked 2026-12-17; listing, due date, required action, forensic-triage, and ransomware fields.

[grafana]: https://grafana.com/security/security-advisories/cve-2025-4123/
[cve]: https://www.cve.org/CVERecord?id=CVE-2025-4123
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
