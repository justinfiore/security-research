# GIMP: a Photoshop file reads past a buffer

**Last updated:** 2026-12-21 (America/New_York)

[Main GIMP summary](../black-october-2026.md#gimp-a-photoshop-file-reads-past-a-buffer) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

The file-psd plugin in GIMP reads past the end of an array while loading a Photoshop file's alpha-channel metadata. Red Hat, the CNA, rates [CVE-2026-138781](https://www.cve.org/CVERecord?id=CVE-2026-138781) **CVSS 3.1 7.8 High** and calls it Important. The vector is `CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H`. Red Hat says the score is preliminary. NVD has not scored it.

Opening the file can crash the plugin, and Red Hat says it may allow code execution. The file has to be opened in GIMP, so a server that never handles a PSD is outside it. Red Hat credits Stanmansec.

The fix is commit `7a5814cf`, dated 2026-11-28, which changes one comparison so the last index is not read. No GIMP release contains it. Debian's tracker lists bookworm at 2.10.34-1+deb12u10, trixie at 3.0.4-3+deb13u11, and forky and sid at 3.2.8-1, all still vulnerable.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-11-30). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Reported and made public | 2026-11-28; time unknown | Red Hat's timeline gives both on the same day. [CVE][cve] |
| Fix committed | 2026-11-28 03:09:09 UTC | Commit `7a5814cf`. Resolves GNOME issue 17021. [Commit][commit] |
| **Public announcement** | **2026-11-30 14:03:20 UTC** | Red Hat published the record. CVSS 3.1 7.8. [CVE][cve] |
| RHEL 8 advisory | 2026-11-30; time unknown | RHSA-2026:104789 lists CVE-2026-138781 and supplies `gimp-2.8.22-26.module+el8.10.0+25357+2bb15dbd.12`. [RHSA-2026:104789][rhsa-104789] |
| RHEL 9 advisory | 2026-12-01; time unknown | RHSA-2026:105998 fixes CVE-2026-138781 with `gimp-3.0.4-8.el9_9.10`. [RHSA-2026:105998][rhsa-105998] |
| **Last updated** | **2026-12-21 (America/New_York)** | Verified RHEL 8 and 9 fixes. RHEL 7 and 10 remain affected without an advisory; GIMP 3.2.8 remains the latest listed upstream release. |

## Detection

Read the GIMP version. Every release through **3.2.8** is inside the range the trackers list, and 2.10 is too. A machine that does not have GIMP installed is outside it.

```sh
gimp --version
```

The version string does not say whether a distribution has backported `7a5814cf`. Check the package changelog for CVE-2026-138781.

## Remediation

Red Hat lists the following fixes for this CVE:

- **RHEL 8:** Install `gimp-2.8.22-26.module+el8.10.0+25357+2bb15dbd.12` from [RHSA-2026:104789][rhsa-104789], issued 2026-11-30. Its security-fix description calls out CVE-2026-132150, but its CVE list includes CVE-2026-138781 and Red Hat's CVE page marks RHEL 8 fixed by this advisory.
- **RHEL 9:** Install `gimp-3.0.4-8.el9_9.10` from [RHSA-2026:105998][rhsa-105998], issued 2026-12-01.

Red Hat still lists RHEL 7 and RHEL 10 as affected and provides no advisory for either. As of 2026-12-21, GIMP's news page lists 3.2.8, released 2026-11-02, as its newest release; it predates commit `7a5814cf`, so no currently listed upstream release contains the change. Until a build contains that commit:

1. Do not open a PSD file from a source you do not trust. That is Red Hat's mitigation, and it is not a fix.
2. A build from the commit `7a5814cf` or later includes the change. GIMP 3.2.8 does not. Debian bookworm, trixie, forky, and sid are still vulnerable, and Ubuntu has no package.

## Verification

- The running GIMP is a build that contains commit `7a5814cf`, or the package changelog names CVE-2026-138781.
- Do not open a crafted PSD to test it.

## Compromise response

Red Hat does not report exploitation. A crash of the file-psd plugin while opening a PSD is the symptom the description names, and a crash by itself is not proof. The commit does not show whether a file already opened was one of these.

## Sources

- [CVE-2026-138781][cve] — published 2026-11-30 14:03:20 UTC. Red Hat is the CNA. CVSS 3.1 7.8 High, called preliminary. Credit Stanmansec.
- [Red Hat CVE page](https://access.redhat.com/security/cve/CVE-2026-138781) — read 2026-12-21. RHEL 8 and 9 are fixed by RHSA-2026:104789 and RHSA-2026:105998, respectively; RHEL 7 and 10 remain affected without an advisory. Rated Important; mitigation: do not open PSD files from untrusted sources.
- [RHSA-2026:104789][rhsa-104789] — issued 2026-11-30 for RHEL 8. Its CVE list includes CVE-2026-138781; `gimp-2.8.22-26.module+el8.10.0+25357+2bb15dbd.12` is the fixed package.
- [RHSA-2026:105998][rhsa-105998] — issued 2026-12-01 for RHEL 9. Names CVE-2026-138781 and supplies `gimp-3.0.4-8.el9_9.10`.
- [Commit `7a5814cf`][commit] — 2026-11-28 03:09:09 UTC. Changes the alpha-array bounds check in the PSD importer.
- [GIMP news](https://www.gimp.org/news/) — read 2026-12-21. The newest listed release is 3.2.8, published 2026-11-02, before the fix commit.
- [Debian tracker](https://security-tracker.debian.org/tracker/CVE-2026-138781) — read 2026-11-30. bookworm, trixie, forky, and sid are all vulnerable.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, checked 2026-11-30. Not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-138781
[commit]: https://gitlab.gnome.org/GNOME/gimp/-/commit/7a5814cf73a6cde176d1ed9c104504fa18b9c5a3
[rhsa-104789]: https://access.redhat.com/errata/RHSA-2026:104789
[rhsa-105998]: https://access.redhat.com/errata/RHSA-2026:105998
