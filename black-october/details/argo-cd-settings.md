# Argo CD: unauthenticated settings endpoint disclosure

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2024-37152](https://www.cve.org/CVERecord?id=CVE-2024-37152) exposes the Argo CD `/api/v1/settings` endpoint without authentication.** GitHub, acting as CNA, rates it CVSS 3.1 5.3 Medium (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N`); NVD rates the same issue 7.5 High. The Argo Project advisory says sensitive settings are hidden except `passwordPattern`, while its impact statement cautions that the endpoint can disclose configuration and internal-network information. The vulnerable maintained lines are 2.9.3–2.9.16, 2.10.0–2.10.11, and 2.11.0–2.11.2. [Argo Project advisory][advisory] [CVE record][cve]

**CISA KEV:** Listed — added 2026-12-16, federal due date 2026-12-19. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Argo Project advisory and fixes | 2024-06-06; time/TZ unknown | GitHub Security Advisory published the affected build and fixed releases. [Advisory][advisory] |
| CVE published | 2024-06-06 15:33:29 UTC | GitHub CNA record. [CVE record][cve] |
| CISA KEV addition | 2026-12-16 | Federal due date 2026-12-19. [KEV feed][kev] |

## Detection

1. Inventory every self-managed Argo CD server, including clusters reached through an ingress, load balancer, or API gateway. Record the server image or package version, not only the CLI client version.
2. Compare the server with the affected ranges: 2.9.3–2.9.16, 2.10.0–2.10.11, and 2.11.0–2.11.2. The advisory's first affected build is `v2.9.3+6eba5be`; versions outside the stated maintained ranges require vendor support rather than an assumption of safety.
3. Identify who can reach the API endpoint through every proxy and ingress. The endpoint's missing authentication means public reachability materially changes exposure.
4. Preserve reverse-proxy and Argo CD API logs before changes. The project has not published a request signature or compromise indicator; absence of a log entry is not proof that the endpoint was not read.

## Remediation

1. Upgrade Argo CD server to **2.11.3**, **2.10.12**, or **2.9.17**, or a later release on the supported train you operate. Redeploy the server workload so the fixed image is running.
2. Until every server is upgraded, restrict the API to the intended administrators and automation networks. This reduces exposure but does not correct the missing authentication.
3. Do not expose a server only through an unauthenticated proxy rule as a workaround. Confirm proxy and ingress policies continue to require the intended authentication.

## Verification

- Confirm the live `argocd-server` deployment runs a patched image or package on every replica.
- Confirm ordinary administrator and automation access still works through the normal ingress path.
- Confirm the API is reachable only from intended networks and authentication boundaries. Do not query the vulnerable endpoint without authentication as a production test.

## Compromise response

- Preserve API, ingress, and identity-provider logs if an affected server was reachable by untrusted users before the update.
- Review exposed settings for internal names, repository endpoints, and security configuration that could aid follow-on access. The advisory does not establish that secrets other than the stated endpoint data are exposed.
- Rotate credentials only where investigation shows they were disclosed or are otherwise at risk; upgrading removes the endpoint flaw but cannot retract data already read.

## Sources

- [Argo Project GitHub Security Advisory][advisory] — endpoint, affected build, fixed releases, CNA score, and impact statement.
- [Fix commit][commit] — project patch referenced by the advisory.
- [CVE record][cve] and [NVD record][nvd] — GitHub CNA record, affected ranges, and NVD's distinct 7.5 High score.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16; listing and federal due dates.

[advisory]: https://github.com/argoproj/argo-cd/security/advisories/GHSA-87p9-x75h-p4j2
[commit]: https://github.com/argoproj/argo-cd/commit/256d90178b11b04bc8174d08d7b663a2a7b1771b
[cve]: https://www.cve.org/CVERecord?id=CVE-2024-37152
[nvd]: https://nvd.nist.gov/vuln/detail/CVE-2024-37152
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
