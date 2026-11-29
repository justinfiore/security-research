# Smb4K: the mount helper still allows SMB1

**Last updated:** 2026-11-29 (America/New_York)

[Main Smb4K summary](../black-october-2026.md#smb4k-the-mount-helper-still-allows-smb1) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**MITRE rates [CVE-2026-138341](https://www.cve.org/CVERecord?id=CVE-2026-138341) CVSS 3.1 7.0 High.** The vector is `CVSS:3.1/AV:L/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H`. In KDE Smb4K before **4.0.7**, the mount helper still accepts a request to mount a share with an SMB protocol version older than 2.1, including SMB1. The record says this is an incomplete fix for [CVE-2025-66003](https://www.cve.org/CVERecord?id=CVE-2025-66003). The fixing commit, `9cf2419f`, removes the `vers` mount option from the helper's allow list and says the protocol version of 2.1 or newer is negotiated during the connection. Debian lists `smb4k` **4.0.7-1** as the first fixed package. Forky and sid are at **4.0.8-1**, which the tracker marks fixed. Trixie, including trixie security, is **4.0.0-1+deb13u1** and is still vulnerable. Bookworm is not in the tracker entry.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-29) for CVE-2026-138341. The record does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Fixing commit | date not established from the sources read | Commit `9cf2419f` drops the `vers` option. The tag page says the 4.0.7 tag was updated two months before it was read on 2026-11-29, and does not print a date. [Commit][commit] |
| **Public announcement** | **2026-11-29; time/TZ unknown** | MITRE published [CVE-2026-138341][cve]. CVSS 3.1 7.0. Debian's tracker lists the same day. |
| **Last updated** | **2026-11-29 (America/New_York)** | New item. Trixie is still vulnerable. |

## Detection

Read the installed `smb4k` version. A host that does not run Smb4K is outside this.

| Install | Status |
|---|---|
| Smb4K before 4.0.7 | Inside CVE-2026-138341. |
| Debian trixie, `smb4k` 4.0.0-1+deb13u1 | Vulnerable, per the tracker read 2026-11-29. |
| Debian forky and sid, `smb4k` 4.0.8-1 | Fixed. |
| 4.0.7 or later from upstream | Fixed. |

A version you cannot read is unknown, not safe. This is the helper that mounts shares, not the Samba server.

## Remediation

1. Install Smb4K **4.0.7 or later**. On Debian forky or sid, `smb4k` **4.0.8-1** already contains it.
2. On Debian trixie there is no fixed package yet. A trixie host that must mount SMB shares should not stay on 4.0.0-1+deb13u1 if a newer build can be installed from a source the operator trusts. Do not treat the tracker row as a package that exists.
3. The update does not show whether a share was already mounted with SMB1.

## Verification

`smb4k` reports **4.0.7 or later**, or the Debian package is **4.0.8-1 or later**. On trixie, 4.0.0-1+deb13u1 is still inside it. Do not mount a share with an old protocol version to test it.

## Compromise response

A local user who could reach the helper before the update may already have mounted a share with SMB1. The update does not unmount it. Review mounts made while a build before 4.0.7 was installed.

## Sources

- [CVE-2026-138341][cve] — MITRE, published 2026-11-29. CVSS 3.1 7.0 High (`CVSS:3.1/AV:L/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H`). Before 4.0.7. Incomplete fix for CVE-2025-66003.
- [Commit 9cf2419f][commit] — removes the `vers` mount option. The message says the protocol version of 2.1 or newer is negotiated during the connection.
- [Smb4K 4.0.7 tag](https://invent.kde.org/network/smb4k/-/tags/4.0.7) — tag message "Smb4K 4.0.7". The page, read 2026-11-29, says the tag was updated two months earlier and does not print a calendar date.
- [Debian security tracker][deb] — read 2026-11-29. trixie 4.0.0-1+deb13u1 vulnerable. forky and sid 4.0.8-1 fixed. Unstable fixed at 4.0.7-1. Bookworm is not listed.
- [CISA KEV JSON feed][kev] — not listed (catalog 2026.11.27, checked 2026-11-29).

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-138341
[commit]: https://invent.kde.org/network/smb4k/-/commit/9cf2419fa44821143783daac846e616d88063864
[deb]: https://security-tracker.debian.org/tracker/CVE-2026-138341
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
