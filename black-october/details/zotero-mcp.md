# Zotero MCP: malicious `zotero-mcp-server` 0.18.1 release

**Last updated:** 2026-12-15 (America/New_York)

[Main Zotero MCP summary](../black-october-2026.md#zotero-mcp-malicious-zotero-mcp-server-0181-release) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

GitHub's malware advisory [GHSA-997x-r2vh-w8r5][ghsa] identifies exactly PyPI package `zotero-mcp-server` **0.18.1** as affected and lists no patched version. The project maintainer confirms that the `v0.18.1` release was pushed through the maintainer's GitHub account without their knowledge, believes the account credentials were stolen, and identifies **0.18.0** as the last legitimate release. The advisory classifies the release as malware because it embeds code that downloads and executes a remote executable; it does not publish a CVSS score, and no CVE is assigned in the advisory.

The malicious loader was called from `cli.py` and `updater.py`. The maintainer says it ran once only when `~/.config/zotero-mcp/config.json` existed; it downloaded a Windows executable or macOS archive. The compromised release is therefore a host-recovery event, not merely a package-version correction. Removing it, deleting the Git tags, or receiving a 404 from the former payload URL cannot revoke credentials already exposed or establish that a host is clean. [Maintainer confirmation][maintainer] [Cleanup commit][cleanup]

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. GitHub documents a malicious release, not a CVE. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Package, source, and container inventory](#package-source-and-container-inventory)
  - [Host indicators](#host-indicators)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
| --- | --- | --- |
| Last legitimate release | 2026-12-09 22:56:31 UTC | GitHub release `v0.18.0`. The maintainer later identifies 0.18.0 as the last legitimate release. [Release][release] [Maintainer confirmation][maintainer] |
| Compromised source/install exposure window named by maintainer | 2026-12-10, about 16:30–17:20 UTC | Applies to installation from `main` or a tag, building a container, or running 0.18.1. This is the maintainer's approximate window, not a complete per-host execution timeline. [Maintainer confirmation][maintainer] |
| Public report | 2026-12-10 17:21:04 UTC | Issue #955 reports that PyPI 0.18.1 is malicious. [Issue #955][issue] |
| GitHub malware advisory | 2026-12-11; time/TZ unknown | GHSA-997x-r2vh-w8r5 lists `= 0.18.1`, no patched version, and malware category. [GHSA][ghsa] |
| Cleanup commit | 2026-12-11 03:43:18 UTC | Commit `9c67ea9863` removes the loader and assets, restores named files to 0.18.0 contents, marks 0.18.1 withdrawn, and returns the project version to 0.18.0. [Cleanup commit][cleanup] |
| Maintainer confirmation and containment status | 2026-12-11 03:46:48 UTC | `v0.18.1`, `v0.18.2`, and the v0.18.1 GitHub release were deleted. PyPI refused 0.18.2. The maintainer said affected GHCR tags were still being removed. [Maintainer confirmation][maintainer] |

**Version and tag distinction:** PyPI **0.18.1** is the affected version in GHSA-997x-r2vh-w8r5. The maintainer says **0.18.2 was never published to PyPI** because its upload was refused, but the Git tag `v0.18.2` was not legitimate and was deleted. Do not interpret the absence of a PyPI 0.18.2 artifact as a statement that the corresponding Git tag or affected containers were safe. [Maintainer confirmation][maintainer]

## Detection

Do not run `zotero-mcp`, `zotero-cli`, or an image entrypoint to investigate a suspect installation. Start with deployment records, package metadata, lockfiles, CI logs, image inventories, and filesystem inspection from a trusted administrative environment. A package that was once installed can be gone now; its absence does not establish that the loader did not run.

### Package, source, and container inventory

1. Check every Python environment, lockfile, CI dependency cache, artifact repository, and software bill of materials for `zotero-mcp-server==0.18.1`. Read package metadata without importing the package, for example:

   ```sh
   python -c 'import importlib.metadata as m; print(m.version("zotero-mcp-server"))'
   ```

   Run that only with the interpreter from the environment being inventoried and record failures as **unknown**. Search `requirements*.txt`, lockfiles, pip/uv/pipx records, and internal mirrors as well; an installed version check does not cover an earlier CI or developer installation.

2. Treat as in scope a source checkout or build that used `main`, `v0.18.1`, or `v0.18.2` during the maintainer's approximate 2026-12-10 16:30–17:20 UTC window. Both tags have since been deleted, so a current `git fetch` cannot reconstruct what a local clone, build cache, or CI workspace used then. Preserve commit IDs, build records, and provenance before deleting evidence. [Maintainer confirmation][maintainer]

3. Inventory deployments and local image stores for `ghcr.io/54yyyu/zotero-mcp:0.18.1`, `:0.18.2`, and `:0.18`. The maintainer explicitly says these tags were built from affected commits and should not be used. At the time of the maintainer's comment, `:latest` and `:main` had been rebuilt from clean `main`; deployments that pulled either mutable tag before that rebuild require image-digest and pull-time review. [Maintainer confirmation][maintainer]

   The confirmation does **not** give immutable image digests or enumerate `-core`/`-all` tag variants. Do not declare an image clean from a matching tag name alone; compare the deployed digest with an independently retained clean build/provenance record. The maintainer's statement also does not establish whether a Linux container executed a native payload, so image presence still warrants incident scoping rather than a platform-based clean bill of health.

4. For images already present locally, `docker image inspect IMAGE --format '{{json .RepoDigests}}'` records metadata without starting a container. Correlate it with CI logs, Kubernetes workload image IDs, registry audit logs, and node pull events. Do not pull a suspect tag merely to inspect it; mutable-tag resolution today does not prove what a workload used during the exposure window.

### Host indicators

The maintainer names these indicators for a machine that installed or ran 0.18.1, built an affected container, or installed from the affected source window:

- **macOS:** `$TMPDIR/mp/` (normally below `/var/folders/...`) or `/tmp/mp/` containing `MyApp.app`, and `~/.cache/zotero-mcp/.r`.
- **Windows:** `%TEMP%\mp\rich-cf-2.exe`.

Inspect rather than launch any matching file. A match is a compromise indicator. The stated precondition for the loader was `~/.config/zotero-mcp/config.json`, and it was intended to run once per machine; neither a missing config file now nor absent artifacts proves it did not run earlier. The project does not provide, in the cited primary response, exhaustive payload hashes, process names, network indicators, or a complete execution log. [Maintainer confirmation][maintainer]

## Remediation

1. **Stop using 0.18.1 and the affected containers.** Quarantine suspect workstations, CI workers, and build hosts from the network before cleanup when an indicator or execution evidence is present. Do not run the package to uninstall or test it on a potentially compromised host.
2. **Roll Python installations back to the known clean release.** The maintainer directs every case to uninstall `zotero-mcp-server` and install `zotero-mcp-server==0.18.0`; check `uvx`, `pipx`, and `uv tool` installations too. Remove 0.18.1 from lockfiles, caches, internal mirrors, CI cache keys, and generated artifacts so a rebuild cannot restore it. [Maintainer confirmation][maintainer]
3. **Rebuild container workloads from clean, reviewed source at 0.18.0** and deploy by an immutable digest under normal change control. Do not substitute `:latest`, `:main`, `:0.18`, `:0.18.1`, or `:0.18.2` for a provenance check. The maintainer confirms `:latest` and `:main` were rebuilt from clean `main`, but does not publish a clean GHCR digest in the cited response; obtain and retain your own validated build provenance before rollout.
4. **Do not rely on GitHub cleanup as endpoint remediation.** Deleting `v0.18.1`, `v0.18.2`, and the release made the original asset address return 404; it cannot undo a prior download or execution. The cleanup commit restores the repository, but it is not a repair for hosts that already ran the loader. [Maintainer confirmation][maintainer] [Cleanup commit][cleanup]
5. **Use a different, clean device to rotate every credential and token available to an affected host or CI job.** Include Zotero/API credentials, GitHub and registry tokens, cloud credentials, SSH keys, package-publishing credentials, environment secrets, and browser/application sessions as applicable. Update all authorized consumers, then revoke the old credential at its issuer.

## Verification

- Package metadata, lockfiles, internal mirrors, CI caches, and release artifacts contain no `zotero-mcp-server` 0.18.1; approved Python environments record **0.18.0**. Reinstalling 0.18.0 does not prove that 0.18.1 never ran.
- Workload manifests reference an approved immutable image digest built from reviewed clean source, and the digest running on every node matches the deployment record. A currently clean `:latest` or `:main` tag does not prove what was pulled earlier.
- The macOS and Windows indicators above have been checked from a trusted recovery environment. Their absence after cleanup is expected and is not forensic proof of no execution.
- The credential-rotation ledger identifies each exposed credential, issuer-side revocation, all consumers updated, deployment/restart status, and a safe functional check. Confirm old credentials fail without printing their values.
- For a host with any indicator, suspicious execution, or a material evidence gap, use reinstallation/reimaging and post-rebuild monitoring appropriate to the organization. The maintainer explicitly says file removal alone is insufficient and recommends reinstalling the system where possible. [Maintainer confirmation][maintainer]

## Compromise response

If a named artifact is found, or evidence shows an affected package/source/container ran, treat the machine as compromised: stop the process, disconnect it from the network, preserve volatile and filesystem evidence under your incident process, and recover from a known-good image. The maintainer's order is to rotate every credential and token from a different clean device and reinstall the system if possible; deleting the files alone is not enough. [Maintainer confirmation][maintainer]

Scope beyond the package host. Review CI job logs, registry pulls and pushes, GitHub audit events, cloud IAM/token use, SSH authentication, application/API activity, and releases made with credentials available to that user or runner. Revoke attacker-created keys, sessions, workflows, images, or deployments as well as the originally exposed credentials. A credential rotation does not invalidate artifacts already published with a stolen publisher token or remove a persistence mechanism from an affected host.

The cited primary sources establish a suspected maintainer-account credential theft and host-recovery guidance, but they do not establish the initial access method, a complete victim count, whether a particular installation exfiltrated data, or a comprehensive payload IOC set. Preserve those uncertainties in incident scoping; no indicator, no direct notification, and no current malicious tag are not proof that a host was unaffected.

## Sources

- [Maintainer confirmation on issue #955][maintainer] — primary source for the suspected account-credential theft, last legitimate release (0.18.0), deleted tags/releases, refused PyPI 0.18.2 upload, affected GHCR tags, host artifacts, rollback instruction, and credential/host recovery guidance.
- [Cleanup commit `9c67ea9863`][cleanup] — primary source for removal of the loader/assets, restoration to 0.18.0 contents, withdrawal of 0.18.1, and retained legitimate fixes under Unreleased.
- [GitHub malware advisory GHSA-997x-r2vh-w8r5][ghsa] — PyPI package name, affected version `= 0.18.1`, no patched version, malware classification, and embedded-malicious-code CWE.
- [Issue #955][issue] — initial public report and loader behavior description.
- [GitHub release v0.18.0][release] — timestamp for the release the maintainer identifies as last legitimate.

[maintainer]: https://github.com/54yyyu/zotero-mcp/issues/955#issuecomment-7609083777
[cleanup]: https://github.com/54yyyu/zotero-mcp/commit/9c67ea98631ccecb9090d048a8f91cbb1d6382b6
[ghsa]: https://github.com/advisories/GHSA-997x-r2vh-w8r5
[issue]: https://github.com/54yyyu/zotero-mcp/issues/955
[release]: https://github.com/54yyyu/zotero-mcp/releases/tag/v0.18.0
