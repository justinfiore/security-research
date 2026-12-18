# Node.js: JSON.parse() corrupts memory after rejecting malformed input

**Last updated:** 2026-12-18 (America/New_York)

[Main Node.js summary](../black-october-2026.md#nodejs-jsonparse-corrupts-memory-after-rejecting-malformed-input) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-143945](https://www.cve.org/CVERecord?id=CVE-2026-143945) is a use-after-free in V8's JSON parser. OpenJS Foundation, the CNA, rates it **CVSS 3.0 9.8 Critical** (`CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). When `JSON.parse()` rejects certain deeply nested malformed documents in Node.js 26, it throws `SyntaxError` but leaves the process with corrupted memory. Catching that exception, including through a framework JSON body parser, does not protect the process. A remote unauthenticated attacker who can send JSON can crash it; the Node.js project also reproduced server-side code execution against an official 26.15.0 binary.

The Node.js advisory says **26.0.0 through 26.15.0** are affected and **26.15.1** fixes them. It also says affected 27 alpha releases through **27.0.0-alpha.0.3.0** are fixed in **27.0.0-alpha.0.4.0**. Node.js 22 and 24 are not affected. The CVE record's affected range covers the 26.x line only.

The reported code-execution exploit needed an endpoint that echoed parsed JSON in the response, the exact binary it was written for, and a direct connection to Node.js. The project found that exploit did not work through nginx, but says this is not a guarantee: applications behind nginx can still be crashed and other exploitation methods may exist. The only vendor-supported fix is upgrading.

**CISA KEV:** Not listed (catalog 2026.12.09, checked 2026-12-18). The Node.js advisory documents a reported and reproduced exploit, but does not say it was used in the wild. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery or report | Unknown | The reviewed primary sources do not establish a date. |
| Fixed releases | 2026-12-17; time/TZ unknown | Node.js published [26.15.1][v26] and [27.0.0-alpha.0.4.0][v27], each including the V8 cherry-pick cited by the advisory. |
| Public advisory and CVE record | 2026-12-17; time/TZ unknown | Node.js published its [advisory][advisory]; OpenJS published the [CVE record][cve]. |
| CISA KEV | Not listed (catalog 2026.12.09, checked 2026-12-18) | [KEV feed][kev]. |
| Last updated | 2026-12-18 (America/New_York) | New guide. |

## Detection

Inventory the Node executable actually used by every service, container image, bundled product, and build worker:

```sh
node --version
```

Any **v26.x.x below v26.15.1** is affected. An affected 27 alpha is below **v27.0.0-alpha.0.4.0**. Node.js says 22.x and 24.x are not affected. The command identifies only the executable invoked; confirm the binary a deployed process actually runs, rather than relying on a shell's `PATH`, a manifest, or a lockfile.

Identify endpoints and message-consumer paths that parse attacker-controlled JSON, including framework body parsers. An exposed path makes the denial-of-service condition relevant; an endpoint that sends parsed data back in its response matches a condition from the reported code-execution exploit. Do not submit malformed nested JSON to a production service to test this.

Review crash reports, service restarts, and request logs for unexpected parser failures or malformed JSON near an interruption. The advisory supplies no payload, indicator, or log signature that confirms exploitation. Missing logs or errors do not establish that an affected process was not targeted.

## Remediation

1. Upgrade every Node.js 26 deployment to **26.15.1 or later**. If using the 27 alpha line, use **27.0.0-alpha.0.4.0 or later**. Node.js 22 and 24 require no action for this CVE.
2. Rebuild and redeploy container images and upgrade bundled runtimes separately, then restart every process that loaded an older Node binary. Updating the system `node` does not change a running process or an already-built image.
3. Do not treat `try`/`catch`, a framework body parser, a reverse proxy, or request filtering as a complete mitigation. The project says catching the error does not help, and nginx stopped only the reported code-execution exploit, not the crash. Upgrading is the only fix the advisory names.
4. Test normal JSON request handling under change control before broad rollout. Retain a recovery plan that does not restore an affected runtime.

## Verification

- Confirm the binary used by each restarted Node.js 26 process reports **v26.15.1 or later**, or that a 27 alpha process reports **v27.0.0-alpha.0.4.0 or later**. Verify the deployed artifact, image digest, or vendor-documented backport where applicable.
- Exercise existing benign JSON-handling health checks or application tests after deployment. Do not use malformed nested JSON or a code-execution payload as a production verification method.

## Compromise response

The advisory establishes a crash and a reproduced code-execution exploit under stated conditions, but supplies no compromise indicators and does not report use in the wild. Preserve relevant application, proxy, process, crash, and deployment logs before cleanup. If an affected public JSON endpoint had unexplained crashes or suspicious activity, follow incident procedures to investigate the Node process and its reachable credentials, secrets, and downstream systems. Patch and restart first, but do not treat that as proof that a prior process was not compromised.

## Sources

- [Node.js JSON.parse vulnerability advisory][advisory] — affected versions, impact, reported exploit conditions, and recommended upgrade.
- [CVE-2026-143945][cve] — OpenJS CNA record, CVSS 3.0 9.8 vector, CWE-416, 26.x range, and publication date.
- [Node.js 26.15.1 release notes][v26] and [27.0.0-alpha.0.4.0 release notes][v27] — published fixed releases and V8 cherry-pick `c00d450dc609`.
- [CISA KEV JSON feed][kev] — catalog 2026.12.09, checked 2026-12-18; no CVE-2026-143945 entry.

[advisory]: https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-143945
[v26]: https://nodejs.org/en/blog/release/v26.15.1
[v27]: https://nodejs.org/en/blog/release/v27.0.0-alpha.0.4.0
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
