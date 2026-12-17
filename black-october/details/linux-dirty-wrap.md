# Linux kernel kTLS: Dirty Wrap local page-cache modification

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-145930](https://www.cve.org/CVERecord?id=CVE-2026-145930)** (Dirty Wrap) is a Linux kernel kTLS cursor-handling flaw. An unprivileged local user can make a TLS send path overwrite page-cache contents of a file opened read-only, bypassing the file's write permissions. The kernel.org CNA says the upstream flaw starts in Linux **4.20**. Red Hat rates it **Important, CVSS 3.1 7.8** (`CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`); Ubuntu rates it **High, CVSS 4.0 8.5** (`CVSS:4.0/AV:L/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`). The CNA record supplies no CVSS score. The researcher published an exploit, and AlmaLinux confirms a working public exploit and local root impact on its affected releases.

Upstream fixed releases are **6.1.195**, **6.6.165**, **6.12.122**, **6.18.68**, **7.3.9**, and **7.4-rc6**. Distribution kernels may backport the vulnerable code or the fix, so their package advisory—not an upstream-looking version alone—determines the deployed status.

**CISA KEV:** Not listed (catalog 2026.12.16, checked 2026-12-17). A public exploit is not the same as CISA-confirmed in-the-wild exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
  - [Distribution status](#distribution-status)
  - [Temporary mitigation](#temporary-mitigation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Vulnerable upstream code introduced | Linux 4.20 (2018) | The kernel CNA identifies commit `d829e9c4112b`. [Kernel CVE announcement][kernel] |
| Upstream stable fixes | 2026-12-14; time/TZ unknown | 6.1.195, 6.6.165, 6.12.122, 6.18.68, and 7.3.9 include the fix; 7.4-rc6 also has it. [Kernel CVE announcement][kernel] |
| **CVE publication** | **2026-12-16 16:12:20 +0100** | kernel.org CNA published CVE-2026-145930. [Kernel CVE announcement][kernel] |
| AlmaLinux testing kernels | 2026-12-17; time/TZ unknown | Testing builds are available for AlmaLinux 8, 9, and 10. [AlmaLinux][alma] |
| **Last updated** | **2026-12-17 (America/New_York)** | New guide. |

## Detection

1. On each host, record the **running** kernel and installed kernel packages. A newer installed package does not protect a host until it has booted that kernel:

   ```sh
   uname -r
   rpm -q kernel 2>/dev/null || dpkg-query -W -f='${Package} ${Version}\n' 'linux-image*' 2>/dev/null
   lsmod | grep -w tls || true
   modprobe -n -v tls 2>/dev/null || true
   ```

2. Compare the running package with the applicable vendor row below. Do not infer status from `uname -r` alone: enterprise distributions can backport the affected code or fix.
3. The `tls` module is a prerequisite for the documented path. A currently unloaded module is not proof of safety; AlmaLinux says an unprivileged user can load it through a user namespace on its default affected releases.
4. The public research describes page-cache-only modification. Disk file checks and an absence of alerts cannot rule out a past attempt, especially after reboot or cache eviction.

## Remediation

Install a vendor-supported fixed kernel and **reboot into it**. The Linux kernel CVE team recommends updating to the latest stable release rather than cherry-picking a single change. Use the vendor package and advisory for the distribution rather than applying the upstream commit to a production kernel yourself.

### Distribution status

| Distribution / supported release | Status on 2026-12-17 | Source |
| --- | --- | --- |
| Upstream stable | Fixed in 6.1.195, 6.6.165, 6.12.122, 6.18.68, 7.3.9, and 7.4-rc6. | [Kernel CVE announcement][kernel] |
| RHEL 8, 9, 10 | Red Hat rates the issue Important, CVSS 7.8; the AlmaLinux advisory states no fixed RHEL kernel was available when it was published. Obtain current RHEL errata before deployment. | [Red Hat][redhat] [AlmaLinux][alma] |
| Ubuntu 20.04, 22.04, 24.04, 26.04, 26.10 | Ubuntu marks the generic `linux` package Vulnerable; its page supplies no fixed package version. | [Ubuntu][ubuntu] |
| Debian 12 (bookworm) | `linux` 6.1.195-1 in bookworm-security is fixed; the ordinary 6.1.176-1 row is vulnerable. | [Debian][debian] |
| Debian 13 (trixie) | `linux` 6.12.122-1 in trixie-security is fixed; the ordinary 6.12.117-1 row is vulnerable. | [Debian][debian] |
| Debian testing (forky) / unstable (sid) | forky 7.3.8-1 is vulnerable; sid 7.3.9-1 is fixed. | [Debian][debian] |
| SUSE/SLES and openSUSE | SUSE marks the issue Pending and lists affected supported products; no SUSE security announcement or fixed package is cross-referenced. | [SUSE][suse] |
| Amazon Linux 2 / 2023 | No primary ALAS CVE/advisory record was available at the expected CVE endpoint during this review (HTTP 404); verify current ALAS advisories before treating either line as fixed. | [ALAS CVE endpoint][alas] |
| AlmaLinux 8 | Testing: `kernel-4.18.0-553.200.2.el8_10`; not yet a production-repository fix at publication. | [AlmaLinux][alma] |
| AlmaLinux 9 | Testing: `kernel-5.14.0-741.36.2.el9_9`; not yet a production-repository fix at publication. | [AlmaLinux][alma] |
| AlmaLinux 10 | Testing: `kernel-6.12.0-264.27.2.el10_3`; not yet a production-repository fix at publication. | [AlmaLinux][alma] |
| Rocky Linux / Oracle Linux | No primary vendor fixed-package advisory was established in this scoped review. Check the vendors' current errata before deployment; do not assume an AlmaLinux testing build applies. | [AlmaLinux][alma] |

### Temporary mitigation

If a fixed vendor kernel is not available, AlmaLinux and the researcher recommend preventing the vulnerable `tls` module from loading:

```sh
echo "install tls /bin/false" | sudo tee /etc/modprobe.d/dirtywrap.conf
sudo modprobe -r bonding tls
lsmod | grep -w tls
```

Use this only after assessing the host. `blacklist tls` is insufficient because `bonding` can load it as a dependency. The workaround prevents `bonding` from loading and disables kernel TLS; do **not** apply it on a host that uses bonded networking or depends on kTLS. Removing active modules can disrupt networking. The fixed kernel is the preferred remediation; remove the temporary module rule after booting it.

## Verification

- Reboot and confirm `uname -r` and the running package match a vendor-documented fixed build; confirm the bootloader cannot silently return to an unfixed kernel.
- For the temporary control, confirm `modprobe -n -v tls` reports `install /bin/false` and `lsmod | grep -w tls` has no output. These checks establish module state, not retrospective compromise status.
- Validate normal network bonding and kTLS-dependent workloads before relying on any mitigation change.
- Do not execute the public exploit against production hosts.

## Compromise response

The researcher and AlmaLinux describe modifications that remain in page cache and disappear after reboot or cache eviction; the on-disk file need not change. A successful local privilege escalation should be handled as root compromise. Preserve volatile evidence before rebooting when feasible, investigate the local user, workload, CI job, or container that could have supplied the initial execution, review persistence and credential access, rotate affected secrets, and rebuild from trusted media when root compromise is confirmed or cannot be ruled out. Rebooting into a fixed kernel clears modified cache pages but does not remove persistence installed after elevation.

## Sources

- [Kernel CVE announcement][kernel] and [CVE-2026-145930 record][cve] — kernel.org CNA description, affected/fixed upstream branches, and supported update guidance. The CVE record has no CVSS metric.
- [Red Hat CVE record][redhat] — Important severity and preliminary CVSS 3.1 7.8.
- [Ubuntu CVE record][ubuntu] — High priority, CVSS 4.0 8.5, currently vulnerable generic Ubuntu releases, and module mitigation.
- [Debian tracker][debian] — fixed source-package versions for bookworm-security, trixie-security, and sid, and vulnerable forky version.
- [SUSE CVE record][suse] — Pending status, Important severity, CVSS, and affected product matrix.
- [AlmaLinux advisory][alma] — public-exploit/local-root report, testing package versions, RHEL status at publication, and mitigation limitations.
- [Researcher disclosure][research] — public exploit and page-cache mechanism; use only as attributed research evidence.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, checked 2026-12-17; CVE-2026-145930 is not listed.

[kernel]: https://lore.kernel.org/linux-cve-announce/2026121619-CVE-2026-145930-41d3@gregkh/
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-145930
[redhat]: https://access.redhat.com/security/cve/CVE-2026-145930
[ubuntu]: https://ubuntu.com/security/CVE-2026-145930
[debian]: https://security-tracker.debian.org/tracker/CVE-2026-145930
[suse]: https://www.suse.com/security/cve/CVE-2026-145930.html
[alas]: https://alas.aws.amazon.com/cve/html/CVE-2026-145930.html
[alma]: https://almalinux.org/blog/2026-12-17-dirtywrap-cve-2026-145930/
[research]: https://agus.red/DirtyWrap
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
