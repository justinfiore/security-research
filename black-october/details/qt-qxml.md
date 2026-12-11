# Qt: a document parsed by QXmlSimpleReader exhausts memory

**Last updated:** 2026-12-11 (America/New_York)

[Main Qt summary](../black-october-2026.md#qt-a-document-parsed-by-qxmlsimplereader-exhausts-memory) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-105925](https://www.cve.org/CVERecord?id=CVE-2026-105925) is in Qt's `QXmlSimpleReader`. The Qt Group is the CNA and rates it **CVSS 4.0 8.2 High**. The vector is `CVSS:4.0/AV:L/AC:L/AT:N/PR:N/UI:P/VC:N/VI:N/VA:H/SC:N/SI:N/SA:H/R:U/U:Green`. A document parsed with `QXmlSimpleReader::parse()` can make the parser allocate without a bound, exhaust memory, and stop the application and possibly the machine it runs on. The person at the computer has to get the application to parse the document. Confidentiality and integrity are not in the impact.

It is in the Qt XML module on Qt 5 and in the Qt 5 Core Compatibility APIs module on Qt 6. Affected: **5.0.0 before 6.8.10**, **6.9.0 before 6.11.3**, and **6.12.0 before 6.12.1**. Everything before 5.0.0 is listed as unknown. The fix is **Qt 6.8.10, 6.11.3, or 6.12.1** or later. The advisory also links patch sets for dev, 6.12, 6.11, and 6.8 LTS. Qt 5 has no new release; the advisory's mitigation is to parse only trusted documents with `QXmlSimpleReader` until a fix is applied.

The Qt Group's blog published two related `QXmlSimpleReader` and codec advisories earlier in the same week. [CVE-2026-97845](https://www.cve.org/CVERecord?id=CVE-2026-97845), published November 12, is uncontrolled recursion and is scored 4.3 Medium. [CVE-2026-103645](https://www.cve.org/CVERecord?id=CVE-2026-103645), published November 13, is an integer overflow scored 1.1 Low and only affects ICU builds. Neither meets the High threshold. Both are fixed in the same 6.8.10 and 6.11.3 releases that fix this one, and 6.12.0 already contains them, so a machine that moves to 6.12.1 picks up all three.

**CISA KEV:** Not listed (catalog 2026.11.13, checked 2026-11-16). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| CVE-2026-97845 advisory | 2026-11-12; time/TZ unknown | Uncontrolled recursion in the same class. CVSS 4.0 4.3 Medium. [Qt][97845] |
| CVE-2026-103645 advisory | 2026-11-13; time/TZ unknown | Integer overflow in `QTextCodec`. CVSS 4.0 1.1 Low. ICU builds only. [Qt][103645] |
| **Public announcement** | **2026-11-16; time/TZ unknown** | The Qt Group published the advisory and the CVE record. NVD's published time is 08:16 UTC. [Qt][adv] |
| Distribution trackers | 2026-11-22; time unknown | Ubuntu, Debian, SUSE, and Red Hat now list the CVE. None names a released package. [Ubuntu][ubuntu] |
| Debian unstable | 2026-11-21 02:32:57 UTC | `qt6-5compat` 6.11.2-5 entered sid. The changelog, dated 2026-11-20, names CVE-2026-105925. |
| **Debian unstable** | **2026-11-28 00:19:04 UTC** | `qt6-5compat` 6.11.2-6 entered sid. The changelog names CVE-2026-97845, not CVE-2026-105925. The tracker still lists sid fixed for CVE-2026-105925 at 6.11.2-6, and forky stays 6.11.2-5. [Debian](https://tracker.debian.org/news/1829611/accepted-qt6-5compat-6112-6-source-into-unstable/) |
| Ubuntu | 2026-11-30; time unknown | USN-9223-1 lists Ubuntu Pro ESM Apps fixes for 22.04, 24.04, and 26.04 LTS. [Ubuntu notice][usn] |
| RHEL 10 | 2026-12-01; time unknown | RHSA-2026:105914. `qt6-qt5compat-6.10.1-2.el10_3.1`. At that time, RHEL 8 and 9 had none. |
| Ubuntu Pro ESM | 2026-12-11; time unknown | USN-9721-1 lists Qt 5 fixes for 20.04 and 18.04 LTS. [Ubuntu notice][usn-9721] |
| RHEL 8 | 2026-12-07; time unknown | RHSA-2026:109323 fixes the flaw in `qt5-qtbase-5.15.3-12.el8_10`. [Red Hat][rhsa] |
| **Last updated** | **2026-12-11 (America/New_York)** | Ubuntu Pro ESM, Red Hat, and Debian tracker status checked. |

## Detection

Read the Qt version the application actually loads, not the one a package manager happens to list first. `qmake -query QT_VERSION` or the version resource of `Qt6Core` answers for a build that ships its own Qt. A distribution package is a fix only on the line that shipped one. Checked 2026-12-11: Debian's tracker lists `qt6-5compat` fixed in forky and sid; it lists Qt 5 fixed only in sid at `qtbase-opensource-src` 5.15.19+dfsg-10. Bookworm and trixie remain vulnerable. Ubuntu's tracker lists Ubuntu Pro ESM Apps fixes for `qtbase-opensource-src` on 18.04, 20.04, 22.04, 24.04, and 26.04 LTS; 16.04 is ignored and 26.10 is vulnerable. SUSE marks every listed line Affected and the overall status Pending. Red Hat rates it Moderate, CVSS 3.1 5.5. RHSA-2026:109323 fixes RHEL 8 with `qt5-qtbase-5.15.3-12.el8_10`; RHSA-2026:105914 fixes RHEL 10 with `qt6-qt5compat-6.10.1-2.el10_3.1`. Coverage not named above remains unresolved here. SUSE and Red Hat rescore the same flaw 5.5. The Qt Group's 8.2 is the score this guide follows.

An application that never calls `QXmlSimpleReader::parse()` does not reach the flaw. Confirm that before treating every Qt install as exposed.

## Remediation

1. Update to **Qt 6.8.10, 6.11.3, or 6.12.1** or later, and ship that build. The advisory's patch archives are the alternative for a tree you compile yourself. On Debian, use the tracker-listed fixed package for the installed release. On RHEL 8, install `qt5-qtbase-5.15.3-12.el8_10` from RHSA-2026:109323; on RHEL 10, install `qt6-qt5compat-6.10.1-2.el10_3.1` from RHSA-2026:105914. On Ubuntu, use the fixed packages below. Debian bookworm and trixie and SUSE still have no package listed here; coverage not named above remains unresolved.
2. On Qt 5, which has no release named here, stop parsing untrusted documents with `QXmlSimpleReader`.
3. The update does not restart a process that already exhausted memory. Restart it.

Ubuntu's [USN-9223-1][usn] and [USN-9721-1][usn-9721] list these binary package versions for the affected Qt 5 and Qt 6 compatibility libraries. They are Ubuntu Pro fixes via ESM Apps, not generally available community updates; the notices say a community fix might become available later.

| Ubuntu release | Qt 5 XML package | Qt 6 compatibility package |
|---|---|---|
| 26.04 LTS | `libqt5xml5t64` 5.15.18+dfsg-1ubuntu1+esm1 | `libqt6core5compat6` 6.10.2-1ubuntu0.26.04.1~esm2 |
| 24.04 LTS | `libqt5xml5t64` 5.15.13+dfsg-1ubuntu1+esm2 | `libqt6core5compat6` 6.4.2-4ubuntu0.24.04.1~esm2 |
| 22.04 LTS | `libqt5xml5` 5.15.3+dfsg-2ubuntu0.2+esm4 | `libqt6core5compat6` 6.2.4-1ubuntu0.22.04.1~esm2 |
| 20.04 LTS | `libqt5xml5` 5.12.8+dfsg-0ubuntu2.1+esm5 | — |
| 18.04 LTS | `libqt5xml5` 5.9.5+dfsg-0ubuntu2.6+esm3 | — |

The notice also lists Qt 6 XML packages for multiple CVEs; the CVE-2026-105925 tracker identifies `qt6-5compat` and `qtbase-opensource-src`, not `qt6-base`, for this flaw.

## Verification

For an upstream build, the running build reports 6.8.10, 6.11.3, 6.12.1, or later. For RHEL 8, verify `qt5-qtbase-5.15.3-12.el8_10` is installed. For Ubuntu's backports, check the installed binary package version against the table and confirm the application loads that library; an upstream version number alone will not identify the backport. Restart affected processes after updating. Do not feed the parser a document to test it.

## Compromise response

The result is memory exhaustion, not code execution. No source reports exploitation. A process that died this way needs a restart after the update, not a rebuild of the host.

## Sources

- [Qt advisory, CVE-2026-105925][adv] — published 2026-11-16. CVSS 4.0 8.2. Fixed in 6.8.10, 6.11.3, and 6.12.1.
- [CVE-2026-105925](https://www.cve.org/CVERecord?id=CVE-2026-105925) — Qt Group, published 2026-11-16. Same score. Affected 5.0.0 before 6.8.10, 6.9.0 before 6.11.3, 6.12.0 before 6.12.1.
- [Qt advisory, CVE-2026-97845][97845] — published 2026-11-12. CVSS 4.0 4.3 Medium.
- [Qt advisory, CVE-2026-103645][103645] — published 2026-11-13. CVSS 4.0 1.1 Low.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.20, released 2026-11-20T17:48:39.1516Z, read 2026-11-22. CVE-2026-105925 is not in it.
- [Ubuntu CVE-2026-105925][ubuntu] — read 2026-12-11. Lists Pro ESM Apps fixes, vulnerable 26.10 packages, and 16.04 ignored.
- [Ubuntu USN-9223-1][usn] — published 2026-11-30; read 2026-12-06. Lists the binary package versions and Pro ESM Apps availability.
- [Ubuntu USN-9721-1][usn-9721] — read 2026-12-11. Lists Qt 5 Ubuntu Pro ESM package versions for 20.04 and 18.04 LTS.
- [Red Hat RHSA-2026:109323][rhsa] — issued 2026-12-07. Fixes RHEL 8 with `qt5-qtbase-5.15.3-12.el8_10`.
- [Debian security tracker](https://security-tracker.debian.org/tracker/CVE-2026-105925) — read 2026-12-11. `qt6-5compat` is fixed in forky and sid; Qt 5 is fixed in sid at `qtbase-opensource-src` 5.15.19+dfsg-10. Bookworm and trixie are vulnerable.
- [Debian, qt6-5compat 6.11.2-6](https://tracker.debian.org/news/1829611/accepted-qt6-5compat-6112-6-source-into-unstable/) — accepted into unstable 2026-11-28 00:19:04 UTC. The changelog names CVE-2026-97845.
- [SUSE CVE-2026-105925](https://www.suse.com/security/cve/CVE-2026-105925.html) — read 2026-11-22. Pending. SUSE's score is CVSS 3.1 5.5.
- [Red Hat CVE-2026-105925](https://access.redhat.com/security/cve/CVE-2026-105925) — read 2026-11-22. Moderate, CVSS 3.1 5.5; no erratum was listed then.

[adv]: https://www.qt.io/blog/security-advisory-cve-2026-105925
[ubuntu]: https://ubuntu.com/security/CVE-2026-105925
[usn]: https://ubuntu.com/security/notices/USN-9223-1
[usn-9721]: https://ubuntu.com/security/notices/USN-9721-1
[rhsa]: https://access.redhat.com/errata/RHSA-2026:109323
[97845]: https://www.qt.io/blog/security-advisory-cve-2026-97845
[103645]: https://www.qt.io/blog/security-advisory-cve-2026-103645
