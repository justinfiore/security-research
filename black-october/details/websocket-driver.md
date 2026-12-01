# websocket-driver: a short frame duplicates a message or crashes the server

**Last updated:** 2026-12-01 (America/New_York)

[Main websocket-driver summary](../black-october-2026.md#websocket-driver-a-short-frame-duplicates-a-message-or-crashes-the-server) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-17 James Coglan published two advisories for the same parser bug in the Faye `websocket-driver` libraries. GitHub, the CNA, rates both **CVSS 3.1 9.1 Critical**. The vector on both records is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H`. NVD has not scored them.

The libraries still parse the pre-RFC WebSocket drafts, `draft75` and `draft76`. A client that has not logged in opens one of those connections and sends a short byte sequence. The parser emits one received message twice, or throws and crashes the process. The advisory's example is three bytes, `80 01 ff`. No draft option has to be turned on: the handshake headers alone are enough for the old parser to run.

[CVE-2026-140004](https://www.cve.org/CVERecord?id=CVE-2026-140004) is the Node package, affected below **0.8.0** and fixed in **0.8.0**. [CVE-2026-140016](https://www.cve.org/CVERecord?id=CVE-2026-140016) is the Ruby gem, affected below **0.9.0** and fixed in **0.9.0**. Both fixes also turn the draft parsers off unless the application asks for them: `allowDrafts: true` in Node, `allow_drafts: true` in Ruby. A server that only speaks the finished protocol rejects the connection as a bad request. The records were published 2026-11-30.

A process is inside this only when it uses the library to accept WebSocket connections. A client that only connects outward is outside the claim. The advisory does not report exploitation.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01) for either CVE. The advisories do not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Advisories published** | **2026-11-17; time/TZ unknown** | GHSA-v36f-rjg3-3v46 (Node) and GHSA-pf93-24xc-xgxc (Ruby), by jcoglan. Both Critical, CVSS 3.1 9.1. [Node][node] |
| **CVE records** | **2026-11-30; time unknown** | GitHub is the CNA. NVD has not scored either. |

## Detection

Read the installed version. On Node, `websocket-driver` **below 0.8.0** is affected. On Ruby, the `websocket-driver` gem **below 0.9.0** is affected. A lockfile that is not what the running process loaded is not the running copy. An application that uses the library only as a WebSocket client is outside the claim. Reading the version changes no state.

## Remediation

1. Upgrade the Node package to **0.8.0 or later**, and the Ruby gem to **0.9.0 or later**, and restart the process that accepts connections. Leave the draft parsers off unless a client you still support needs them.
2. The advisory names no workaround other than the upgrade.

## Verification

- The running Node package is 0.8.0 or later, or the running Ruby gem is 0.9.0 or later.
- Do not send the three-byte frame to a server to test it.

## Compromise response

The advisories do not report exploitation. The crash is a denial of service, and the duplicated message is the server acting on one frame twice. The upgrade does not show whether a frame already arrived. Review the process log for crashes in the WebSocket handler, and review any action the server took because of a message it received twice.

## Sources

- [GHSA-v36f-rjg3-3v46][node] — Node, published 2026-11-17. Critical, CVSS 3.1 9.1. Affected below 0.8.0, fixed in 0.8.0. CVE-2026-140004. Drafts off unless `allowDrafts: true`.
- [GHSA-pf93-24xc-xgxc][ruby] — Ruby, published 2026-11-17. Critical, CVSS 3.1 9.1. Affected below 0.9.0, fixed in 0.9.0. CVE-2026-140016. Drafts off unless `allow_drafts: true`.
- [CVE-2026-140004](https://www.cve.org/CVERecord?id=CVE-2026-140004) and [CVE-2026-140016](https://www.cve.org/CVERecord?id=CVE-2026-140016) — published 2026-11-30. GitHub is the CNA.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Neither is listed.

[node]: https://github.com/faye/websocket-driver-node/security/advisories/GHSA-v36f-rjg3-3v46
[ruby]: https://github.com/faye/websocket-driver-ruby/security/advisories/GHSA-pf93-24xc-xgxc
