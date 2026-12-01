# Node.js: cross-spawn runs a command from a batch argument

**Last updated:** 2026-12-01 (America/New_York)

[Main cross-spawn summary](../black-october-2026.md#nodejs-cross-spawn-runs-a-command-from-a-batch-argument) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-28 satazor published [GHSA-ghv9-86vm-4v8m](https://github.com/moxystudio/node-cross-spawn/security/advisories/GHSA-ghv9-86vm-4v8m). GitHub, the CNA, rates [CVE-2026-137199](https://www.cve.org/CVERecord?id=CVE-2026-137199) **CVSS 4.0 9.2 Critical**. The vector is `CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`. NVD published the record on 2026-11-30 and has not scored it. The GitHub Advisory Database entry is 2026-12-01.

On Windows, `cross-spawn` runs a command that is not an `.exe` or `.com`, including a `.bat` or `.cmd`, through `cmd.exe`. A batch file that forwards its arguments with `%*` makes `cmd.exe` parse them a second time. The library only escaped that second parse for an npm cmd-shim inside `node_modules/.bin`. Any other batch file, including `npm.cmd`, a global shim, or a user's own batch file, lets a crafted argument leave its quotes and run a command. Trailing dots or spaces in the command name bypassed the batch-file check, because Windows strips them. `%VAR%` expanded when an environment variable named `VAR^` existed, and `!VAR!` expanded when delayed expansion was enabled in the registry.

An application is inside this only when it passes untrusted input as an argument to a command that `cross-spawn` runs through `cmd.exe` on Windows. Other platforms are not affected. `options.shell` is not affected: the advisory says that mode does not escape the command or its arguments by design. The same releases fix two more flaws GitHub rates High, not Critical: [CVE-2026-137198](https://www.cve.org/CVERecord?id=CVE-2026-137198) is CVSS 4.0 8.3, and [CVE-2026-137197](https://www.cve.org/CVERecord?id=CVE-2026-137197) is CVSS 3.1 8.1. This guide tracks the Critical one.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). The advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Advisory published** | **2026-11-28; time/TZ unknown** | GHSA-ghv9-86vm-4v8m, by satazor. Critical, CVSS 4.0 9.2. [Advisory][ghsa] |
| **CVE record** | **2026-11-30 21:17:25 UTC** | NVD published CVE-2026-137199. GitHub is the CNA. |
| GitHub Advisory Database | 2026-12-01 02:58:48 UTC | The reviewed advisory entry. Patched in 7.1.0 and 6.0.7. |

## Detection

Read the installed `cross-spawn` version. **Below 6.0.7**, and **7.0.0 through 7.0.6**, are inside the range. **6.0.7 and later on the 6.x line**, and **7.1.0 and later**, are the patched versions. A lockfile that is not what `node_modules` contains is not the running copy. Linux, macOS, and a call that sets `options.shell` are outside the claim. Reading the version changes no state.

## Remediation

1. Upgrade `cross-spawn` to **7.1.0 or later**, or to **6.0.7 or later** on the 6.x line, and redeploy. The advisory says some batch files still cannot be escaped, including one that uses `%~1` unquoted. The README section "Windows argument escaping" is the limit.
2. Until that version is running, the advisory says to allow only a safe subset of untrusted input and to call executables directly rather than through batch files.

## Verification

- The running `cross-spawn` is **7.1.0 or later**, or **6.0.7 or later** on the 6.x line.
- Do not pass a crafted argument to test it.

## Compromise response

The advisory does not report exploitation. The upgrade does not show whether a Windows process already ran a command from an argument. Review the host for a process the application did not start.

## Sources

- [GHSA-ghv9-86vm-4v8m][ghsa] — published 2026-11-28 by satazor. Critical, CVSS 4.0 9.2. Affected below 6.0.7 and from 7.0.0 until 7.1.0. Patched in 6.0.7 and 7.1.0. Duong Bui Thai and @mohd-akram reported it.
- [GitHub Advisory Database](https://github.com/advisories/GHSA-ghv9-86vm-4v8m) — published 2026-12-01 02:58:48 UTC. Same ranges.
- [CVE-2026-137199](https://www.cve.org/CVERecord?id=CVE-2026-137199) — NVD published 2026-11-30. GitHub is the CNA. CVSS 4.0 9.2.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, checked 2026-12-01. Not listed.

[ghsa]: https://github.com/moxystudio/node-cross-spawn/security/advisories/GHSA-ghv9-86vm-4v8m
