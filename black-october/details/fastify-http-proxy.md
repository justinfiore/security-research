# Fastify HTTP proxy: a route parameter rewrites the upstream path

**Last updated:** 2026-12-12 (America/New_York)

[Main Fastify summary](../black-october-2026.md#fastify-http-proxy-a-route-parameter-rewrites-the-upstream-path) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

`@fastify/http-proxy` **9.0.0 through 11.6.5** substitutes a URL-decoded route parameter into `rewritePrefix` and does not re-encode it. An application that uses a parameterized `prefix` and `rewritePrefix` to pin clients to one upstream path can be made to request a different path. A parameter containing an encoded `/` plus `#` or `?` becomes a real separator, and the suffix `rewritePrefix` was supposed to enforce is dropped. The advisory's example is a request to `/tenants/admin%2fmaster-keys%23/public-avatar` forwarded as `GET /admin/master-keys`. OpenJS scores it **CVSS 3.1 9.1 Critical**. The fix is **11.6.6**. There is no workaround. [Advisory][ghsa] [CVE][cve]

Applications that do not use a parameterized `prefix` together with `rewritePrefix` are outside the path the advisory describes.

Three additional **High (CVSS 3.1 7.5)** WebSocket denial-of-service advisories affect applications with `websocket: true` and are fixed in **11.6.10**:

- **CVE-2026-129500** / [GHSA-q659-79j2-32h5][ws-unhandled] affects **9.0.0 through 11.6.9**. An error such as a client reset during Fastify routing can be unhandled before `ws` takes the upgrade socket, terminating Node.js. Cleartext HTTP/1 listeners are affected; TLS listeners are not.
- **CVE-2026-130647** / [GHSA-6fhg-8r33-fcww][ws-pipelined] affects **9.0.0 through 11.6.9**. A WebSocket upgrade pipelined behind an HTTP response can leave an unhandled socket error that crashes the process. Before 11.6.4, the pipelined upgrade itself can throw; from 11.6.4, the reset path affects cleartext HTTP/1 only.
- **CVE-2026-129502** / [GHSA-29w6-p7r8-xmf9][ws-fragment] affects **9.4.0 through 11.6.9**. A URL fragment, or another invalid URL reference accepted by the router, can leave an upgraded socket without an error handler; a subsequent frame crashes the process.

Each is unauthenticated and repeatable. The first two have a TLS-termination workaround only in the cases described by their advisories; the third has no workaround. Upgrade rather than relying on a deployment workaround.

**CISA KEV:** CVE-2026-120213 and the three WebSocket CVEs above are not listed (catalog 2026.12.11, checked 2026-12-12). The advisories do not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private report | Unknown | The advisory says the report was submitted with AI assistance. It does not name a finder. [Advisory][ghsa] |
| Public advisory | 2026-11-02 08:55 UTC | GHSA-h3vp-4jfr-v364, Critical 9.1. Patched in 11.6.6. [Advisory][ghsa] |
| CVE record published | 2026-11-02 11:17 UTC | OpenJS CNA, via NVD. [NVD][nvd] |
| WebSocket DoS advisories published | 2026-11-19 | GHSA-q659-79j2-32h5, GHSA-6fhg-8r33-fcww, and GHSA-29w6-p7r8-xmf9; all High 7.5 and fixed in 11.6.10. [Advisories][ws-unhandled] |

## Detection

Read the installed version without starting the app:

```sh
npm ls @fastify/http-proxy --all
```

**9.0.0 through 11.6.5** are affected by the path-rewrite issue. **9.0.0 through 11.6.9** are affected by the unhandled-error and pipelined-upgrade WebSocket issues; the URL-fragment issue begins at **9.4.0**. Below 9.0.0 is outside all four ranges. Then search your route registration for `prefix` containing a parameter and a `rewritePrefix`, and for `websocket: true`. A proxy with neither configuration is outside the described paths.

## Remediation

1. Upgrade `@fastify/http-proxy` to **11.6.10 or later** and restart the process.
2. Do not keep a parameterized prefix in front of an upstream you need to isolate. The path-rewrite and URL-fragment advisories have no workaround; use the documented TLS workarounds for the two remaining WebSocket issues only as a temporary mitigation.

## Verification

- `npm ls @fastify/http-proxy` reports 11.6.10 or later in the tree you deploy.
- A normal request through the proxy still reaches the upstream path you configured. Do not send an encoded slash to test this.

## Compromise response

If a parameterized proxy was reachable on an affected version, the upstream saw whatever path the parameter decoded to, as the proxy's own credentials.

- Review upstream access logs for paths outside the prefix you intended.
- If the upstream authorized the proxy rather than the caller, treat that credential as the one that made the request.

## Sources

- [GHSA-h3vp-4jfr-v364][ghsa] — OpenJS, CVSS 3.1 9.1, published 2026-11-02 08:55 UTC. Affected 9.0.0 through 11.6.5. Fixed in 11.6.6.
- [CVE-2026-120213][cve] — OpenJS CNA.
- [NVD][nvd] — published 2026-11-02.
- [GHSA-q659-79j2-32h5][ws-unhandled] / CVE-2026-129500 — High 7.5 WebSocket upgrade-socket error; affected 9.0.0 through 11.6.9, fixed in 11.6.10.
- [GHSA-6fhg-8r33-fcww][ws-pipelined] / CVE-2026-130647 — High 7.5 pipelined WebSocket upgrade; affected 9.0.0 through 11.6.9, fixed in 11.6.10.
- [GHSA-29w6-p7r8-xmf9][ws-fragment] / CVE-2026-129502 — High 7.5 URL-fragment WebSocket upgrade; affected 9.4.0 through 11.6.9, fixed in 11.6.10.
- [CISA KEV JSON feed][kev] — catalog 2026.12.11, not listed.

[ghsa]: https://github.com/fastify/fastify-http-proxy/security/advisories/GHSA-h3vp-4jfr-v364
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-120213
[nvd]: https://nvd.nist.gov/vuln/detail/CVE-2026-120213
[ws-unhandled]: https://github.com/fastify/fastify-http-proxy/security/advisories/GHSA-q659-79j2-32h5
[ws-pipelined]: https://github.com/fastify/fastify-http-proxy/security/advisories/GHSA-6fhg-8r33-fcww
[ws-fragment]: https://github.com/fastify/fastify-http-proxy/security/advisories/GHSA-29w6-p7r8-xmf9
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
