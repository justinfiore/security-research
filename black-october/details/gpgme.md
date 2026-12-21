# GPGME: a long OpenPGP user ID frees memory twice

**Last updated:** 2026-12-21 (America/New_York)

[Main GPGME summary](../black-october-2026.md#gpgme-a-long-openpgp-user-id-frees-memory-twice) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-20 at 19:01:51 CET, Werner Koch announced GPGME 2.3.1. GnuPG calls the bug it fixes a critical security bug. Red Hat, the CNA, published [CVE-2026-129975](https://www.cve.org/CVERecord?id=CVE-2026-129975) on 2026-11-23 and rates it CVSS 3.1 8.1. GnuPG's own announcement still prints no score.

An OpenPGP key with a crafted, very long user ID triggers a double free in two internal readers, the status-line reader and the key-listing reader. GnuPG says that double free can be used to exfiltrate data from an application, for example by sending signed data, and that using it for remote code execution cannot be ruled out. Johan Carlsson found it. GitLab told GnuPG on 2026-11-12. The coordinated date was 2026-11-25; GitLab moved its own update earlier because of Ruby2Shell, and GnuPG disclosed the same day.

The readers start with a 1024-byte buffer and reallocate it when the line is longer. The new pointer is written back to the context only at the end of the function. An early return leaves the context holding the freed block, and releasing the context frees it again.

Affected is every GPGME before 2.3.0, as a shared library, a Windows DLL, or linked into the program. 2.3.0 was never published. The advisory names Gpg4win, GnuPG Desktop, GnuPG VS-Desktop, most mail clients, many XMPP clients, Samba, and Flatpak. GPGMEPP and GPGMEQT do not need their own update. A program that never hands an outside key to GPGME is outside the path the advisory describes.

**CISA KEV:** Not listed (catalog 2026.11.20, checked 2026-11-21). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Reported to GnuPG | 2026-11-12; time/TZ unknown | Johan Carlsson, through GitLab. Planned disclosure was 2026-11-25. [Advisory][adv] |
| GPGME 2.3.1 tagged | 2026-11-19; time/TZ unknown | The changelog date. Not the public announcement. [Advisory][adv] |
| **Public announcement** | **2026-11-20 19:01:51 CET (UTC+01:00)** | Werner Koch, gnupg-announce. Gpg4win 5.1.2 the same day. [Advisory][adv] |
| Debian | 2026-11-20 | DSA-6646-1 at 21:36:59 UTC fixes trixie. DLA-4924-1 fixes bookworm. Forky has no package. [Tracker][tracker] |
| Red Hat, Ubuntu, SUSE, Amazon | 2026-11-20 through 2026-12-16 | Each lists the CVE. Red Hat, Amazon Linux 2, and Amazon Linux 2023 have shipped fixes; the Red Hat CNA marks RHEL 8 and 9 unaffected, and SUSE-SU-2026:6041-1 fixes SLES 12 SP5-LTSS and LTSS Extended Security. The remaining supported SLES lines remain In progress. Red Hat, SUSE, and Amazon score it CVSS 3.1 8.1. |

## Detection

Read the installed library, not the `gpg` binary. On Debian and Ubuntu, `dpkg -l gpgme1.0 libgpgme11` shows the package. On other systems, `gpgme-config --version` or the shared-object name does. A version below 2.3.1 is inside the range the advisory names, including 2.2.0. Debian's fixed packages keep their old upstream numbers: trixie security is `1.24.2-3+deb13u1` and bookworm security is `1.18.0-3+deb12u1`. The main trixie and bookworm repositories are still the vulnerable builds. Sid is fixed at `2.3.1-1`. Forky is fixed again at `2.3.1-1`. The tracker, read 2026-11-27, lists forky and sid together; on 2026-11-26 it had listed forky at `2.2.0-2`, vulnerable.

A program that links GPGME statically, or ships its own copy, does not move when the system package does. The advisory names that case and does not list the programs. Reading the package version changes no state.

## Remediation

1. Update the shared library to **GPGME 2.3.1**. On Windows, install **Gpg4win 5.1.2**, which carries the fixed DLL. On Debian 13 (trixie), install `gpgme1.0` **1.24.2-3+deb13u1** from trixie-security (DSA-6646-1). On Debian 12 (bookworm), install **1.18.0-3+deb12u1** from bookworm-security (DLA-4924-1). Restart the programs that had the library loaded.
2. Rebuild anything linked against GPGME statically, against 2.3.1.
3. The legacy line is **1.24.4**. GnuPG says it cannot guarantee that line will see every later security patch.
4. If the library cannot be updated, the announcement carries a patch GnuPG says likely applies to old versions. There is no configuration workaround.
5. Red Hat scores it CVSS 3.1 8.1. [RHSA-2026:104762](https://access.redhat.com/errata/RHSA-2026:104762), released 2026-12-01, fixes RHEL 10 at `gpgme-1.23.2-6.el10_3.1`. The Red Hat CNA marks RHEL 8 unaffected at `gpgme-1.13.1-3.el8`, supplied by [RHBA-2020:4548](https://access.redhat.com/errata/RHBA-2020:4548), and RHEL 9 unaffected; RHEL 7 remains Affected with no erratum. RHSA-2026:102781 (2026-11-24) fixes `gpgme-main` in Red Hat Hardened Images at 2.3.1-1.hum1, and that is not a RHEL package. Ubuntu's USN-9415-1, dated 2026-12-02, fixes `libgpgme45` 2.1.2-1ubuntu0.1 on 26.10 and 2.0.1-2ubuntu0.1 on 26.04, `libgpgme11t64` 1.18.0-4.1ubuntu4.1 on 24.04, and `libgpgme11` 1.16.0-1.2ubuntu4.3 on 22.04. SUSE-SU-2026:6041-1, released 2026-12-16, fixes SLES 12 SP5-LTSS and SLES 12 SP5 LTSS Extended Security at `gpgme-1.5.1-3.3.1`; its overall state remains Pending and the remaining supported SLES lines it lists remain In progress. [ALAS2-2026-4155](https://alas.aws.amazon.com/AL2/ALAS2-2026-4155.html) and [ALAS2023-2026-3527](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3527.html), both released 2026-12-04, fix Amazon Linux 2 and Amazon Linux 2023. AlmaLinux 10 and Rocky Linux 10 ship the RHEL 10 package; Oracle has no public erratum. Debian testing is fixed again; see the tracker note below.

## Verification

- The running library is 2.3.1 or later, or the Debian package is the security build named above, or Gpg4win is 5.1.2 or later.
- A program you rebuilt reports the new library, not a copy it still ships.
- Do not feed a crafted key to test the bug.

## Compromise response

GnuPG does not report exploitation. An application that imported or listed keys from outside, while it was still on a library before 2.3.1, should be reviewed for data it should not have sent. The update does not show whether that happened.

## Sources

- [GnuPG announcement][adv] — Werner Koch, gnupg-announce, 2026-11-20 19:01:51 CET. Critical, in GnuPG's words. No CVSS score. Fixed in GPGME 2.3.1 and Gpg4win 5.1.2. 2.3.0 was never published. Checksum `1134a407b50204ee6fb9efaa6e1451c2460e543e` for `gpgme-2.3.1.tar.bz2`.
- [CVE-2026-129975](https://www.cve.org/CVERecord?id=CVE-2026-129975) — Red Hat CNA, published 2026-11-23, updated 2026-12-11. CVSS 3.1 8.1. The RHEL 8 `gpgme` entry is unaffected at `0:1.13.1-3.el8`; RHEL 9 is also marked unaffected.
- [DSA-6646-1](https://www.debian.org/security/2026/dsa-6646) — 2026-11-20 21:36:59 UTC. Trixie `1.24.2-3+deb13u1`. Debian says information disclosure, denial of service, and potentially arbitrary code.
- [Debian security tracker][tracker] — checked 2026-11-27. Bookworm security `1.18.0-3+deb12u1` (DLA-4924-1) fixed. Trixie security fixed. Forky and sid are `2.3.1-1`, fixed. On 2026-11-26 the tracker had listed forky at `2.2.0-2`, vulnerable.
- [Red Hat CVE-2026-129975](https://access.redhat.com/security/cve/CVE-2026-129975) — public 2026-11-20. Important, CVSS 3.1 8.1. RHEL 10 is fixed by RHSA-2026:104762 (2026-12-01), `gpgme-1.23.2-6.el10_3.1`; the CNA identifies RHEL 8 as unaffected at `gpgme-1.13.1-3.el8` (RHBA-2020:4548) and RHEL 9 as unaffected. RHEL 7 is still Affected.
- [Ubuntu CVE-2026-129975](https://ubuntu.com/security/CVE-2026-129975) — updated 23 November 2026. Needs evaluation on 20.04 through 26.10. No package.
- [SUSE CVE-2026-129975](https://www.suse.com/security/cve/CVE-2026-129975.html) — page last modified 2026-12-19. Overall state Pending. Released packages are listed for SUSE Liberty Linux 10 and openSUSE Tumbleweed; [SUSE-SU-2026:6041-1](https://www.suse.com/support/update/announcement/2026/suse-su-20266041-1), released 2026-12-16, adds `gpgme-1.5.1-3.3.1` for SLES 12 SP5-LTSS and SLES 12 SP5 LTSS Extended Security. The remaining supported SLES lines it lists remain In progress.
- [Amazon Linux CVE-2026-129975](https://explore.alas.aws.amazon.com/CVE-2026-129975.html) — public 2026-11-23. [ALAS2-2026-4155](https://alas.aws.amazon.com/AL2/ALAS2-2026-4155.html) and [ALAS2023-2026-3527](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3527.html), released 2026-12-04, fix Amazon Linux 2 and Amazon Linux 2023.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.24, released 2026-11-24T17:47:46.199Z, checked 2026-11-24. Not listed.

[adv]: https://lists.gnupg.org/pipermail/gnupg-announce/2026q4/000517.html
[tracker]: https://security-tracker.debian.org/tracker/CVE-2026-129975
