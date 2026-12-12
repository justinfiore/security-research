# Vite: network-exposed development server code execution

**Last updated:** 2026-12-12 (America/New_York)

[Main Vite summary](../black-october-2026.md#vite-network-exposed-development-server-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**GitHub Security Advisory rates [CVE-2026-140097](https://www.cve.org/CVERecord?id=CVE-2026-140097) Critical (CVSS 4.0 9.1).** The CVE record identifies GitHub, Inc. (maintainer security advisories) as the CNA and carries the same score and vector: `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`. In affected Vite and vite-plus releases, request-derived suffixes for the `__vite-browser-external:` and `__vite-optional-peer-dep:` virtual modules are placed into trusted generated JavaScript without escaping. An unauthenticated remote attacker can inject code through a crafted module identifier, add an outside file to Vite's `server.fs` module allow list, and reach server-side evaluation through `new Worker` or `import.meta.glob` processing. The result can be local-file disclosure and arbitrary code execution in the Vite development-server process. The advisory says the condition is limited to applications that explicitly expose the development server to the network using `--host` or `server.host`.

| Package | Affected versions | Fixed version |
|---|---|---|
| `vite` | >= 4.0.0, < 6.4.6 | 6.4.6 |
| `vite` | >= 7.0.0, < 7.3.8 | 7.3.8 |
| `vite` | >= 8.0.0, < 8.1.7 | 8.1.7 |
| `vite` | >= 8.2.0, < 8.2.5 | 8.2.5 |
| `vite` | >= 8.3.0, < 8.3.7 | 8.3.7 |
| `vite-plus` | < 1.5.1 | 1.5.1 |

**CISA KEV:** Listed — [CVE-2026-140097](https://www.cve.org/CVERecord?id=CVE-2026-140097) added 2026-12-11, federal due date 2026-12-14. CISA's feed marks known ransomware-campaign use **Unknown** and forensic triage **Yes**. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery or report | Unknown | The reviewed advisory and CVE record do not establish a private-report date. |
| Public security announcement | 2026-11-10; time/TZ unknown | GitHub published [GHSA-p4f5-76q4-ffq7][advisory]. |
| Fixes documented | 2026-11-10; time/TZ unknown | The public advisory lists Vite 6.4.6, 7.3.8, 8.1.7, 8.2.5, and 8.3.7, plus vite-plus 1.5.1, as patched releases. |
| CNA record published | 2026-11-30; time/TZ unknown | [CVE.org][cve] identifies GitHub as CNA. |
| Added to CISA KEV | 2026-12-11; time/TZ unknown | CISA added the CVE based on evidence of active exploitation. [CISA alert][cisa-alert] |
| Federal remediation due date | 2026-12-14; time/TZ unknown | Due date from the [CISA KEV feed][kev]. It applies to U.S. federal civilian executive-branch agencies. |
| Last updated | 2026-12-12 (America/New_York) | New guide. |

## Detection

- Inventory `vite` and `vite-plus` in every application, workspace, container image, CI development environment, and product that bundles a Vite development server. Inspect the lockfile and the package-manager dependency tree (for example, `npm ls vite vite-plus --all`) rather than relying only on a top-level manifest; an unreadable version is unknown, not safe.
- Compare the resolved package and its branch to the affected ranges above. Component presence or an affected version alone does not establish exposure: determine whether a Vite development server was actually run and whether `--host` or `server.host` made it network reachable. Inspect process launch arguments, Vite configuration, container port publishing, reverse-proxy configuration, cloud security rules, and development-platform URLs.
- Preserve and review Vite, reverse-proxy, load-balancer, endpoint, and process-execution logs for exposed development servers. Investigate unexpected requests involving Vite virtual-module identifiers, unusual `/@id/` or `/@fs/` access, reads of files outside the project, unexpected child processes, altered source or configuration files, and unfamiliar outbound connections. These are investigation leads, not proof that this vulnerability was exploited.
- CISA lists the CVE as exploited and marks forensic triage as required. Missing logs, retained logs that lack an indicator, or a server no longer being reachable do not prove that prior exploitation did not occur.

## Remediation

1. Treat a network-exposed affected development server as urgent. Upgrade `vite` to **6.4.6 or later** on the 6.x line, **7.3.8 or later** on 7.x, **8.1.7 or later** on 8.0–8.1, **8.2.5 or later** on 8.2, or **8.3.7 or later** on 8.3; upgrade `vite-plus` to **1.5.1 or later**. For an unsupported line, move to a supported fixed line. Do not assume an unverified downstream backport is fixed.
2. Until the fixed package is deployed, stop exposing Vite development servers to untrusted networks: remove `--host` or network-facing `server.host` settings where they are not required, bind to loopback where operationally appropriate, and restrict access with network controls. This reduces the stated attack condition but does not replace patching or investigation of a previously exposed server.
3. Regenerate the lockfile as needed, rebuild affected development containers or images, redeploy them, and restart every Vite development-server process. Review rollback plans so a rollback cannot restore an affected package or re-expose the service.
4. CISA's KEV action directs organizations to apply vendor mitigations and assess each asset's internet exposure; the 2026-12-14 due date is binding on U.S. federal civilian executive-branch agencies and is an urgency signal for other organizations. If a fixed deployment cannot be made, discontinue use of the exposed product rather than leave it reachable.

## Verification

- After restart or redeployment, inspect the dependency tree and the lockfile or image metadata actually used by the running development environment. Confirm the resolved Vite or vite-plus version meets the fixed target for its branch; a changed source manifest alone does not prove the process was updated.
- Confirm the service's intended binding, published ports, reverse-proxy routes, and network controls. Use only authorized, benign reachability checks; do not send crafted module identifiers or other exploit probes to a production or shared development server.
- Run normal, non-malicious development-server controls appropriate to the application, such as loading a known project page and confirming expected hot-module replacement or build behavior. Verify that the restart did not restore the old image, lockfile, or network-exposure setting.

## Compromise response

Preserve Vite, web-proxy, host, container, CI, and cloud audit logs before cleaning up. For any development server that was network exposed while affected, investigate the request history, Vite configuration and plugins, project and host file changes, process tree, package-manager activity, and outbound connections. Because the advisory describes local-file access and code execution in the development-server process, identify secrets and credentials accessible to that process—including source-control, package-registry, CI/CD, cloud, and deployment credentials—and rotate or revoke them according to incident procedures if exposure is suspected. Isolate the affected host or container when warranted, rebuild from a known-good image or source state, and assess downstream repositories and deployment artifacts for unauthorized changes. CISA marks forensic triage as required; lack of an identified indicator is not proof that compromise did not occur.

## Sources

- [GitHub Security Advisory GHSA-p4f5-76q4-ffq7][advisory] — Critical CVSS 4.0 9.1 rating and vector, affected and fixed versions, network-exposure condition, technical impact, and Rolldown fix dependencies for the affected Vite 8 branches.
- [CVE-2026-140097][cve] — CNA identity, publication date, affected product ranges, fixed versions, and CWE-116.
- [CISA KEV JSON feed][kev] — catalog 2026.12.11, checked 2026-12-12; KEV listing date, federal due date, required action, ransomware-use status, and forensic-triage flag.
- [CISA alert, 2026-12-11][cisa-alert] — CISA states it added the CVE to KEV based on evidence of active exploitation.

[advisory]: https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-140097
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[cisa-alert]: https://www.cisa.gov/news-events/alerts/2026/12/11/cisa-adds-one-known-exploited-vulnerability-catalog
