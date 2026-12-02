# Linux kernel: USB2Shell - a USB device runs a command as root

**Last updated:** 2026-12-02 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-usb2shell---a-usb-device-runs-a-command-as-root) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Red Hat rates [CVE-2026-98232](https://www.cve.org/CVERecord?id=CVE-2026-98232) **Important, CVSS 3.1 8.4 High**. The vector is `CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. kernel.org is the CNA and publishes no score. A USB storage device that says it is an ATA device with Command Duration Limits support makes `scsi_cdl_enable()` trust the lengths in a MODE SENSE reply. Those lengths index a 64-byte stack buffer. The kernel does this while it scans the device, before anyone logs in, mounts a filesystem, or opens the block device. Drivesec showed a Cynthion device reading kernel stack and, after the device was unplugged, running a command the device supplied as root on a stock Debian `6.12.22+bpo-amd64` kernel with KASLR on. The researchers say the exploit is probabilistic and a miss does not crash the host. SUSE and Amazon Linux score the same flaw CVSS 3.1 5.7, attack vector Physical, and Ubuntu rates the priority Medium. NVD has not scored it. This is not the [November 30 set](linux-november-30.md).

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). Drivesec and The Hacker News report no in-the-wild attacks. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Introduced | Linux 6.5; time unknown | The record marks 6.5 affected and everything before it unaffected. |
| Found | 2026-08-26; time/TZ unknown | Drivesec. Root execution on hardware is 2026-08-28. |
| Fix committed | 2026-09-09; time unknown | Commit `3d676e458fe0`, in 7.3-rc4. [Commit](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3d676e458fe0c566f5a62753dc696b6a862fc412) |
| **Record published** | **2026-10-06; time unknown** | kernel.org. Updated 2026-10-19. No CVSS. |
| RHEL 9 erratum | 2026-11-19; time unknown | RHSA-2026:100662, Important. `kernel-5.14.0-741.24.1.el9_9`. |
| **Public write-up** | **2026-11-30; time/TZ unknown** | Drivesec, [usb2shell.com](https://usb2shell.com/). |
| **Last updated** | **2026-12-02 (America/New_York)** | Red Hat's product state, SUSE's pending lines, and the rebuild errata. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. A kernel older than 6.5 never contained the code. A distribution can backport the feature, or the fix, into a kernel whose version number says otherwise, so the version is not the verdict. Match the build to a vendor advisory that names CVE-2026-98232.
3. The flaw fires only when all three are true: the kernel contains the code and not the fix, `usb-storage` or `uas` is built in or loads automatically, and someone can plug a device into a USB port or attach a virtual USB device to a guest.
4. Drivesec publishes `usb2shell-check.sh`. Read it before running it. A flag from that script means the running kernel still looks vulnerable, not that a device was plugged in.

A host with no USB controller and no way to attach an emulated USB device is outside the path Red Hat and Drivesec describe. That is a deployment fact, not a patched kernel.

## Remediation

Reboot into a kernel whose changelog names CVE-2026-98232. Installing the package does not fix a running host. Until that kernel is booted, Drivesec's mitigation is to stop `usb-storage` and `uas` from loading where mass storage is not needed, or to refuse unlisted devices with USBGuard or `authorized_default=0`. Neither is the fix.

| Distribution | Status, checked 2026-12-02 | Source |
|---|---|---|
| Upstream | Fixed in 6.6.158, 6.12.112, 6.18.54, 7.2.8, and 7.3. Kernels before 6.5 are not affected. | [CVE record][cve] |
| RHEL 9 | Fixed by [RHSA-2026:100662](https://access.redhat.com/errata/RHSA-2026:100662) (2026-11-19), `kernel-5.14.0-741.24.1.el9_9`. RHEL 9.8 EUS is `kernel-5.14.0-687.69.1.el9_8` (RHSA-2026:102710, 2026-11-24). Red Hat scores it 8.4 Important. | [Red Hat][rh] |
| RHEL 8 | Red Hat's security-data API marks RHEL 8 `kernel` and `kernel-rt` Not affected. | [Red Hat][rh] |
| RHEL 10 | Fixed by RHSA-2026:102168 (2026-11-23), `kernel-6.12.0-264.19.1.el10_3`. RHEL 10.2 EUS is `kernel-6.12.0-211.76.1.el10_2` (RHSA-2026:102090). OpenShift 4 and 5 `openshift/ose-rhel-coreos-9` are still Affected, with no fix. | [Red Hat][rh] |
| Ubuntu | The generic kernel is fixed on 26.04 at `7.0.0-42.42` and on 24.04 at `6.8.0-149.149`. 22.04's generic kernel is not affected; its HWE kernel is fixed at `6.8.0-149.149~22.04.1`. 26.10 is not affected. Priority Medium. Still vulnerable, with work in progress: `linux-nvidia` on 26.04, `linux-nvidia-7.0` and `linux-xilinx` on 24.04, `linux-nvidia-bos` on 26.04, and `linux-azure-nvidia` on 24.04. | [Ubuntu][ubuntu] |
| Debian | Not affected on bookworm's 6.1 kernel. Trixie is fixed at `linux` 6.12.113-1 (DSA-6568-1). Bookworm's `linux-6.12` is fixed at 6.12.113-1~deb12u1 (DLA-4850-1). Forky and sid are fixed at 7.3.6-1. | [Debian][debian] |
| SUSE | The page is now Pending. SLES 15 SP7, 16.0, and 16.1 `kernel-default` are Affected, as are Linux Micro 6.0, 6.1, and 6.2, and none has a fixed package. SUSE scores it CVSS 3.1 5.7, vector `CVSS:3.1/AV:P/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. SUSE Liberty Linux 9 takes the RHEL 9 kernel, and openSUSE Tumbleweed is fixed at `kernel-source` 7.2.10-1.1. | [SUSE][suse] |
| Amazon Linux | Amazon Linux 2 is not affected, including the 5.4, 5.10, and 5.15 kernel topics. Amazon Linux 2023's default kernel is not affected. `kernel6.12` is fixed by ALAS2023-2026-3335 (2026-11-02) and `kernel6.18` by ALAS2023-2026-3192 (2026-10-12). Amazon scores it 5.7. | [ALAS][alas] |

The RHEL rebuilds now publish the same kernels. AlmaLinux 9 [ALSA-2026:100662](https://errata.almalinux.org/9/ALSA-2026-100662.html) ships `kernel-5.14.0-741.24.1.el9_9`, and AlmaLinux 10 [ALSA-2026:102168](https://errata.almalinux.org/10/ALSA-2026-102168.html) ships `kernel-6.12.0-264.19.1.el10_3`. Rocky Linux 9 [RLSA-2026:100662](https://errata.rockylinux.org/RLSA-2026:100662), published 2026-11-21, lists the same RHEL 9 kernel. Oracle Linux lists ELSA-2026-100662 for OL9 `kernel`, ELSA-2026-102168 for OL10 `kernel`, and ELSA-2026-500572 for OL9 and OL10 `kernel-uek`. No Rocky Linux 10 erratum was found. Reboot into the one you install.

## Verification

- `uname -r` matches the kernel you just booted.
- The running kernel's changelog names CVE-2026-98232, or the vendor page marks that build not affected.
- Do not plug in a crafted device to test it. That is the exploit.

## Compromise response

The kernel record and Drivesec's write-up publish no indicator: no file, no log line, and no address. Drivesec says a successful run executes a command the device chose, as root, when the device is unplugged, and that a failed attempt leaves no crash. A reboot into the fixed kernel does not show whether a device already did that. Review the host for a kernel module or a persistent service you did not install.

## Sources

- [usb2shell.com](https://usb2shell.com/) — Drivesec, dated 2026-11-30. Linux 6.5 and later, fixed in 6.6.158, 6.12.112, 6.18.54, 7.2.8, and 7.3. Root command execution demonstrated on Debian `6.12.22+bpo-amd64`.
- [CVE-2026-98232][cve] — kernel.org, published 2026-10-06, updated 2026-10-19. No CVSS. Unaffected from 6.6.158, 6.12.112, 6.18.54, 7.2.8, and 7.3.
- [Red Hat][rh] — CVSS 3.1 8.4 Important, vector `CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. RHEL 9 fixed by RHSA-2026:100662 (2026-11-19).
- [Ubuntu][ubuntu] — priority Medium. Generic kernels fixed on 24.04 and 26.04. Five flavor kernels still marked vulnerable with work in progress.
- [Debian][debian] — bookworm's 6.1 kernel not affected. Trixie fixed at 6.12.113-1 (DSA-6568-1).
- [SUSE][suse] — read 2026-12-02. Overall Pending. SLES 15 SP7, 16.0, and 16.1 `kernel-default` Affected, with no fixed package. CVSS 3.1 5.7, vector `CVSS:3.1/AV:P/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.
- [Amazon Linux][alas] — CVSS 3.1 5.7. AL2 not affected. AL2023 `kernel6.12` and `kernel6.18` fixed.
- [CISA KEV JSON][kev] — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-98232
[rh]: https://access.redhat.com/security/cve/CVE-2026-98232
[ubuntu]: https://ubuntu.com/security/CVE-2026-98232
[debian]: https://security-tracker.debian.org/tracker/CVE-2026-98232
[suse]: https://www.suse.com/security/cve/CVE-2026-98232.html
[alas]: https://alas.aws.amazon.com/cve/html/CVE-2026-98232.html
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
