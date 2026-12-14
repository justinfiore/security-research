# LibreOffice: a database document runs a macro

**Last updated:** 2026-12-15 (America/New_York)

[Main LibreOffice summary](../black-october-2026.md#libreoffice-a-database-document-runs-a-macro) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

LibreOffice is the Document Foundation's office suite. On November 16 it published a batch fixed in **26.2.7** and **26.8.2**. The Document Foundation is the CNA and scores eight of the records **CVSS 4.0 High**, all 7.3 or higher. NVD has not scored them.

[CVE-2026-84443](https://www.cve.org/CVERecord?id=CVE-2026-84443) is the one the records title. A Base document binds a macro to an event such as opening the document, and that macro ran without the macro security setting. Opening or converting the document can run any command. The same score, 8.5, covers five more that also run code from a document: [CVE-2026-101892](https://www.cve.org/CVERecord?id=CVE-2026-101892) (a form control in an ODF document), [CVE-2026-101930](https://www.cve.org/CVERecord?id=CVE-2026-101930) (a macro bound to an HTML document event), [CVE-2026-104007](https://www.cve.org/CVERecord?id=CVE-2026-104007) (the JDBC driver path of a database document), [CVE-2026-104692](https://www.cve.org/CVERecord?id=CVE-2026-104692) (a Java method call in an HSQLDB database), and [CVE-2026-104920](https://www.cve.org/CVERecord?id=CVE-2026-104920) (a Calc data link that loads remote Java). [CVE-2026-100101](https://www.cve.org/CVERecord?id=CVE-2026-100101) is 8.4: on Linux and other Unix-like systems, emailing a document can run a command through the file name. [CVE-2026-108169](https://www.cve.org/CVERecord?id=CVE-2026-108169) is 7.3: a web query file given on the command line runs code. The same releases fix five more that the CNA scores 6.7 or lower. They are named in Sources and are not the reason for this entry.

The CVE records say the 26.2 series before 26.2.7 and the 26.8 series before 26.8.2 are affected, and they do not say whether an older line is. The person at the computer has to open the document, or start the conversion. The vendor's advisory says the fixes make Base event macros follow the same security setting as other documents.

On November 30, The Document Foundation announced two more flaws. [CVE-2026-104815](https://www.cve.org/CVERecord?id=CVE-2026-104815), fixed in **26.8.2**, lets a crafted Calc data source name a local folder of text files; its contents can reach the document or an export such as a PDF before the user permits link updates. [CVE-2026-126796](https://www.cve.org/CVERecord?id=CVE-2026-126796), fixed in **26.8.3**, lets a Writer document register its embedded database under a document-chosen name, replacing a database in the user's settings and causing checks that trust registered databases to trust it. The CNA records list 26.2 through 26.2.7 as affected by both; 26.8 before 26.8.2 is affected by CVE-2026-104815 and 26.8 before 26.8.3 by CVE-2026-126796.

**26.2 reached end of life on November 30, 2026** and no longer receives bug fixes or security updates. The Document Foundation recommends **26.8.3** for all users; it includes the fixes for this entry and both newer CVEs.

**CISA KEV:** Not listed (catalog 2026.11.13, checked 2026-11-17) for any of the thirteen. The Document Foundation does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-11-16 16:40:34 UTC** | The Document Foundation published the CVE records and the advisory. [CVE-2026-84443](https://www.cve.org/CVERecord?id=CVE-2026-84443) |
| Debian trixie | 2026-11-18; time/TZ unknown | DSA-6635-1 fixes the batch in `4:25.2.3-2+deb13u12`. Bookworm is still vulnerable. |
| openSUSE Tumbleweed | 2026-11-24 00:00 UTC | SUSE published [openSUSE-SU-2026:12666-1](https://ftp.suse.com/pub/projects/security/osv/openSUSE-SU-2026:12666-1.json). Its `libreoffice` package is fixed at `26.8.3.1-1.1`. |
| New security advisories | 2026-11-30; time/TZ unknown | The Document Foundation announced CVE-2026-104815 (fixed in 26.8.2) and CVE-2026-126796 (fixed in 26.8.3). |
| 26.2 end of life | 2026-11-30; time/TZ unknown | The Document Foundation says 26.2.x no longer receives bug fixes or security updates. |
| **Last updated** | **2026-12-15 (America/New_York)** | 26.8.3 is the recommended release and fixes the two new CVEs; added the released openSUSE Tumbleweed package floor. |

## Detection

Read **Help, About LibreOffice**. **26.8.3 or later** includes all fixes described here. 26.8.2 remains affected by CVE-2026-126796; 26.8.1 and earlier are also affected by CVE-2026-104815. Every 26.2.x release is unsupported after November 30, and the CNA records list 26.2 through 26.2.7 as affected by both new CVEs. A Linux package can carry a fix under an older number, so check its vendor advisory. Debian published [DSA-6635-1](https://www.debian.org/security/2026/dsa-6635) on 2026-11-18: trixie is fixed in `4:25.2.3-2+deb13u12` for the November 16 batch. The tracker still lists bookworm `4:7.4.7-1+deb12u14` as vulnerable. Ubuntu's page, last updated November 17, still says every release needs evaluation. On openSUSE Tumbleweed, run `rpm -q libreoffice`: SUSE lists `libreoffice-26.8.3.1-1.1` or later as fixed for CVE-2026-84443. Confirm SUSE's status for CVE-2026-104815 and CVE-2026-126796 before treating that package as covering them.

## Remediation

1. Install **26.8.3 or later** and restart LibreOffice. Do not remain on 26.2: it is end of life and CVE-2026-104815 and CVE-2026-126796 have no 26.2 fix. The Document Foundation recommends 26.8.3 for all users.
2. On openSUSE Tumbleweed, use the normal system update to install `libreoffice` **26.8.3.1-1.1 or later** and the matching installed LibreOffice components. SUSE lists that floor as released for CVE-2026-84443; check SUSE's pages for CVE-2026-104815 and CVE-2026-126796 before relying on it for those.
3. A headless conversion service that runs `soffice` is in scope. Restart it on the new build.
4. Until the update, do not open an unexpected Base, HTML, Calc data-source, or Writer document with an embedded database. That is not the fix.

## Verification

- About shows 26.8.3 or later. For a distribution package with a different version string, confirm its advisory includes every relevant fix.
- On openSUSE Tumbleweed, `rpm -q libreoffice` reports `libreoffice-26.8.3.1-1.1` or later.
- Do not open a crafted document to confirm the macro no longer runs.

## Compromise response

The Document Foundation publishes no indicator and does not report exploitation. If a Base, HTML, Calc data-source, or Writer document with an embedded database from an untrusted sender was opened before the update, review what ran afterward and any document exports or changed database registrations. The update does not remove a command that already ran.

## Sources

- [CVE-2026-84443](https://www.cve.org/CVERecord?id=CVE-2026-84443) — Document Foundation, published 2026-11-16 16:40:34 UTC. CVSS 4.0 8.5. Base event macros skip the security setting. Affected 26.2 before 26.2.7 and 26.8 before 26.8.2.
- [LibreOffice security advisories](https://www.libreoffice.org/about-us/security/advisories/) — announced Nov 16, 2026, fixed in 26.2.7/26.8.2. The same section lists the other twelve.
- [CVE-2026-104815 advisory](https://www.libreoffice.org/about-us/security/advisories/cve-2026-104815) — Document Foundation, announced 2026-11-30, fixed in 26.8.2. A Calc data source could read a local text-file folder before link updates were allowed.
- [CVE-2026-126796 advisory](https://www.libreoffice.org/about-us/security/advisories/cve-2026-126796) — Document Foundation, announced 2026-11-30, fixed in 26.8.3. An embedded Writer database could replace a registered database chosen by name.
- [LibreOffice 26.8.3 announcement](https://blog.documentfoundation.org/blog/2026/11/12/announcement-of-libreoffice-26-8-3/) — Document Foundation. Recommends 26.8.3 for all users; 26.2 support ended 2026-11-30 and has no further bug or security updates.
- The other High records, same CNA, same versions, same time: [CVE-2026-100101](https://www.cve.org/CVERecord?id=CVE-2026-100101) (8.4), [CVE-2026-101892](https://www.cve.org/CVERecord?id=CVE-2026-101892) (8.5), [CVE-2026-101930](https://www.cve.org/CVERecord?id=CVE-2026-101930) (8.5), [CVE-2026-104007](https://www.cve.org/CVERecord?id=CVE-2026-104007) (8.5), [CVE-2026-104692](https://www.cve.org/CVERecord?id=CVE-2026-104692) (8.5), [CVE-2026-104920](https://www.cve.org/CVERecord?id=CVE-2026-104920) (8.5), [CVE-2026-108169](https://www.cve.org/CVERecord?id=CVE-2026-108169) (7.3).
- The same releases, scored below 7.0 by the CNA: [CVE-2026-101929](https://www.cve.org/CVERecord?id=CVE-2026-101929) (5.4), [CVE-2026-101933](https://www.cve.org/CVERecord?id=CVE-2026-101933) (5.4), [CVE-2026-104933](https://www.cve.org/CVERecord?id=CVE-2026-104933) (6.7), [CVE-2026-18563](https://www.cve.org/CVERecord?id=CVE-2026-18563) (5.4), [CVE-2026-97892](https://www.cve.org/CVERecord?id=CVE-2026-97892) (5.4).
- [LibreOffice download](https://www.libreoffice.org/download/download-libreoffice/) — read 2026-11-17. Offered 26.8.3 and 26.2.7; 26.2 is now end of life.
- [SUSE CVE-2026-84443](https://www.suse.com/security/cve/CVE-2026-84443) — primary SUSE status page, last modified 2026-11-25. It lists released openSUSE Tumbleweed `libreoffice` and component packages at `26.8.3.1-1.1` or later, patchname `openSUSE-Tumbleweed-2026-12666`.
- [openSUSE-SU-2026:12666-1](https://ftp.suse.com/pub/projects/security/osv/openSUSE-SU-2026:12666-1.json) — SUSE-published advisory JSON, 2026-11-24 00:00 UTC. It includes CVE-2026-84443 and sets the Tumbleweed `libreoffice` fixed version to `26.8.3.1-1.1`.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.13, released 2026-11-13T20:24:18.3008Z, checked 2026-11-17. None of the thirteen is listed.
