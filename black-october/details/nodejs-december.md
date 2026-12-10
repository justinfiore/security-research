# Node.js: December security releases

**Last updated:** 2026-12-10 (America/New_York)

[Main Node.js summary](../black-october-2026.md#nodejs-december-security-releases) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

The [Node.js project][advisory] rates four issues **High**: HTTP/2 file-response denial of service, mTLS client impersonation, IPv6 server impersonation, and crypto parsing denial of service. Applicability depends on the application and configuration, not just the runtime version. OpenJS, the CNA, assigns these CVSS 3.0 scores:

| Issue | OpenJS score and vector | Conditions and impact |
|---|---|---|
| [CVE-2026-143941](https://www.cve.org/CVERecord?id=CVE-2026-143941) | 7.5 High `CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H` | An unauthenticated HTTP/2 client resets a `stream.respondWithFD()` stream while a file read is pending; garbage collection can free the request before libuv completes it, crashing the process. The project says this works with default settings over TLS and cleartext HTTP/2. |
| [CVE-2026-143942](https://www.cve.org/CVERecord?id=CVE-2026-143942) | 7.5 High `CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` | On a server using `requestCert`, `ca`, and `rejectUnauthorized: false`, an application authenticating by `socket.authorized` and certificate identity can accept a substituted untrusted identity after TLS 1.2 renegotiation. The attacker must initially connect with a certificate issued by the trusted CA. |
| [CVE-2026-143943](https://www.cve.org/CVERecord?id=CVE-2026-143943) | 7.4 High `CVSS:3.0/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N` | An incomplete fix for [CVE-2026-106072](https://www.cve.org/CVERecord?id=CVE-2026-106072) allows a bracketed IPv6 hostname passed to `https.request()` or `tls.connect()` to match a DNS SAN instead of an IP SAN. An attacker able to present a suitable certificate, typically from an internal CA, can impersonate the server and read or modify traffic; the correct IP SAN can also be rejected. |
| [CVE-2026-143948](https://www.cve.org/CVERecord?id=CVE-2026-143948) | 7.5 High `CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H` | Untrusted PEM public key or certificate data with encryption headers passed to affected crypto APIs can cause OpenSSL to synchronously prompt for a pass phrase. An idle stdin pipe or attached terminal/console can block the event loop; `try/catch` cannot interrupt the blocking read. |

For each of these CVEs the [CNA records][cna] list affected versions from `0.0.0` before `22.24.0`, from `23.0.0` before `24.24.0`, and from `25.0.0` before `26.15.0`, with default status unaffected. The project specifically identifies 22.x, 24.x and 26.x, and warns that end-of-life versions are affected by security releases. The December releases also address other issues and dependencies; this guide covers the four High issues, not the full release.

**CISA KEV:** Not listed (catalog 2026.12.09, checked 2026-12-10) for [CVE-2026-143941](https://www.cve.org/CVERecord?id=CVE-2026-143941), [CVE-2026-143942](https://www.cve.org/CVERecord?id=CVE-2026-143942), [CVE-2026-143943](https://www.cve.org/CVERecord?id=CVE-2026-143943), or [CVE-2026-143948](https://www.cve.org/CVERecord?id=CVE-2026-143948). The project advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery or report | Unknown | The reviewed project and CNA sources do not establish dates. |
| Public security announcement | 2026-12-09; time/TZ unknown | [Node.js advisory][advisory]. |
| Branch fixes available | 2026-12-09; time/TZ unknown | [22.24.0][v22], [24.24.0][v24], and [26.15.0][v26] release posts each list all four fixes. |
| CNA records published | 2026-12-09, 11:06:34.821–11:18:17.301 UTC | First to last of the four records; publication is distinct from private reporting. [CNA records][cna] |
| Last updated | 2026-12-10 (America/New_York) | New guide. |

## Detection

- Inventory the Node executable actually used by each service, container, image and bundled product. `node --version` identifies only the executable invoked; compare its branch and version with the ranges above. Vendor backports may require package-specific verification.
- Inspect HTTP/2 servers for reachable `respondWithFD()` file responses; inspect TLS server configuration and client-certificate authorization for the renegotiation conditions above; and inspect TLS clients for bracketed IPv6 hostnames passed to identity checks.
- Find places where untrusted `PUBLIC KEY`, `RSA PUBLIC KEY` or `CERTIFICATE` PEM data reaches `crypto.createPublicKey()`, `crypto.verify()`, `Verify#verify()`, `crypto.publicEncrypt()`, `crypto.publicDecrypt()` or `crypto.encapsulate()`. Check stdin/terminal configuration as well as input reachability.
- Review crash and restart records, HTTP/2 resets, stalled processes, authentication and TLS logs for relevant anomalies. These are investigation leads, not specific indicators of exploitation; missing logs or anomalies do not establish that exploitation did not occur.

## Remediation

1. Upgrade 22.x to **22.24.0 or later**, 24.x to **24.24.0 or later**, and 26.x to **26.15.0 or later** on the respective branch. The three release posts explicitly list all four fixes. For unsupported branches move to a supported fixed release, or confirm a supported vendor backport; do not assume a version string alone proves a backport.
2. Rebuild and redeploy images and upgrade embedded runtimes separately; restart every affected process so it runs the fixed binary. The advisory specifies no issue-specific workaround. Restricting untrusted input or exposure may reduce risk but is not a substitute for patching.
3. Test application behavior before rollout and ensure rollback does not silently restore an unpatched runtime. Patching does not establish whether prior impersonation or disruption occurred.

## Verification

- Inspect the executable and package or image actually running after restart, and confirm its fixed branch version or vendor-documented backport; a shell's `node --version` alone is insufficient for another process.
- Use existing benign HTTP/2 file-serving, certificate authentication, IPv6 TLS connection and public-key parsing tests appropriate to the deployment. Verify legitimate identities and requests still work. Do not send exploit probes to production.

## Compromise response

Preserve relevant logs, crash data, deployed artifacts and configuration before investigation. Review exposed HTTP/2 and crypto services for disruption, and investigate suspicious client-certificate use or unexpected TLS peers where the relevant conditions existed. If evidence suggests impersonation or traffic exposure, follow incident procedures to assess affected identities, data and credentials and rotate or revoke them as appropriate. The advisory provides no specific compromise indicators; lack of evidence is not proof of absence.

## Sources

- [Node.js December 9 security advisory][advisory] — project severity, conditions, impact and supported release lines.
- OpenJS CNA records: [CVE-2026-143941][cna941], [CVE-2026-143942][cna942], [CVE-2026-143943][cna943], [CVE-2026-143948][cna948] — scores, affected ranges and publication timestamps. [OpenJS advisory index][cna].
- Node.js release notes: [22.24.0][v22], [24.24.0][v24], [26.15.0][v26] — branch-specific fixes.
- [CISA KEV JSON feed][kev] — status checked against the supplied catalog snapshot, version 2026.12.09, released 2026-12-09 20:16:27.4496 UTC; the linked live feed may subsequently change.

[advisory]: https://nodejs.org/en/blog/vulnerability/december-2026-security-releases
[cna]: https://cna.openjsf.org/security-advisories.html
[cna941]: https://cveawg.mitre.org/api/cve/CVE-2026-143941
[cna942]: https://cveawg.mitre.org/api/cve/CVE-2026-143942
[cna943]: https://cveawg.mitre.org/api/cve/CVE-2026-143943
[cna948]: https://cveawg.mitre.org/api/cve/CVE-2026-143948
[v22]: https://nodejs.org/en/blog/release/v22.24.0/
[v24]: https://nodejs.org/en/blog/release/v24.24.0/
[v26]: https://nodejs.org/en/blog/release/v26.15.0/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
