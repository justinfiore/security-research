# gRPC Python AsyncIO: invalid method names can corrupt memory or stop new RPCs

**Last updated:** 2026-12-21 (America/New_York)

[Main gRPC Python AsyncIO summary](../black-october-2026.md#grpc-python-asyncio-server-invalid-method-names-can-corrupt-memory-or-stop-new-rpcs) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

GitHub rates [CVE-2026-149818](https://www.cve.org/CVERecord?id=CVE-2026-149818) **CVSS 4.0 9.2 Critical** (`CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`) in the Python `grpcio` package. It affects only Python AsyncIO servers created with `grpc.aio`; synchronous `grpc.server()` servers and synchronous or AsyncIO clients are not affected. The affected release ranges are **>= 1.84.0, < 1.84.5**, **>= 1.85.0, < 1.85.5**, and **1.86.0**.

A client that can connect to an affected server can send an HTTP/2 request whose `:path` method name is not valid UTF-8. The request is processed before server interceptors or handlers, including application authentication. All affected AsyncIO servers then stop accepting new RPCs until restarted. A server with at least one registered method can also reach a use-after-free; combined with other attacker-held RPCs, this can corrupt memory and lead to remote code execution. The advisory documents a demonstrated attack, but the CISA ADP SSVC assessment records exploitation as `none`; neither statement establishes known in-the-wild exploitation.

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-21). The advisory documents a demonstrated attack, while CISA ADP SSVC records exploitation as `none`. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory and scope](#inventory-and-scope)
  - [Indicators](#indicators)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private discovery | Unknown | The advisory credits OpenAI Codex Security—Khai Tran, and says Damian Zgoda first identified the use-after-free, but does not publish a private-report date. [GHSA][ghsa] |
| Fixed releases 1.85.5 and 1.86.1 | 2026-12-14; time/TZ unknown | The two releases include the Python AsyncIO fix. [1.85.5 release][release-1855] [1.86.1 release][release-1861] |
| Fix committed | 2026-12-14; time/TZ unknown | Upstream commit `2bed7b3` cleans up server callback references and string decoding. [Fix commit][fix] |
| Fixed release 1.84.5 and public advisory | 2026-12-15; time/TZ unknown | GitHub published GHSA-7cp4-9h55-9589 and released the 1.84 branch fix. [GHSA][ghsa] [1.84.5 release][release-1845] |
| CVE record published | 2026-12-16; time/TZ unknown | Google LLC's CNA record gives CVSS 4.0 9.2 and the three affected ranges. [CVE record][cve] |
| CISA KEV | Not listed (catalog 2026.12.18, checked 2026-12-21) | CISA ADP SSVC records exploitation as `none`; the GHSA separately documents a demonstrated attack. [KEV][kev] [CVE record][cve] [GHSA][ghsa] |
| **Last updated** | **2026-12-21 (America/New_York)** | KEV status checked against catalog 2026.12.18; fixed release floors remain 1.84.5, 1.85.5, and 1.86.1. |

## Detection

### Inventory and scope

Inventory the installed `grpcio` distribution without importing application code:

```sh
python3 -I -S -c 'from importlib.metadata import version; print(version("grpcio"))'
```

An installation is within the documented affected ranges when it is 1.84.0 through 1.84.4, 1.85.0 through 1.85.4, or 1.86.0. A version alone does not establish exposure: the affected server path requires a Python AsyncIO server created with `grpc.aio`, not a synchronous `grpc.server()` server or a client.

For the memory-corruption path, inspect generated `*_pb2_grpc.py` code and application setup for registered methods:

```sh
rg -n 'grpc\.aio|add_registered_method_handlers' /PATH/TO/APPLICATION
```

The advisory says generated service code from `grpcio-tools` 1.64.0 or later calls `add_registered_method_handlers`, as do `grpcio-health-checking` and `grpcio-reflection` 1.64.0 or later. Registered methods determine whether the use-after-free is reachable; every affected `grpc.aio` server is in scope for denial of service.

### Indicators

Review server logs for a `UnicodeDecodeError` containing `'utf-8' codec can't decode byte ...`, abrupt refusal of new RPCs, and a process that remains alive while `wait_for_termination()` does not return. Correlate those events with HTTP/2 connections and RPCs that remained open. The project supplies no IOCs or request signature suitable for attributing activity to this CVE. No matching log line, no visible process failure, or no registered-method call does not prove that no malformed request was received.

## Remediation

1. Upgrade `grpcio` to **1.84.5**, **1.85.5**, or **1.86.1** according to the supported release line, rebuild deployed artifacts, and restart every affected AsyncIO server. The releases identify this CVE as fixed.
2. Until the update is deployed, permit only trusted clients to connect to the gRPC port. The advisory recommends mutual TLS with `grpc.ssl_server_credentials(..., require_client_auth=True)` or a firewall/network policy. Application-level authentication in an interceptor or handler is not a reliable mitigation because the malformed request reaches the vulnerable path first.
3. Confirm the selected release is present in the running environment after redeployment. **Rollback caution:** do not roll back to 1.84.0–1.84.4, 1.85.0–1.85.4, or 1.86.0.

## Verification

- From the running artifact, confirm `grpcio` is 1.84.5 or later on the 1.84 branch, 1.85.5 or later on the 1.85 branch, or 1.86.1 or later on the 1.86 branch.
- Confirm each deployed AsyncIO server was restarted or replaced, rather than only updating a build dependency or image layer.
- Exercise a normal authenticated RPC from an authorized test client. Do not send an invalid UTF-8 HTTP/2 `:path` request to a production service to test this issue.

## Compromise response

If logs show the exception or an unexpected loss of new RPC handling, preserve server, proxy, and network logs before restarting or rebuilding. Review connections and concurrent long-lived RPCs around the event, especially on servers with registered methods. Treat the event as a potential denial of service and investigate for unauthorized application actions or process behavior; the exception alone does not prove code execution. If investigation confirms unauthorized code execution, rebuild the affected workload from known-good artifacts and rotate secrets the process could access.

## Sources

- [GHSA-7cp4-9h55-9589][ghsa] — GitHub advisory, published 2026-12-15: CVSS 4.0 9.2 Critical, AsyncIO-only scope, attack conditions, demonstrated attack, affected and fixed versions, and mitigations.
- [CVE-2026-149818][cve] — Google LLC CNA record: CVSS vector, affected ranges, scope, and the CISA ADP SSVC assessment.
- [grpcio 1.84.5][release-1845], [1.85.5][release-1855], and [1.86.1][release-1861] — upstream release notes identify the Python AsyncIO fix for this CVE.
- [Fix commit `2bed7b3`][fix] — upstream patch referenced by the GHSA and CVE record.
- [CISA KEV JSON][kev] — catalog 2026.12.18, checked 2026-12-21; CVE-2026-149818 is not listed.

[ghsa]: https://github.com/grpc/grpc/security/advisories/GHSA-7cp4-9h55-9589
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-149818
[release-1845]: https://github.com/grpc/grpc/releases/tag/v1.84.5
[release-1855]: https://github.com/grpc/grpc/releases/tag/v1.85.5
[release-1861]: https://github.com/grpc/grpc/releases/tag/v1.86.1
[fix]: https://github.com/grpc/grpc/commit/2bed7b30629f078bd24d29658aef6d585d754b30
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
