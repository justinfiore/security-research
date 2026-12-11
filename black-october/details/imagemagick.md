# ImageMagick: stack buffer overflow when reading bzip2-compressed images

**Last updated:** 2026-12-11 (America/New_York)

[Main ImageMagick summary](../black-october-2026.md#imagemagick-stack-buffer-overflow-when-reading-bzip2-compressed-images) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-116149](https://www.cve.org/CVERecord?id=CVE-2026-116149) (GHSA-pwpf-8799-94cj) — ImageMagick maintainers (GitHub advisory) CVSS 3.1: 8.1 High (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:H); VulnCheck (CNA) CVSS 3.1: 8.1 High (same vector) and CVSS 4.0: 7.2 High (CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N); Red Hat: Important, CVSS 3.1 7.8 (AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H, marked draft); NVD has not scored it; not in CISA KEV.** ImageMagick's advisory is titled "Stack Buffer Over-Write when reading bzip2 compressed images" and says: "A crafted image that uses bzip2 compression can cause a stack buffer over-write." The CVE record classifies it as a stack-based buffer overflow (CWE-121); the GitHub advisory lists CWE-125, CWE-573 and CWE-787. [GHSA][ghsa] [CNA][cve] [Red Hat][redhat]

**Affected:** ImageMagick 7 **before 7.1.2-33** and ImageMagick 6 **before 6.9.13-58**. Both fixed releases were published on 2026-10-10. [GHSA][ghsa] [CNA][cve]

**Attack conditions:** an attacker must get a crafted bzip2-compressed file read by ImageMagick, for example an uploaded avatar or attachment, a fetched remote image, or a document-conversion or thumbnail job. When ImageMagick opens an input **file** whose first bytes are the bzip2 signature `BZh`, it transparently decompresses it through libbzip2, whatever the image format inside. The fix (commit [`cf40ce9`][fix7]) is in that blob-reading path (`ReadBlob`'s bzip2 branch in `MagickCore/blob.c`), and the path exists only in builds that include the **bzlib** delegate. That code reading is this guide's analysis of the source, not a statement from the advisory. The CVSS vectors differ on the precondition: the maintainers and VulnCheck score it as network-reachable with low privileges (for example, an account that can upload), while Red Hat scores it as local with user interaction (a user opening a crafted file). [Fix commit][fix7] [blob.c at 7.1.2-33][blob]

**Worst case:** crashes or stack memory corruption in the process that decodes the image (CVE description: "overwrite stack memory during decoding, causing crashes or memory corruption"). The maintainers' and VulnCheck's vectors rate integrity and availability High; Red Hat's also rates confidentiality High. No source reviewed demonstrates code execution. Treat a stack overwrite in an internet-facing image pipeline as potentially more than a denial of service. [CNA][cve] [Red Hat][redhat]

**CISA KEV:** Not listed (catalog 2026.11.04, checked 2026-11-05). No exploitation or public proof of concept was reported in the reviewed sources. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory every ImageMagick copy](#inventory-every-imagemagick-copy)
  - [Distribution package status](#distribution-package-status)
  - [Input reachability and signals](#input-reachability-and-signals)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private discovery/report | Unknown | The advisory and CVE record credit DavidKorczynski as reporter; no report date is published. [GHSA][ghsa] [CNA][cve] |
| Fix committed | 2026-09-29 16:29:13 UTC (ImageMagick 7, `cf40ce9`); 2026-09-29 16:28:49 UTC (ImageMagick 6, `9b4d4e0`) | Both commit messages are the GHSA-pwpf-8799-94cj URL. [IM7 commit][fix7] [IM6 commit][fix6] |
| Fixed releases 7.1.2-33 and 6.9.13-58 | 2026-10-10 13:49:53 UTC and 13:49:59 UTC | GitHub release publication times. [7.1.2-33][rel7] [6.9.13-58][rel6] |
| **Public announcement**: GitHub advisory GHSA-pwpf-8799-94cj | 2026-10-10 14:00:15 UTC | Severity High, CVSS 3.1 8.1. No CVE ID on the advisory itself. [GHSA][ghsa] |
| Later releases 7.1.2-34 and 6.9.13-59 | 2026-10-14 20:45:10 UTC and 20:39:34 UTC | GitHub release publication times. Both contain this CVE's fix commits but do not change it: neither touches `blob.c`, and GHSA-pwpf-8799-94cj still designates 7.1.2-33 / 6.9.13-58 as patched. 7.1.2-34 fixes two Low ImageMagick 7 advisories: [GHSA-x48p-6655-8qgv][ghsa-morph] (`-morph` heap over-write, CVSS 3.1 3.3) and [GHSA-g5j8-ff59-wp88][ghsa-tiff] (TIFF stack overflow when the DNG decoder is disabled, CVSS 3.1 3.7). Both releases also include an `inline` coder commit that references GHSA-vmj6-qx38-9gf5; that advisory was not public when checked on 2026-10-30, so its severity is unknown. [7.1.2-34][rel7-34] [6.9.13-59][rel6-59] |
| CVE reserved and published | Reserved 2026-10-25 12:22:53 UTC; published 2026-10-25 13:19:58 UTC | VulnCheck as CNA; the record's `datePublic` is 2026-10-10. NVD lists it as published 2026-10-25 14:16:53 (NVD API, UTC). NVD's status was "Awaiting Analysis" on 2026-10-26 and "Undergoing Analysis" when checked on 2026-10-30, still with no NVD score. [CVE JSON][cve] [NVD][nvd] |
| Red Hat assessment | Public date 2026-10-25 13:19:58 UTC (as recorded by Red Hat) | Important, CVSS 3.1 7.8 (draft); Bugzilla 2560428. [Red Hat][redhat] |
| CISA ADP SSVC enrichment | 2026-10-29 19:53:08 UTC | The CISA ADP container in the CVE record gives SSVC 2.0.3 values: Exploitation **none**, Automatable **no**, Technical Impact **partial**. This is CISA's decision-support input, not a CVSS score or KEV listing. [CVE JSON][cve] |
| CISA KEV | Not listed as of catalog 2026.11.04 (checked 2026-11-05) | [KEV JSON][kev] |
| Debian forky and sid package | Tracker read 2026-11-02 | `8:7.1.2.34+dfsg1-1` is fixed for forky and sid. [Debian tracker][debian] |
| Debian 13 trixie fix | 2026-11-04 21:44:32 UTC | [DSA-6611-1][dsa6611]. `8:7.1.1.43+dfsg1-1+deb13u14`. The advisory lists CVE-2026-116149 among the fixed issues. |
| Ubuntu tracker record | Last updated 2026-10-28 | Priority Medium. Every listed release, including 26.10, 26.04, 24.04, and 22.04, is "Needs evaluation." No fixed package. [Ubuntu][ubuntu] |
| Upstream releases 7.1.2-37 and 6.9.13-62 | 2026-12-06 | Current upstream release archives. Both are later than the releases that introduced this CVE's fix; the advisory's minimum fixed versions remain 7.1.2-33 and 6.9.13-58. [ImageMagick changelog][imchangelog] [release archive][archive] [GHSA][ghsa] |
| Ubuntu packages | 2026-12-07; tracker last updated 2026-12-08 | USN-9585-1 covers the issue. 26.04, 24.04, and 22.04 have Ubuntu Pro ESM Apps fixes; 26.10 remains Vulnerable. [Ubuntu][ubuntu] |

## Detection

### Inventory every ImageMagick copy

ImageMagick is often present without being an obvious dependency. Check hosts, containers, workers and CI images for:

- The command-line tools: `magick -version`, or `convert -version` / `identify -version` on ImageMagick 6. The first line shows the version, for example `Version: ImageMagick 7.1.2-33`. The `Delegates (built-in):` line shows whether **`bzlib`** is compiled in. These commands only print build information.
- Shared libraries used by language bindings: PHP **Imagick**, Python **Wand**, Ruby **RMagick** (MiniMagick shells out to the CLI), Perl **PerlMagick**, Node wrappers that call the CLI. These load the system `libMagickCore`/`libMagickWand`, so check the OS package, for example `dpkg -l 'libmagickcore*' imagemagick*` or `rpm -qa | grep -i imagemagick`.
- Products that **bundle their own copy**, such as .NET's Magick.NET, AppImage/static builds, and vendor appliances. Updating the OS package does not change a bundled copy; check each product's release notes for 7.1.2-33 or later.
- Application images built from a base image: inspect the image, not your laptop.

Compare with the fixed versions: **7.1.2-33+** (ImageMagick 7) or **6.9.13-58+** (ImageMagick 6). Distribution packages may carry backported fixes under older version numbers; use the distribution's tracker (below), not the upstream version alone.

### Distribution package status

Checked 2026-10-26; recheck before relying on it.

| Distribution | Status | Source |
|---|---|---|
| Debian | **Bookworm (Debian 12 LTS)** is fixed in `8:6.9.11.60+dfsg-1.6+deb12u15` ([DLA-4875-1][dla], October 31, 2026). **Trixie (Debian 13)** is fixed in `8:7.1.1.43+dfsg1-1+deb13u14` ([DSA-6611-1][dsa6611], November 4, 2026). **Forky and unstable (sid)** are fixed in `8:7.1.2.34+dfsg1-1` (tracker read 2026-11-02; unstable's first fix was `8:7.1.2.33+dfsg1-1`). | [Debian tracker][debian] |
| Red Hat | Important. **RHEL 7 ELS** is fixed in `ImageMagick-6.9.10.68-17.el7_9.1` ([RHSA-2026:102880](https://access.redhat.com/errata/RHSA-2026:102880), 2026-11-24). **RHEL 6** is Not affected. | [Red Hat][redhat] |
| Ubuntu | Priority **Medium**. **26.10** remains Vulnerable. Ubuntu lists ESM Apps fixes for **26.04** `8:7.1.2.18+dfsg1-1ubuntu0.1~esm7`, **24.04** `8:6.9.12.98+dfsg1-5.2ubuntu0.1~esm18`, and **22.04** `8:6.9.11.60+dfsg-1.3ubuntu0.22.04.5+esm19`; USN-9585-1 was published December 7. | [Ubuntu][ubuntu] |
| SUSE Linux Enterprise 15 SP7 | Fixed in `ImageMagick-7.1.1.43-150700.3.101.1` ([SUSE-SU-2026:5357-1](https://www.suse.com/support/update/announcement/2026/suse-su-20265357-1/), 2026-11-18). The note names this CVE. | [SUSE](https://www.suse.com/support/update/announcement/2026/suse-su-20265357-1/) |
| Others (Alpine, Fedora, Homebrew, EPEL) | Not checked for this guide. | — |

### Input reachability and signals

- List every path where untrusted files reach ImageMagick: uploads, avatar and thumbnail generation, fetched URLs, email attachments, PDF/document conversion, and batch jobs over user-supplied archives.
- If `bzlib` is absent from `Delegates (built-in):`, the bzip2 decompression branch that the fix changes is not compiled in. This guide has not confirmed that this alone rules out the CVE; treat it as reduced exposure, not as a clean bill.
- Useful signals: crashes (`SIGSEGV`/`SIGABRT`, "stack smashing detected") or core dumps from `magick`, `convert`, PHP-FPM, Python or Ruby workers that process images, and input files that start with the bytes `BZh` (`head -c3 file`) in upload storage or job queues. The vendor published no indicators of compromise.

No crash or no `BZh` file found does **not** prove the flaw was not triggered: workers restart silently, temporary files are deleted, and memory corruption need not crash.

## Remediation

1. Upgrade to **ImageMagick 7.1.2-33 or later**, or **6.9.13-58 or later** for ImageMagick 6. Current upstream releases are **7.1.2-37** and **6.9.13-62** (2026-12-06); they do not raise the minimum for this CVE. On Debian 12, install `8:6.9.11.60+dfsg-1.6+deb12u15` or later ([DLA-4875-1][dla]). On Debian 13, install `8:7.1.1.43+dfsg1-1+deb13u14` or later ([DSA-6611-1][dsa6611]). On Debian forky, install `8:7.1.2.34+dfsg1-1` or later. On Amazon Linux 2023, install `ImageMagick` **6.9.13.60-1.amzn2023** ([ALAS2023-2026-3490](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3490.html), 2026-11-19), which names CVE-2026-116149. Amazon Linux 2 was already fixed. Ubuntu has ESM Apps fixes for 26.04, 24.04, and 22.04; 26.10 remains Vulnerable. [GHSA][ghsa] [ImageMagick changelog][imchangelog] [Debian tracker][debian] [Red Hat][redhat] [Ubuntu][ubuntu]
2. Rebuild container images and products that bundle ImageMagick, then **restart** every long-running process that loaded the old library (PHP-FPM pools, application servers, queue workers). An updated package does not replace a library already mapped into a running process.
3. **Interim measures (not vendor-validated for this CVE):** until you can upgrade, reject untrusted input files whose first three bytes are `BZh` before they reach ImageMagick, or decompress bzip2 yourself in a separate, sandboxed step. Run image processing as an unprivileged user in a sandbox or container with no secrets and limited network access. Keep a restrictive `policy.xml` that disables coders you do not need. That reduces general attack surface, but this guide has not confirmed that any policy setting blocks this bzip2 path. These measures are this guide's inference, not ImageMagick guidance.

## Verification

- On each host and image, confirm `magick -version` (or `convert -version`) reports 7.1.2-33+ / 6.9.13-58+, or that the distribution package version matches a fixed version in its tracker.
- For language bindings, confirm the version the binding actually loads, for example `php -r 'echo Imagick::getVersion()["versionString"];'` for PHP Imagick or `python3 -c 'import wand.version as v; print(v.MAGICK_VERSION)'` for Wand. Run these against the deployed runtime, not a developer machine.
- Benign functional control: convert a known-good image (and, if your service accepts it, a known-good `.bz2`-compressed image you created yourself) and confirm the output. Do not use crafted crash files from untrusted sources against production.

## Compromise response

- If image workers crashed unexpectedly on untrusted input before patching, preserve core dumps, the triggering files and logs. Hand suspicious inputs only to an isolated analysis environment.
- Because the flaw corrupts stack memory, treat a worker host that processed attacker-supplied files and shows unexplained crashes as possibly compromised. Review it for unexpected processes, outbound connections and new files, and rotate credentials the worker could read (storage keys, database credentials, API tokens).
- Rebuild affected workers from a fixed image rather than patching in place if integrity cannot be established.

## Sources

- [GitHub advisory GHSA-pwpf-8799-94cj][ghsa] — title, description, CVSS 3.1 8.1, CWEs, affected and patched versions, publication 2026-10-10 14:00:15 UTC, reporter credit.
- [VulnCheck CNA record][cve] — CWE-121, CVSS 4.0 7.2 and CVSS 3.1 8.1, affected ranges, `datePublic`, publication time.
- [NVD][nvd] — status "Undergoing Analysis" (2026-10-30); displays VulnCheck's scores and no NVD score.
- [VulnCheck advisory][vulncheck] — third-party advisory referenced by the CVE record.
- Fix commits: [ImageMagick 7 `cf40ce9`][fix7], [ImageMagick 6 `9b4d4e0`][fix6]; [`blob.c` at 7.1.2-33][blob] — bzip2 detection and read path.
- Releases: [7.1.2-33][rel7], [6.9.13-58][rel6]; later releases [7.1.2-34][rel7-34] and [6.9.13-59][rel6-59] with their Low advisories [GHSA-x48p-6655-8qgv][ghsa-morph] and [GHSA-g5j8-ff59-wp88][ghsa-tiff]. [ImageMagick's changelog][imchangelog] and [release archive][archive] show current 7.1.2-37 and 6.9.13-62 releases (2026-12-06).
- [CISA ADP SSVC in the CVE record][cve] — Exploitation none, Automatable no, Technical Impact partial (2026-10-29).
- [Debian security tracker][debian] and [Red Hat CVE data][redhat] — distribution status and Red Hat's rating.
- [DSA-6611-1][dsa6611] — November 4, 2026, 21:44:32 UTC. Debian 13 trixie `imagemagick` `8:7.1.1.43+dfsg1-1+deb13u14`. The advisory lists CVE-2026-116149.
- [CISA KEV JSON feed][kev] — not listed (catalog 2026.11.04, checked 2026-11-05).
- [Ubuntu CVE page][ubuntu] — priority Medium; 26.10 Vulnerable and ESM Apps fixes for 26.04, 24.04, and 22.04 (page last updated 2026-12-08; USN-9585-1).

[ghsa]: https://github.com/ImageMagick/ImageMagick/security/advisories/GHSA-pwpf-8799-94cj
[cve]: https://cveawg.mitre.org/api/cve/CVE-2026-116149
[nvd]: https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-116149
[vulncheck]: https://www.vulncheck.com/advisories/imagemagick-before-6.9.13-58-and-7-x-before-7.1.2-33-stack-buffer-overflow-via-bzip2-compressed-images
[fix7]: https://github.com/ImageMagick/ImageMagick/commit/cf40ce974c3f780b7f6913bcff7bec27087c9104
[fix6]: https://github.com/ImageMagick/ImageMagick6/commit/9b4d4e065a8518ad90d095ea1a91e6f19c008686
[blob]: https://github.com/ImageMagick/ImageMagick/blob/7.1.2-33/MagickCore/blob.c
[rel7]: https://github.com/ImageMagick/ImageMagick/releases/tag/7.1.2-33
[rel6]: https://github.com/ImageMagick/ImageMagick6/releases/tag/6.9.13-58
[rel7-34]: https://github.com/ImageMagick/ImageMagick/releases/tag/7.1.2-34
[rel6-59]: https://github.com/ImageMagick/ImageMagick6/releases/tag/6.9.13-59
[imchangelog]: https://imagemagick.org/changelog/
[archive]: https://download.imagemagick.org/archive/releases/
[ghsa-morph]: https://github.com/ImageMagick/ImageMagick/security/advisories/GHSA-x48p-6655-8qgv
[ghsa-tiff]: https://github.com/ImageMagick/ImageMagick/security/advisories/GHSA-g5j8-ff59-wp88
[debian]: https://security-tracker.debian.org/tracker/CVE-2026-116149
[dla]: https://lists.debian.org/debian-lts-announce/2026/10/msg00068.html
[dsa6611]: https://www.debian.org/security/2026/dsa-6611
[redhat]: https://access.redhat.com/security/cve/CVE-2026-116149
[ubuntu]: https://ubuntu.com/security/CVE-2026-116149
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
