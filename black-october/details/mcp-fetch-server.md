# mcp-fetch-server: a mapped address skips the private-network check

**Last updated:** 2026-12-02 (America/New_York)

[Main mcp-fetch-server summary](../black-october-2026.md#mcp-fetch-server-a-mapped-address-skips-the-private-network-check) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-30 the project published [GHSA-rmj9-628v-jcc7](https://github.com/zcaceres/fetch-mcp/security/advisories/GHSA-rmj9-628v-jcc7). GitHub rates it **CVSS 3.1 8.6 High**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N`. The GitHub advisory names no CVE. VulnCheck later published [CVE-2026-141591](https://www.cve.org/CVERecord?id=CVE-2026-141591) and rates the same flaw **CVSS 4.0 9.2 Critical** and **CVSS 3.1 8.6 High**. The record was published 2026-12-02 at 01:08 UTC. NVD has not scored it.

`validateUrl` and `validateResolvedIp` in `src/Fetcher.ts` relied on `private-ip` 3.0.2. The URL parser rewrites an IPv4-mapped IPv6 address such as `[::ffff:127.0.0.1]` into a hex form that library does not treat as private, so the check lets it through. The same gap covers trailing-dot `localhost.` and `*.localhost` names, and ranges the library misses. Someone who can choose the URL passed to a fetch tool reads the response from a loopback service, an internal host, or a cloud metadata address. **1.1.0 through 1.1.2** are affected. **1.2.0** replaces the check. This is not CVE-2025-65513, which the advisory says covered 1.0.2 and earlier, before this parsing existed.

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
| First report | 2026-05-23; time unknown | The advisory credits the first reporter on this date. |
| **Public announcement and fix** | **2026-11-30; time/TZ unknown** | GHSA-rmj9-628v-jcc7. CVSS 3.1 8.6. Fixed in 1.2.0. [Advisory][ghsa] |
| CVE record | 2026-12-02 01:08:29 UTC | VulnCheck is the CNA. CVSS 4.0 9.2. The GitHub advisory names no CVE. [CVE-2026-141591][cve] |

## Detection

The install runs `mcp-fetch-server` **1.1.0, 1.1.1, or 1.1.2**. Reading the installed version changes no state. A version you cannot read is unknown, not safe. A server that no caller can hand a URL to is outside the path the advisory describes.

## Remediation

1. Upgrade `mcp-fetch-server` to **1.2.0 or later** and restart the process that loads it.
2. The advisory names no workaround. Do not pass a caller-supplied URL to a fetch tool until the new version is running.

## Verification

- The installed version is 1.2.0 or later.
- Do not point the tool at a metadata address to test it.

## Compromise response

The advisory does not report exploitation. The upgrade does not show whether a fetch already reached an internal address. Review what the server could reach, and rotate a credential that lived at an address the tool could read.

## Sources

- [GHSA-rmj9-628v-jcc7][ghsa] — published 2026-11-30. GitHub rates it CVSS 3.1 8.6. Affected 1.1.0 through 1.1.2, fixed in 1.2.0. The advisory names no CVE. CWE-918.
- [CVE-2026-141591][cve] — published 2026-12-02 01:08:29 UTC. VulnCheck is the CNA. CVSS 4.0 9.2 and CVSS 3.1 8.6.
- [v1.2.0](https://github.com/zcaceres/fetch-mcp/releases/tag/v1.2.0) — the release the advisory names.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Not listed.

[ghsa]: https://github.com/zcaceres/fetch-mcp/security/advisories/GHSA-rmj9-628v-jcc7
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-141591
