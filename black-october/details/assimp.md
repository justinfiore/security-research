# Open Asset Import Library: a second model file uses a freed camera

**Last updated:** 2026-11-29 (America/New_York)

[Main assimp summary](../black-october-2026.md#open-asset-import-library-a-second-model-file-uses-a-freed-camera) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**VulnCheck rates [CVE-2026-138382](https://www.cve.org/CVERecord?id=CVE-2026-138382) CVSS 4.0 7.3 High and CVSS 3.1 7.0 High.** VulnCheck is the CNA. The CVSS 4.0 vector is `CVSS:4.0/AV:L/AC:H/AT:P/PR:N/UI:P/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`. The CVSS 3.1 vector is `CVSS:3.1/AV:L/AC:H/PR:N/UI:R/S:U/C:H/I:H/A:H`. NVD has not scored it. In the Open Asset Import Library (assimp) **5.3.0 through 6.0.6**, the IRR importer keeps the cameras and lights from the previous file. A second read with the same `Importer` uses objects the library already freed. The pull request says reading one file that has a single camera, twice, is enough, and that the second file does not need a camera of its own. The record says a crafted `.irr` file can crash the process or run code. The newest release is **6.0.6**, published 2026-11-09, and the pull request that clears the pointers was still open on 2026-11-29. There is no fixed release.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-29). The record does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Latest release | 2026-11-09 20:36:02 UTC | v6.0.6. Still inside the range. [Releases][rel] |
| Pull request | 2026-11-29 03:20:25 UTC | #7107, open. Clears the camera and light lists. Not merged. [PR][pr] |
| **Public announcement** | **2026-11-29 16:05:17 UTC** | VulnCheck published [CVE-2026-138382][cve]. CVSS 4.0 7.3 and CVSS 3.1 7.0. |
| **Last updated** | **2026-11-29 (America/New_York)** | New item. No fixed release. |

## Detection

Read the linked assimp version. **5.3.0 through 6.0.6** are inside it. A build below 5.3.0 is outside the record's range. The flaw is in the IRR importer, and it needs one `Importer` to read more than one file. An application that never loads `.irr` files, or that builds a new importer for every file, does not take the path the pull request describes. The record still names the whole range. A version you cannot read is unknown, not safe.

## Remediation

1. There is no fixed release. **6.0.6** is the newest and is still affected.
2. Until a release contains the fix, do not load an `.irr` file from outside the application with an `Importer` that already read one. A new importer for each file is what the pull request says reads the same files correctly.
3. A process that imports files from other people should not stay up across imports.

## Verification

There is nothing to confirm until a release newer than 6.0.6 exists and names this fix. Do not open a crafted `.irr` file in a production application to test it.

## Compromise response

The record says the flaw can run code in the process that loaded the file. The library update, when it exists, does not show whether that already happened. If an application loaded `.irr` files from outside while it was on 5.3.0 through 6.0.6, treat that process as untrusted and restart it from a known build.

## Sources

- [CVE-2026-138382][cve] — VulnCheck, published 2026-11-29. CVSS 4.0 7.3 High (`CVSS:4.0/AV:L/AC:H/AT:P/PR:N/UI:P/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`) and CVSS 3.1 7.0 High (`CVSS:3.1/AV:L/AC:H/PR:N/UI:R/S:U/C:H/I:H/A:H`). 5.3.0 through 6.0.6. CWE-416.
- [Pull request #7107][pr] — opened 2026-11-29 03:20:25 UTC, still open. Clears `cameras` and `lights` before the next read. Says one camera, read twice, is enough.
- [assimp releases][rel] — v6.0.6 published 2026-11-09 20:36:02 UTC. No newer release.
- [CISA KEV JSON feed][kev] — not listed (catalog 2026.11.27, checked 2026-11-29).

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-138382
[pr]: https://github.com/assimp/assimp/pull/7107
[rel]: https://github.com/assimp/assimp/releases
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
