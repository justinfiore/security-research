# libslirp: ICMP error quoting reads past the packet

**Last updated:** 2026-12-14 (America/New_York)

[Main libslirp summary](../black-october-2026.md#libslirp-icmp-error-quoting-reads-past-the-packet) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-120830](https://www.cve.org/CVERecord?id=CVE-2026-120830): Red Hat (CNA) CVSS 3.1 7.4 High (CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N). SUSE's 2026-12-09 advisory lists an NVD CVSS 3.1 score of 7.4.** `icmp_forward_error()` copied the quoted IPv4 packet using the length in the IP header and did not clamp it to the buffer it actually held. A truncated packet makes that an out-of-bounds heap read. The bytes come back inside the ICMP error returned to the guest or container. Red Hat's vector is adjacent network, not remote over the internet. Red Hat says RHEL 8, 9, and 10, and OpenShift Container Platform 4 and 5, are affected, and that it has no workaround. The CNA record names no fixed package. [CVE][cve] [Red Hat][rh] [SUSE advisory][suse-advisory]

The CVE record points to the fixing commit. Debian's tracker, read 2026-12-14, lists bookworm 4.7.0-1 and trixie 4.8.0-1+deb13u1 as vulnerable; forky and sid are fixed at **4.9.8-1**. Its fixed-version metadata identifies **4.9.7-1** as the first fixed Debian source package. [SUSE-SU-2026:5675-1][suse-advisory], released 2026-12-09, explicitly fixes this CVE with `libslirp0-4.7.0+44-150500.4.8.1` (and, where applicable, `libslirp-devel`). Its affected-product list covers openSUSE Leap 15.5; SLE 15 SP5 Server (including LTSS), Server for SAP Applications, and High Performance Computing variants; SLE 15 SP6 Server (including LTSS) and Server for SAP Applications; and SLE 15 SP7 Basesystem Module, Desktop, Real Time, Server, and Server for SAP Applications. This is a fixed backport despite its upstream-looking version. Cross-distribution tracking remains **awaiting-distros**: Debian bookworm and trixie remain vulnerable, and Red Hat still names no fixed package for its affected products. The upstream GitLab changelog and tag pages returned a quick-verification challenge on 2026-12-11, so the previously recorded 4.9.7 release date and changelog text could not be freshly verified there. [Debian tracker][debian] [SUSE advisory][suse-advisory] [Commit][commit]

**CISA KEV:** Not listed (catalog 2026.12.10, checked 2026-12-11). Red Hat does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Upstream fix | 2026-10-30 02:22 +0100 | The previously recorded tag is v4.9.7, and the CVE record and Debian tracker identify commit `21b33a6`. GitLab's tag and changelog pages returned a quick-verification challenge on 2026-12-11, so the release metadata was not freshly verified. [CVE][cve] [Debian tracker][debian] [Tag][tag] |
| CVE published | 2026-11-03; time/TZ unknown | Red Hat CNA, CVSS 3.1 7.4. No fixed Red Hat package named. [CVE][cve] |
| SUSE fixed package | 2026-12-09 10:25:31Z | SUSE-SU-2026:5675-1 released `libslirp0-4.7.0+44-150500.4.8.1` for Leap 15.5 and its listed SLE 15 SP5, SP6, and SP7 products. [SUSE advisory][suse-advisory] |
| Debian tracker checked | 2026-12-14; time/TZ unknown | bookworm and trixie are vulnerable; forky and sid are fixed at 4.9.8-1. The tracker records 4.9.7-1 as the first fixed source version. [Debian tracker][debian] |

## Detection

1. Read the libslirp version linked into QEMU, rootless Podman, or any other user-mode network stack. `pkg-config --modversion slirp`, or the package manager: `dpkg -l libslirp0`, `rpm -q libslirp`. Debian identifies 4.9.7-1 as its first fixed source package; its current fixed forky and sid package is 4.9.8-1. A distribution can carry the commit under an older version number: SUSE-SU-2026:5675-1 supplies `libslirp0-4.7.0+44-150500.4.8.1` for Leap 15.5 and the listed SLE 15 SP5/SP6/SP7 products. Trust a package changelog or advisory that names CVE-2026-120830 over the version alone.
2. The reach is a guest or container that can send a truncated IPv4 packet through slirp. It is not a remote internet service.
3. Red Hat's record still gives its affected products a default status of affected and names no fixed package. Cross-distribution tracking is **awaiting-distros** while Debian bookworm/trixie and Red Hat lack fixes; do not interpret SUSE's backport as a fix for those distributions.

## Remediation

1. On a product listed in [SUSE-SU-2026:5675-1][suse-advisory], install `libslirp0-4.7.0+44-150500.4.8.1` or later, using the advisory's applicable `zypper` patch (for Leap 15.5: `zypper in -t patch SUSE-2026-5675`). On Debian forky or sid, install 4.9.8-1 or later. Otherwise install a distribution package whose changelog or advisory names CVE-2026-120830. Restart the QEMU or Podman processes that had the library loaded.
2. Debian bookworm and trixie, and the affected Red Hat products, have no named fixed package. Keep the status **awaiting-distros** for those lines until their vendors publish one. Until then, Red Hat says it has no workaround that meets its bar. Do not treat a firewall rule on the host as a fix for traffic a guest sends into slirp.

## Verification

- The loaded library is the vendor-fixed package: on the Leap 15.5 and SLE 15 SP5/SP6/SP7 products listed by SUSE-SU-2026:5675-1, `libslirp0-4.7.0+44-150500.4.8.1` or later; on Debian forky/sid, 4.9.8-1 or later; or a package changelog/advisory that names the CVE.
- A guest still gets an address and can ping its gateway. Do not send a truncated packet to test this.

## Compromise response

The flaw leaks host memory into a packet the guest receives. It does not, on the CNA's description, write memory or run code.

- A guest or container that was not trusted, and that used slirp before the update, may have received bytes from the host process heap. What those bytes were is not something the log will show.
- Rotate credentials that lived in the memory of the process doing user-mode networking if that guest was untrusted.

## Sources

- [CVE-2026-120830][cve] — Red Hat CNA, CVSS 3.1 7.4, published 2026-11-03.
- [Red Hat CVE page][rh] — no workaround; score marked preliminary.
- [SUSE-SU-2026:5675-1][suse-advisory] — released 2026-12-09; `libslirp0-4.7.0+44-150500.4.8.1` fixes this CVE for Leap 15.5 and the listed SLE 15 SP5/SP6/SP7 products.
- [Debian tracker][debian] — checked 2026-12-14: bookworm/trixie vulnerable; forky/sid fixed at 4.9.8-1; 4.9.7-1 is the recorded first fixed source version.
- [libslirp changelog][log] and [tag][tag] — previously cited for 4.9.7 and the ICMP fix; both returned GitLab's quick-verification challenge on 2026-12-11, so they were not freshly verified.
- [Commit 21b33a6][commit] — the change the CNA cites.
- [CISA KEV JSON feed][kev] — catalog 2026.12.10, not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-120830
[rh]: https://access.redhat.com/security/cve/CVE-2026-120830
[log]: https://gitlab.freedesktop.org/slirp/libslirp/-/blob/master/CHANGELOG.md
[tag]: https://gitlab.freedesktop.org/slirp/libslirp/-/tags/v4.9.7
[commit]: https://gitlab.freedesktop.org/slirp/libslirp/-/commit/21b33a6c5588af9f58d15e528fdc1019452708e4
[suse-advisory]: https://www.suse.com/support/update/announcement/2026/suse-su-20265675-1/
[debian]: https://security-tracker.debian.org/tracker/CVE-2026-120830
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
