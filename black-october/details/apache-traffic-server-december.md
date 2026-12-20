# Apache Traffic Server: December 2026 request smuggling and ACL fixes

**Last updated:** 2026-12-19 (America/New_York)

[Main Traffic Server summary](../black-october-2026.md#apache-traffic-server-december-fixes-close-request-smuggling-and-acl-bypasses) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Apache Traffic Server (ATS) **9.2.17** and **10.2.2** fix 39 vulnerabilities. This guide tracks the two Apache Software Foundation (ASF) CNA records rated **CVSS 3.1 10.0 Critical**: [CVE-2026-150577](https://www.cve.org/CVERecord?id=CVE-2026-150577), duplicate `Transfer-Encoding: chunked` fields causing HTTP request smuggling, and [CVE-2026-150543](https://www.cve.org/CVERecord?id=CVE-2026-150543), an IP-based remap ACL fail-open. Apache calls both *Important* in its own release classification and scores them 7.8 High under CVSS 4.0; retain both ratings rather than treating the CVSS 3.1 score as Apache's label.

The same release fixes 37 additional issues, including another request-smuggling bug (CVE-2026-150536, CVSS 3.1 9.3). The fixed-release upgrade is therefore broader than the two CVEs detailed here: use **9.2.17** for the 9.x line or **10.2.2** for any affected 10.x line. Apache explicitly directs 10.1.x users to 10.2.2; there is no 10.1.x fixed release. [Apache advisory][advisory]

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-19) for [CVE-2026-150577](https://www.cve.org/CVERecord?id=CVE-2026-150577) or [CVE-2026-150543](https://www.cve.org/CVERecord?id=CVE-2026-150543). The reviewed Apache sources do not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Affected versions and conditions](#affected-versions-and-conditions)
- [Detection](#detection)
  - [Inventory deployed ATS](#inventory-deployed-ats)
  - [Establish the CVE-2026-150543 ACL condition](#establish-the-cve-2026-150543-acl-condition)
  - [Review requests and proxy telemetry](#review-requests-and-proxy-telemetry)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private discovery/report | Unknown | The public advisory credits Masaori Koshiba for CVE-2026-150577 and Omkhar Arasaratnam, Abraxas Labs, and ASF for CVE-2026-150543, but gives no report dates. [Apache announcement][announcement] |
| Fixed releases | 2026-12-15; time/TZ unknown | Apache's download page lists ATS 9.2.17 (LTS) and 10.2.2 as released that day. [Downloads][downloads] |
| **Public announcement** | **2026-12-16 00:00; timezone not stated** | The ATS announce-list post says the 39 vulnerabilities are fixed in 9.2.17 and 10.2.2. Its displayed timestamp has no timezone, so it is not converted to UTC. [Apache announcement][announcement] |
| CVE records published | 2026-12-17 12:23 UTC | The two CVE.org records list ASF as CNA. [CVE-2026-150577][cve-150577] [CVE-2026-150543][cve-150543] |
| CVE records updated | 2026-12-18 | CISA ADP enrichment updated both CVE records on this date; their ASF CNA containers remain dated 2026-12-17. [CVE-2026-150577][cve-150577] [CVE-2026-150543][cve-150543] |
| CISA KEV check | 2026-12-19 | Neither CVE is in the live catalog version 2026.12.18. [KEV JSON][kev] |
| **Last updated** | **2026-12-19 (America/New_York)** | Added from the Apache primary advisory, release announcement, CNA records, and live KEV feed. |

The Hacker News lead described this release on 2026-12-18. The primary record establishes that the releases were available on 2026-12-15 and that Apache's announce-list message was displayed on 2026-12-16; those are the dates used here rather than treating secondary coverage as the vendor announcement date.

## Affected versions and conditions

| CVE | What fails | Affected versions | Fixed version | Conditions and worst case |
|---|---|---|---|---|
| **[CVE-2026-150577](https://www.cve.org/CVERecord?id=CVE-2026-150577)** | ATS treats two `Transfer-Encoding: chunked` field lines as a request with no body and then parses that body as further requests on the same connection. | 9.2.15–9.2.16; 10.1.4–10.1.5; 10.2.0–10.2.1 | 9.2.17 / 10.2.2 | A network client can send the malformed request; the CNA vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:N`. Request framing disagreement can bypass checks imposed by another hop and send unintended requests to an origin. [CVE record][cve-150577] |
| **[CVE-2026-150543](https://www.cve.org/CVERecord?id=CVE-2026-150543)** | ATS skips IP-based remap ACL rules. | 10.2.0–10.2.1 only | 10.2.2 | The affected instance must select `PLUGIN` through `proxy.config.acl.subjects` **and** no plugin must have set a verified client address. Protected resources behind those remap rules can then be reachable. The CNA vector is the same 10.0 CVSS 3.1 vector above. [CVE record][cve-150543] |

Both records are CWE-444 (inconsistent interpretation of HTTP requests) and CWE-863 (incorrect authorization), respectively. A deployment outside the specific ACL configuration for CVE-2026-150543 is still exposed to CVE-2026-150577 if it runs one of that CVE's affected builds.

## Detection

### Inventory deployed ATS

Run these commands on every host, container image, and appliance that terminates or forwards traffic with ATS. They inspect state only:

```sh
traffic_server --version
traffic_ctl plugin list
traffic_ctl config get proxy.config.acl.subjects
```

`traffic_server --version` is the product-supported version query. `traffic_ctl plugin list` reports globally loaded plugins; it does not list remap-scoped plugins, so also inspect the deployment's `remap.config` and its included configuration. ATS documents `traffic_ctl config get` as reading the current configuration record. For a package-managed deployment, compare the installed package's vendor changelog/advisory instead of inferring exposure from an upstream-looking version alone: distributors can backport fixes. For containers, inspect the image actually running behind the load balancer, including older replicas and rollback images. [traffic_server documentation][traffic-server-doc] [traffic_ctl documentation][traffic-ctl-doc]

The 9.x line is exposed to CVE-2026-150577 only from 9.2.15; earlier 9.x is outside that CVE but can still be affected by other issues in Apache's 39-CVE release. Any 10.1.x deployment named in the table must move to 10.2.2 rather than wait for a 10.1.x patch.

### Establish the CVE-2026-150543 ACL condition

1. Record the effective value of `proxy.config.acl.subjects`. If it is not `PLUGIN`, the exact fail-open condition in the advisory is not met. Do not treat that result as a conclusion for CVE-2026-150577 or the other release CVEs.
2. Inspect `remap.config` for IP-based ACL filters (`@action`, named filters, or activated filters) protecting sensitive map rules. ATS documents that `remap.config` can apply ACL filters to individual remap lines. Also inspect the configured `ip_allow.yaml` path and any management tooling that generates it. [remap ACL documentation][remap-doc] [ip_allow documentation][ip-allow-doc]
3. Identify every global and remap plugin that can set a verified client address, and determine from its actual configuration and source/vendor documentation whether it does so on each relevant request path. `traffic_ctl plugin list` establishes only globally loaded plugins; an empty list does not prove that no remap plugin is active.
4. On a non-production or authorized staging instance, use a client address that the protected rule should deny and confirm it receives the expected denial. Do **not** test access to a production protected resource from an untrusted address merely to prove the bypass.

### Review requests and proxy telemetry

Apache did not publish indicators of compromise or a log signature for either CVE. Preserve load-balancer, CDN, WAF, ATS access/error, and origin logs before rotating them. Investigate, with request IDs and connection timing, requests that contain duplicate `Transfer-Encoding` fields, unexplained origin requests following an apparently bodyless request, unexpected methods or paths at the origin, and successful access to an IP-restricted remap target.

Do not use an absent header match as clearance: an upstream proxy may normalize or discard duplicate fields, ATS access logs may not retain raw request headers, logging may be incomplete, and an attacker can have used a different path. Conversely, a malformed request or an origin 4xx by itself does not establish smuggling or compromise. Do not replay duplicate-header payloads against production while investigating.

## Remediation

1. Upgrade **ATS 9.x to 9.2.17 or later** and **ATS 10.1.x/10.2.x to 10.2.2 or later**. This is Apache's stated mitigation for both CVEs and all 39 issues. There is no 10.1.x fixed build; plan and test the move to the 10.2 line. Obtain releases from Apache or install a distribution package whose vendor explicitly backports the fixes. [Apache advisory][advisory] [Downloads][downloads]
2. Roll out through a drain/redeploy plan. Replace every image and package instance, then restart or otherwise replace the running `traffic_server` processes; updating a package or an image registry tag alone does not patch workers already handling connections. Keep a tested rollback artifact, but do not roll back to an affected build except to contain a more immediate operational outage.
3. Until replacement is complete, reduce exposure to untrusted clients and use an independently administered front-end proxy/WAF to reject malformed requests with repeated `Transfer-Encoding` fields **before** ATS. Validate that rule with normal application traffic and treat it only as defense in depth: Apache's published remediation is the upgrade, not a WAF rule. For the ACL issue, preserve a separate access-control layer for sensitive origins and restrict their network reachability. Do not change `proxy.config.acl.subjects` or disable a plugin as an emergency workaround without testing the client-address and authorization consequences.
4. After an approved ATS configuration-file change, use `traffic_ctl config reload` and check its result. ATS documents reload as asynchronous; current releases provide a reload status command. A configuration reload is not a substitute for replacing a vulnerable executable. [traffic_ctl documentation][traffic-ctl-doc]

## Verification

- On every running replica, record `traffic_server --version` and confirm **9.2.17+** on the 9.x line or **10.2.2+** on the 10.x line. Correlate that output with the process/container revision actually receiving traffic.
- Confirm all old workers and old replicas have drained or stopped, including autoscaling pools, standby instances, and disaster-recovery images.
- Confirm normal requests, authenticated routes, cache behavior, and ordinary chunked uploads work through the production path. Do not send duplicate `Transfer-Encoding` requests or other exploit probes to production.
- Where remap IP ACLs protect a resource, perform an authorized staging test from an allowed address and a deliberately denied test address. Confirm the protected route remains reachable only as policy intends after upgrade and any configuration reload.
- Review the configuration-reload status and logs after configuration changes. ATS documents that a bad `remap.config` prevents the replacement configuration from loading; do not assume a reload request succeeded merely because it was issued. [remap documentation][remap-doc] [traffic_ctl documentation][traffic-ctl-doc]

## Compromise response

Treat unexplained protected-origin access, cross-user response anomalies, unexpected cache entries, or request sequences consistent with a proxy/origin framing disagreement as an incident lead, not proof that either CVE was exploited. Preserve relevant proxy and origin logs, request IDs, configuration snapshots, package/image digests, and load-balancer connection data before retention expires. Identify whether an unintended request could have reached administrative, metadata, payment, or internal service paths.

If an ACL-protected resource may have been exposed, review its access logs and application audit trail, invalidate affected sessions or credentials as appropriate, and assess data read or changed through the route. If request smuggling may have reached an origin, inspect that origin for unauthorized requests and changes; remediation of ATS does not undo requests already accepted. Rebuild or redeploy hosts if investigation establishes code execution through a separate downstream weakness, and rotate secrets readable by the affected service according to the incident findings.

## Sources

- [Apache Traffic Server December 2026 CVE release][advisory] — primary advisory: all 39 CVEs, Apache classifications, CVSS scores, affected ranges, and fixed releases.
- [Apache Traffic Server announce-list message][announcement] — primary public announcement, displayed 2026-12-16, with mitigation paths and CVSS vectors.
- [Apache Traffic Server downloads][downloads] — primary release availability: 9.2.17 and 10.2.2 released 2026-12-15.
- [CVE-2026-150577 CNA record][cve-150577] — ASF CNA, CWE-444, CVSS 3.1 10.0, range, vector, and reporter.
- [CVE-2026-150543 CNA record][cve-150543] — ASF CNA, CWE-863, CVSS 3.1 10.0, configuration condition, range, vector, and reporters.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, checked 2026-12-19; neither CVE listed.
- [ATS traffic_server documentation][traffic-server-doc], [traffic_ctl documentation][traffic-ctl-doc], [remap ACL documentation][remap-doc], and [ip_allow documentation][ip-allow-doc] — supported inventory, configuration, and reload behavior.

[advisory]: https://trafficserver.apache.org/security-2026-12.html
[announcement]: https://lists.apache.org/thread/cdsdplz88jyroyxxtwsp0c5333tn5xh3
[downloads]: https://trafficserver.apache.org/downloads.html
[cve-150577]: https://www.cve.org/CVERecord?id=CVE-2026-150577
[cve-150543]: https://www.cve.org/CVERecord?id=CVE-2026-150543
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[traffic-server-doc]: https://docs.trafficserver.apache.org/en/latest/appendices/command-line/traffic_server.en.html
[traffic-ctl-doc]: https://docs.trafficserver.apache.org/en/latest/appendices/command-line/traffic_ctl.en.html
[remap-doc]: https://docs.trafficserver.apache.org/en/latest/admin-guide/files/remap.config.en.html
[ip-allow-doc]: https://docs.trafficserver.apache.org/en/latest/admin-guide/files/ip_allow.yaml.en.html
