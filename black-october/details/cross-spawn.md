# Node.js: cross-spawn runs a command from a batch argument

**Last updated:** 2026-12-10 (America/New_York)

[Main cross-spawn summary](../black-october-2026.md#nodejs-cross-spawn-runs-a-command-from-a-batch-argument) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-28 satazor published [GHSA-ghv9-86vm-4v8m](https://github.com/moxystudio/node-cross-spawn/security/advisories/GHSA-ghv9-86vm-4v8m). GitHub, the CNA, rates [CVE-2026-137199](https://www.cve.org/CVERecord?id=CVE-2026-137199) **CVSS 4.0 9.2 Critical**. The vector is `CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`. NVD published the record on 2026-11-30 and has not scored it. The GitHub Advisory Database entry is 2026-12-01.

On Windows, `cross-spawn` runs a command that is not an `.exe` or `.com`, including a `.bat` or `.cmd`, through `cmd.exe`. A batch file that forwards its arguments with `%*` makes `cmd.exe` parse them a second time. The library only escaped that second parse for an npm cmd-shim inside `node_modules/.bin`. Any other batch file, including `npm.cmd`, a global shim, or a user's own batch file, lets a crafted argument leave its quotes and run a command. Trailing dots or spaces in the command name bypassed the batch-file check, because Windows strips them. `%VAR%` expanded when an environment variable named `VAR^` existed, and `!VAR!` expanded when delayed expansion was enabled in the registry.

An application is inside this only when it passes untrusted input as an argument to a command that `cross-spawn` runs through `cmd.exe` on Windows. Other platforms are not affected. `options.shell` is not affected: the advisory says that mode does not escape the command or its arguments by design.

Two related flaws have different conditions and fixes. The vendor rates [CVE-2026-137198][argument-ghsa] **Moderate**: it permits argument injection, not execution of another command, and was fixed in 7.1.0 and 6.0.7. The [GitHub Advisory Database](https://github.com/advisories/GHSA-m6qr-m48x-3xhh) separately rates it High, CVSS 4.0 8.3. The vendor rates [CVE-2026-137197][bypass-ghsa] **High**, CVSS 3.1 8.1: it bypasses batch-file detection even in 7.1.0 and 6.0.7, and was fixed in 7.1.1 and 6.0.8. This guide primarily tracks the Critical original flaw, but recommends versions fixing the bypass as well.

For CVE-2026-137197, Windows applications are affected when they pass untrusted arguments and batch-file detection is bypassed: the command contains double quotes; contains a space, tab, `,`, `;` or `=`; ends with a tab or other whitespace; or `options.env` supplies a `PATHEXT` that makes `cmd.exe` find a batch file the parent's `PATHEXT` does not. In these cases `cmd.exe` can run a batch file without the stricter escaping. Unlike the original flaw, this bypass depends on these command forms or the differing `PATHEXT`.

**CISA KEV:** None of the three CVEs is listed (catalog 2026.12.09, checked 2026-12-10). The advisories do not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Bypass advisory | 2026-11-28; time/TZ unknown | [GHSA-w3gc-668g-rf8f][bypass-ghsa] was published; its current revision identifies 7.1.1 and 6.0.8 as fixes. The revision date is not specified on the advisory page. |

## Detection

Read every installed `cross-spawn` version. For the original flaw, **below 6.0.7** and **7.0.0 through 7.0.6** are affected; 6.0.7 and 7.1.0 fixed that flaw. For the bypass, versions **below 6.0.0**, **6.0.0 through 6.0.7**, and **7.0.0 through 7.1.0** are affected. Versions before 6.0.0 are no longer maintained and will not be fixed. A lockfile that is not what `node_modules` contains is not the running copy. Linux, macOS, and a call that sets `options.shell` are outside the original flaw's claim. Reading the version changes no state.

## Remediation

1. Upgrade `cross-spawn` to **7.1.1 or later on 7.x**, or **6.0.8 or later on 6.x**, and redeploy; the vendor recommends upgrading to 7.1.1 or forcing it with `overrides` in `package.json`. The original advisory says some batch files still cannot be escaped, including one that uses `%~1` unquoted. The README section "Windows argument escaping" is the limit.
2. Until a fixed version is running, allow only a safe subset of untrusted input and call executables directly rather than through batch files. For the bypass, the vendor also recommends passing an unquoted program name as the command and its arguments separately, for example `spawn('npm', ['install', ...])`, and not setting `PATHEXT` in `options.env`.
3. Check callers for compatibility: the bypass fix quotes the command as a single name, removes double quotes, and looks it up with the child's `PATHEXT`. For example, `spawn('npm install')` now fails with `ENOENT`; put `install` in the argument array instead.

## Verification

- Every running `cross-spawn` copy is **7.1.1 or later on 7.x**, or **6.0.8 or later on 6.x**. Confirm the deployed dependency tree, not just the manifest or lockfile, and check that affected command calls still work with arguments separated.
- Do not pass a crafted argument to test it.

## Compromise response

The advisory does not report exploitation. The upgrade does not show whether a Windows process already ran a command from an argument. Review the host for a process the application did not start.

## Sources

- [GHSA-ghv9-86vm-4v8m][ghsa] — published 2026-11-28 by satazor. Critical, CVSS 4.0 9.2. Affected below 6.0.7 and from 7.0.0 until 7.1.0. Patched in 6.0.7 and 7.1.0. Duong Bui Thai and @mohd-akram reported it.
- [GHSA-w3gc-668g-rf8f][bypass-ghsa] — vendor advisory for CVE-2026-137197, High, CVSS 3.1 8.1. Current affected ranges include 6.0.7 and 7.1.0; fixed in 6.0.8 and 7.1.1. Includes the bypass conditions, workarounds, and links to both fixes and releases.
- [GHSA-m6qr-m48x-3xhh][argument-ghsa] — vendor advisory for CVE-2026-137198, Moderate; argument injection fixed in 6.0.7 and 7.1.0.
- [GitHub Advisory Database](https://github.com/advisories/GHSA-ghv9-86vm-4v8m) — published 2026-12-01 02:58:48 UTC. Same ranges.
- [CVE-2026-137199](https://www.cve.org/CVERecord?id=CVE-2026-137199) — NVD published 2026-11-30. GitHub is the CNA. CVSS 4.0 9.2.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.09, checked 2026-12-10. None of the three is listed.

[ghsa]: https://github.com/moxystudio/node-cross-spawn/security/advisories/GHSA-ghv9-86vm-4v8m
[bypass-ghsa]: https://github.com/moxystudio/node-cross-spawn/security/advisories/GHSA-w3gc-668g-rf8f
[argument-ghsa]: https://github.com/moxystudio/node-cross-spawn/security/advisories/GHSA-m6qr-m48x-3xhh
