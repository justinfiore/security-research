# mcp-fetch-server: DNS and proxy gaps can bypass SSRF controls

**Last updated:** 2026-12-11 (America/New_York)

[Main mcp-fetch-server summary](../black-october-2026.md#mcp-fetch-server-a-mapped-address-skips-the-private-network-check) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-30 the project published [GHSA-fpff-ph4c-32c8][ghsa]. GitHub rates it **CVSS 3.1 7.5 High**. The vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:L/A:N`. The advisory names no CVE.

In `mcp-fetch-server` versions **1.1.2 and earlier**, `Fetcher._fetch()` validated a DNS result before calling `fetch()`, but `fetch()` made a separate, unpinned DNS lookup. An attacker who controls DNS can rebind the name between those operations. The lookup also checked one address rather than every DNS record and could fail open on lookup errors. Automatic redirect following validated the final URL only after contacting a redirect target, and could forward custom request headers across origins. Finally, an MCP caller could supply a `proxy` URL and route the request through a proxy that bypassed the host SSRF controls. Together, these gaps let an attacker using a rebinding name, redirect endpoint, or MCP tool arguments reach and interact with loopback, RFC 1918, or cloud-metadata services.

**1.2.0** fixes these paths with a DNS lookup that validates all records and fails closed, then pins the approved IP to the socket; manual per-hop redirect validation that strips `Authorization`, `Cookie`, and `Proxy-Authorization` on cross-origin redirects; and removal of the caller-supplied `proxy` parameter from MCP tool schemas. Proxies are configured by the operator through environment variables instead. [GHSA][ghsa] [Fix PR][pr]

**CISA KEV:** The advisory has no known CVE, so it cannot be listed in CISA KEV's CVE catalog. The advisory does not report exploitation. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| First public security PRs | 2026-04-06 and 2026-04-07; time unknown | PRs #44 and #45, credited by the advisory. [GHSA][ghsa] |
| First private advisory report | 2026-05-28; time unknown | Credited to EQSTLab and knm6777. [GHSA][ghsa] |
| **Public announcement and fix** | **2026-11-30; time/TZ unknown** | GHSA-fpff-ph4c-32c8. CVSS 3.1 7.5. Fixed in 1.2.0. [Advisory][ghsa] |

## Detection

The install runs `mcp-fetch-server` **1.1.2 or earlier**. Reading the installed version changes no state. A version you cannot read is unknown, not safe. Exposure exists when an untrusted caller can supply a fetch URL or proxy, or can control a DNS name or redirect endpoint that the tool fetches.

## Remediation

1. Upgrade `mcp-fetch-server` to **1.2.0 or later** and restart the process that loads it.
2. Until the new version is running, do not let untrusted callers provide fetch URLs or proxy settings, and do not fetch attacker-controlled DNS names or redirect endpoints.

## Verification

- The installed version is 1.2.0 or later.
- Confirm MCP tool schemas no longer accept a caller-supplied `proxy` value.
- Do not point the tool at a metadata address to test it.

## Compromise response

The advisory does not report exploitation. The upgrade does not show whether a fetch already reached an internal address or forwarded credentials on a redirect. Review requests to internal addresses, DNS and proxy logs, and credentials or sessions reachable from those services; rotate exposed credentials as appropriate.

## Sources

- [GHSA-fpff-ph4c-32c8][ghsa] — published 2026-11-30. GitHub rates it CVSS 3.1 7.5. Affected versions are 1.1.2 and earlier; 1.2.0 is fixed. The advisory names no CVE. CWEs 367 and 918.
- [Fix PR #55][pr] — describes the IP-pinned transport, all-record fail-closed DNS validation, manual redirect checks, and removal of the MCP `proxy` parameter.
- [v1.2.0](https://github.com/zcaceres/fetch-mcp/releases/tag/v1.2.0) — the release the advisory names.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — KEV is a CVE catalog; this advisory has no known CVE.

[ghsa]: https://github.com/zcaceres/fetch-mcp/security/advisories/GHSA-fpff-ph4c-32c8
[pr]: https://github.com/zcaceres/fetch-mcp/pull/55
