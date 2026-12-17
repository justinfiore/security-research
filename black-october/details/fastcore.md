# fastcore: crafted tar archives can write outside the extraction directory

**Last updated:** 2026-12-17 (America/New_York)

[Main fastcore summary](../black-october-2026.md#fastcore-crafted-tar-archives-can-write-outside-the-extraction-directory) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

VulnCheck, the CNA, rates [CVE-2026-65320](https://www.cve.org/CVERecord?id=CVE-2026-65320) **CVSS 4.0 9.2 Critical** (`CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`); the same CNA record also has CVSS 3.1 8.1 High. The documented affected range is fastcore **0 through 2.2.44**. In `fastcore.xtras.untar_dir()`, the internal `_unpack()` passes a tar archive to `shutil.unpack_archive()` without a tar extraction filter, member-path validation, or destination-containment check. On Python versions before 3.14, a crafted archive with an absolute or `../` member path can write to another location writable by the application process.

The vulnerable path requires an application to give an attacker-controlled tar archive to `untar_dir()`. It can overwrite application files, configuration, or importable code, resulting in code execution, data modification, or denial of service. The CNA record is the source for the documented range; it does not establish the status of releases newer than 2.2.44. Upstream released [2.3.24][release] on 2026-12-17, but its [`_unpack()` implementation][source-2.3.24] still calls `shutil.unpack_archive()` without a tar filter, member-path validation, or destination-containment check; this release is not a verified fix.

**Patch status:** Pending upstream patch. [PR #973](https://github.com/AnswerDotAI/fastcore/pull/973), a researcher-authored proposal to use safe tar extraction and add a regression test, remains open and unmerged against `main`. It is not a merged maintainer patch or a released fix; no verified fix exists.

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). The CISA ADP assessment records exploitation as `poc`; neither that assessment nor the CNA record establishes known in-the-wild exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Read-only inventory](#read-only-inventory)
  - [Reachability and indicators](#reachability-and-indicators)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private report | Unknown | The reporter says the issue was reported privately through the CNA; no report date or maintainer response is published. [Issue #974][issue] |
| Public disclosure and patch proposal | 2026-11-16; time/TZ unknown | The CNA records this as the public date. The reporter opened issue #974 and PR #973, which remains open. [CVE record][cve] [PR #973][pr] [Issue #974][issue] |
| PR #973 created | 2026-11-16 07:47:28 UTC | Researcher proposal to extract tar archives through `tarfile` with `filter='data'` where available and a fallback check for older Python 3.11; it is not merged. [PR #973][pr] |
| CNA record published | 2026-11-24 14:08:33 UTC | VulnCheck published CVE-2026-65320 with the documented range through 2.2.44. [CVE record][cve] |
| fastcore 2.3.24 released | 2026-12-17 01:02:36 UTC | The tagged release still has `_unpack()` call `shutil.unpack_archive()` without a tar filter or containment check. [Release 2.3.24][release] [2.3.24 source][source-2.3.24] |
| **Last updated** | **2026-12-17 (America/New_York)** | PR #973 remains open and unmerged; 2.3.24 does not provide a verified fix. |

## Detection

### Read-only inventory

Read installed package metadata without importing fastcore:

```sh
python3 -I -S -c 'from importlib.metadata import version; print(version("fastcore"))'
```

The CNA documents versions **0 through 2.2.44** as affected. A version newer than 2.2.44 is outside that documented range; do not treat it as fixed or affected from this record alone. Also inventory whether the deployed application or its dependencies call `fastcore.xtras.untar_dir()` on tar archives:

```sh
rg -n --glob '!*.lock' 'untar_dir\(' /PATH/TO/APPLICATION
```

The version is not enough to determine reachability. The described path needs an untrusted tar archive to reach `untar_dir()` and, according to the CNA, Python before 3.14.

### Reachability and indicators

Identify data-import, model, dataset, or upload workflows that accept tar archives, and trace them to `untar_dir()`. Review application and worker logs around archive extraction for unexpected absolute paths, `../` member names, extraction failures, and writes outside the intended destination. The CNA does not provide signatures, IOCs, or log queries. A missing log entry or no matching source call does not prove that no archive was extracted or no write occurred.

## Remediation

1. **Do not pass untrusted tar archives to `fastcore.xtras.untar_dir()` on Python versions before 3.14.** Reject them, or route extraction through an independently reviewed extractor that enforces member-path containment and rejects unsafe links before writing files. Test compatibility with expected archives before deployment.
2. Treat [PR #973][pr] as a pending proposal, not an update target. Monitor the upstream project for a maintainer merge and release notes that explicitly identify the fix; then validate the released artifact and its documented fixed version before relying on it.
3. Run extraction with a least-privileged account and an extraction directory that cannot overwrite application code, configuration, or secrets. This reduces the writable surface but does not correct unsafe archive-member handling.
4. Restart or redeploy workers after any future upstream update. **Rollback caution:** do not roll back to a build within the documented affected range.

## Verification

- Confirm the deployed fastcore version and the Python runtime version from the running artifact, not only from a lockfile.
- Confirm untrusted tar archives do not reach `untar_dir()` on Python versions before 3.14, or that the extraction path has been replaced with the reviewed containment controls selected above.
- When upstream publishes a maintainer-supported fix, verify the deployed release against its release notes and test normal, trusted archive extraction in a disposable environment. Do not use a traversal archive against production to test this issue.

## Compromise response

If an application processed an untrusted tar archive through the affected path, preserve relevant archive files, extraction logs, and filesystem metadata before cleanup. Investigate files created or changed outside intended extraction directories; focus on application code, configuration, import paths, scheduled tasks, and writable secrets. A changed file is a lead, not proof that this CVE caused it. Rebuild affected application artifacts from known-good sources and rotate credentials or secrets that the application process could read if unauthorized writes or code execution are confirmed.

## Sources

- [VulnCheck advisory][vulncheck] — VulnCheck CNA: Critical CVSS 4.0 9.2, CWE-22, documented affected range through 2.2.44, affected function, Python-before-3.14 condition, and impact.
- [CVE-2026-65320][cve] — VulnCheck CNA record: public date, affected package range `0` through `2.2.44`, CVSS 4.0 and 3.1 metrics, and CISA ADP SSVC assessment of `poc` exploitation.
- [fastcore 2.3.24 release][release] — upstream release published 2026-12-17T01:02:36Z.
- [`fastcore/xtras.py` at 2.3.24][source-2.3.24] — `_unpack()` still delegates archive extraction to `shutil.unpack_archive()` without a tar filter or containment validation.
- [PR #973][pr] — researcher patch proposal, open and unmerged as checked 2026-12-17; describes the proposed extraction controls and regression test.
- [Issue #974][issue] — reporter's public report and statement that the issue was reported privately through the CNA.
- [CISA KEV JSON][kev] — catalog 2026.12.15, released 2026-12-15T17:48:53.3599Z, checked 2026-12-16; CVE-2026-65320 is not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-65320
[vulncheck]: https://www.vulncheck.com/advisories/fastcore-through-2.2.44-path-traversal-via-untar-dir-tar-extraction
[release]: https://github.com/AnswerDotAI/fastcore/releases/tag/2.3.24
[source-2.3.24]: https://github.com/AnswerDotAI/fastcore/blob/2.3.24/fastcore/xtras.py#L335
[pr]: https://github.com/AnswerDotAI/fastcore/pull/973
[issue]: https://github.com/AnswerDotAI/fastcore/issues/974
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
