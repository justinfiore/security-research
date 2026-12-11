# Linux kernel: skb_zerocopy page-cache write gives local root despite the Dirty Frag fix

**Last updated:** 2026-12-11 (America/New_York)

[Main guide](../black-october-2026.md#linux-kernel-skbzerocopy-page-cache-write-gives-local-root-despite-the-dirty-frag-fix) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-99284](https://www.cve.org/CVERecord?id=CVE-2026-99284), tracked before that as ZDI-CAN-33367.** The kernel.org CNA published the record on 2026-11-07 and did not score it. ZDI, the reporter, rates it CVSS 3.0 7.8 High (AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H). Red Hat lists it as "Potentially Affected" with severity Important (RHSB-2026-014). The record's title is the fix commit, "net: skbuff: propagate shared-frag marker in skb_zerocopy()". The record, updated 2026-11-23, names unaffected lines on 5.15.226, 6.1.193, and 6.6.163, as well as 6.12.117, 6.18.61, 7.2.15, 7.3.2, and 7.4-rc1. Linux 5.10.275, released the same day, does not contain the fix. [CVE record][cve99284] [ZDI report][report] [Red Hat][rh]

**Scope:** a bug in the kernel networking helper `skb_zerocopy()`. It lets an **unprivileged local user change the page-cache copy of any file they can read**, including root-owned setuid binaries and libraries, which leads to root. The file on disk is not modified, but every process that reads the file sees the attacker's bytes until the cached pages are evicted or the host reboots. [AlmaLinux][alma] [CloudLinux][cl]

- **Mechanism:** the [CVE-2026-43284](https://www.cve.org/CVERecord?id=CVE-2026-43284) ("Dirty Frag") fix made IPsec ESP check the `SKBFL_SHARED_FRAG` marker and decrypt into a private copy when packet pages belong to a file. `skb_zerocopy()`, used by NFQUEUE and Open vSwitch upcalls, transfers the file pages to a new buffer but drops the marker. ESP then decrypts in place over the cached file pages. [Fix commit][commit] [CloudLinux][cl]
- **Not covered by earlier fixes:** kernels carrying the Dirty Frag fix are still exposed; TuxCare rooted AlmaLinux kernels that ship it. Sysdig counts six earlier follow-up CVEs for other paths that lost the marker, including [CVE-2026-90049](https://www.cve.org/CVERecord?id=CVE-2026-90049), a different error path in `skb_zerocopy()` itself. A kernel fixed only for those is not fixed for this report. [TuxCare][tux] [Sysdig][sysdig]
- **Attack conditions:** local code execution as any user, plus the ability to gain network-administration rights in a namespace. The public proof of concept (PoC) creates an unprivileged user namespace and uses the auto-loadable modules `nfnetlink_queue`, `nft_queue`, `nlmon`, `cls_u32`, `act_pedit`, `act_mirred`, `esp4` and `xfrm_user`. A process that already holds network-admin rights, such as root in a container granted them, does not need the namespace step. Nothing in it is reachable from the network on its own. [CloudLinux][cl] [Sysdig][sysdig]
- **Worst case:** any shell account, CI job, compromised web application or container with the prerequisites becomes root on the host. On shared hosts this reaches every tenant. [CloudLinux][cl] [TuxCare][tux]
- **Exploit code:** the ZDI report was posted to public kernel mailing lists with PoC source. CloudLinux/TuxCare obtained root with it on AlmaLinux 8, 9 and 10, CloudLinux 9 and 10, Debian 12 and 13 and Ubuntu 24.04 and 26.04, bypassing Ubuntu's AppArmor user-namespace restriction. CentOS 6 and 7 kernels are not affected. [CloudLinux][cl] [TuxCare][tux]

**CISA KEV:** Not listed (catalog 2026.12.10, checked 2026-12-11). A working public PoC exists; no in-the-wild exploitation had been reported as of TuxCare's October 23 update or Sysdig's October 24 analysis. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means). [TuxCare][tux] [Sysdig][sysdig]

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Which hosts matter](#which-hosts-matter)
  - [Kernel build and fix status](#kernel-build-and-fix-status)
  - [Read-only exposure checks](#read-only-exposure-checks)
  - [Indicators and evidence limits](#indicators-and-evidence-limits)
- [Remediation](#remediation)
  - [Fixed kernels and live patches](#fixed-kernels-and-live-patches)
  - [Temporary mitigations](#temporary-mitigations)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Vulnerable code introduced | `af2806f8f90a` (kernel 3.14) and `f4c50a4034e6` | The fix names both commits in `Fixes:` tags: the commit that introduced `skb_zerocopy()` and the Dirty Frag ESP fix whose guard this bypasses. TuxCare dates `af2806f8f90a` to kernel 3.14. No CNA affected-version range exists. [Fix commit][commit] [TuxCare][tux] |
| Private discovery | Unknown | Not established in the reviewed sources. ZDI credits the researcher p1r0x. [ZDI report][report] |
| Same bug privately reported with a patch by another source | About 2026-10-15 (exact date not established) | Eric Dumazet, replying on 2026-10-22, said a report with a patch arrived "one week ago" from another source. [Dumazet reply][dumazet] |
| ZDI report to the vendor | 2026-10-21; time/TZ unknown | ZDI's upcoming-advisories list gives "Reported 2026-10-21" and a 120-day deadline of 2027-02-18. [ZDI upcoming][zdi] |
| **Public announcement** (ZDI report on LKML/netdev with PoC source) | **2026-10-21 21:46:49 UTC** | ZDI sent the report to `security@kernel.org` with LKML and netdev copied, so it became public immediately. TuxCare says the public copies were a mistake. [ZDI report][report] [TuxCare][tux] |
| Netdev maintainer reply | 2026-10-22 04:28 UTC (06:28 +0200) | Dumazet: "Patch will be available soon." [Dumazet reply][dumazet] |
| Fix posted to netdev | 2026-10-22 10:42:17 UTC (18:42:17 +0800) | `[PATCH v2 net] net: skbuff: propagate shared-frag marker in skb_zerocopy()` by Zizhen Liu, copied to `stable@kernel.org`. [Patch][patch] |
| Root confirmed on major distributions | 2026-10-22 18:44 UTC | CloudLinux's kernel team, with the public PoC. [CloudLinux][cl] |
| TuxCare ELS kernel for AlmaLinux 9.2 ESU lists the fix | 2026-10-23 10:36:48 UTC (OSV publication time) | OSV import of TuxCare advisory CLSA-2026-1792751700: `kernel-5.14.0-284.1101.el9_2.tuxcare.11.els17`. Seen only through OSV; not confirmed on a TuxCare advisory page. [OSV][osv] |
| KernelCare live patch released for EL10 | 2026-10-23 14:59 UTC | Production feed for AlmaLinux, CloudLinux, RHEL, Oracle Linux and Rocky Linux 10, built from the upstream fix candidate and verified against the public PoC. EL9 in review, EL8 in progress, Debian/Ubuntu not started. [CloudLinux][cl] [TuxCare][tux] |
| AlmaLinux testing kernels | 2026-10-23; time/TZ unknown | `kernel-4.18.0-553.177.2.el8_10`, `kernel-5.14.0-687.59.2.el9_8`, `kernel-6.12.0-211.68.2.el10_2` in `almalinux-testing`, backported ahead of RHEL. Not yet in production repositories at the time. [AlmaLinux][alma] |
| AlmaLinux production kernels | 2026-10-28; time/TZ unknown | The fix reached regular production repositories for AlmaLinux 8 (`kernel-4.18.0-553.178.1.el8_10`), 9 (`kernel-5.14.0-687.60.1.el9_8`), and 10 (`kernel-6.12.0-211.69.1.el10_2`). [AlmaLinux][alma] |
| CloudLinux 9 and 10 production kernels | 2026-10-28; time/TZ unknown | CloudLinux ships the same AlmaLinux builds: `kernel-5.14.0-687.60.1.el9_8` (9) and `kernel-6.12.0-211.69.1.el10_2` (10). [CloudLinux][cl] |
| CloudLinux 8 ELS and 9 ELS production kernels | 2026-11-05 10:40 UTC | `kernel-lts-5.14.0-284.1101.el8.tuxcare.11.els17` and `kernel-lts-5.14.0-284.1101.el9.tuxcare.11.els17`. CloudLinux 8 ELS has no live-patch stream, so the reboot is the only fix there. The CloudLinux 9 ELS live patch is still in preparation. [CloudLinux][cl] |
| Fix committed to the netdev `net` tree | 2026-10-23 19:41:58 UTC (15:41:58 EDT) | Commit `79dc34beb1fd` by Jakub Kicinski, with `Reviewed-by: Eric Dumazet` and `Cc: stable@kernel.org`. A maintainer tree, not a released kernel. [Fix commit][commit] |
| Red Hat bulletin | 2026-10-24 18:31 (TZ not stated) | RHSB-2026-014: "Potentially Affected", Important; says upstream patches are not yet available and no CVEs are assigned. No RHEL fix. [Red Hat][rh] |
| CloudLinux 7 hybrid and 8 beta kernels | 2026-10-26 09:11 UTC | `kernel-4.18.0-553.177.1.lve.1.el7h` and `kernel-4.18.0-553.177.1.lve.1.el8`, beta and rolling out. [CloudLinux][cl] |
| CloudLinux 7 hybrid and 8 production kernels | 2026-10-30; time/TZ unknown | The same builds moved to production. CloudLinux says all four kernel lines now have a production fix. [CloudLinux][cl] |
| Mainline release | Linux 7.3, 2026-10-18 | Linux 7.3 and stable 7.3.1 (2026-10-30) do **not** include `79dc34beb1fd`. The `skbuff.c` history on those tags has an older, different "shared-frag" commit. [kernel.org releases][releases] [v7.3 history][v73] |
| Stable backport | 2026-11-01 12:44:45 +0100 | Linux **7.2.15** includes the fix as commit `d7d6ff98d5d1`, which is `79dc34beb1fd` upstream. Linux 7.2 is marked EOL. [ChangeLog-7.2.15][cl7215] |
| Linux 7.3.2 | 2026-11-06 12:10:54 −0500 | Includes the fix as commit `1a9c180cd843`, which is `79dc34beb1fd` upstream. Linux 7.3.3, tagged later the same day, does not repeat it. 7.3 and 7.3.1 still do not have it. [ChangeLog-7.3.2][cl732] |
| CVE record | 2026-11-07; time/TZ unknown | kernel.org CNA published CVE-2026-99284. No score. [CVE record][cve99284] |
| **Older stable lines** | **2026-11-23; record updated 08:00:53 UTC** | 5.15.226, 6.1.193, and 6.6.163 contain the fix. 5.10.275 does not. Debian bookworm's 6.1.192-2 package does not include 6.1.193 yet. |
| RHEL 7 Extended Lifecycle Support | 2026-11-05; time/TZ unknown | [RHSA-2026:95556][rhsa7] ships `kernel-3.10.0-1160.169.1.el7`. The fixes list names ZDI-CAN-33367 with an empty CVE field (BZ 2559835). This is the ELS kernel, not CentOS 7. |
| Linux 7.4-rc1 | Tagged 2026-11-01 21:26:31 UTC | `skb_zerocopy()` on tag `v7.4-rc1` copies `SKBFL_SHARED_FRAG`. A release candidate, not a stable kernel. [v7.4-rc1 skbuff.c][v74] |
| CVE assignment | None as of this review | CloudLinux (updated 2026-10-26) and AlmaLinux say no CVE is assigned. The kernel CNA assigns CVEs after a fix reaches a stable tree. No Debian or Ubuntu tracker entry or notice was found. [CloudLinux][cl] [Kernel CVE process][kernelcve] |
| Ubuntu tracker and USN-9765-1 | 2026-12-10; time/TZ unknown | Generic `linux` is fixed in 26.10 at `7.3.0-15.15` and 26.04 at `7.0.0-44.44`; 24.04 and 22.04 remain work in progress, and 20.04 and 18.04 remain vulnerable. [Ubuntu tracker][ubuntu] [USN-9765-1][usn9765] |

## Detection

### Which hosts matter

Prioritize Linux hosts where someone other than the administrators can run code: shared hosting, CI runners and build farms, login and university nodes, Kubernetes nodes running untrusted workloads, and any server whose web applications could be compromised. A single-user host with no untrusted code is lower priority, not unaffected: an attacker who gains any foothold can use this to become root. [TuxCare][tux] [AlmaLinux][alma]

Affected status by distribution, as reported (not a complete matrix):

| Distribution / kernel line | Reported status | Source |
|---|---|---|
| AlmaLinux 8, 9, 10; CloudLinux 9, 10 | Root obtained with the public PoC | [CloudLinux][cl] [TuxCare][tux] |
| Debian 12 (6.1) and 13 (6.12) | Root obtained; 6.1 uses a TCP-based route | [TuxCare][tux] |
| Ubuntu 24.04 (6.8) and 26.04 (7.0) | Root obtained; AppArmor userns restriction bypassed | [TuxCare][tux] |
| RHEL | "Potentially Affected", Important; investigation ongoing | [Red Hat][rh] |
| CloudLinux 7 hybrid, 8, 8 ELS, 9 ELS; Ubuntu 22.04; Oracle UEK, cloud, HWE, FIPS and ESU kernels | Not tested; prerequisites present where checked. Treat as possibly affected. | [CloudLinux][cl] [TuxCare][tux] |
| CentOS 6 (2.6.32) and CentOS 7 / CloudLinux 7 (3.10) | Not affected: 2.6.32 predates `skb_zerocopy()`; 3.10's ESP always copies before decrypting | [TuxCare][tux] [CloudLinux][cl] |

### Kernel build and fix status

1. Record the **running** kernel with `uname -r`, and the installed packages with `rpm -q kernel` or `dpkg -l 'linux-image*'`. A newer installed package does not help until the host reboots into it.
2. Compare against a vendor build that explicitly includes "net: skbuff: propagate shared-frag marker in skb_zerocopy()" or names ZDI-CAN-33367. Known builds as of 2026-10-29 are listed under [Fixed kernels and live patches](#fixed-kernels-and-live-patches).
3. Do not accept a CVE-2026-43284, [CVE-2026-46300](https://www.cve.org/CVERecord?id=CVE-2026-46300) ("Fragnesia"), [CVE-2026-43503](https://www.cve.org/CVERecord?id=CVE-2026-43503) or CVE-2026-90049 fix as coverage. Those are different paths. A scanner that only knows [CVE-2026-99284](https://www.cve.org/CVERecord?id=CVE-2026-99284) still misses a vendor kernel whose changelog names ZDI-CAN-33367 and not the CVE. [Sysdig][sysdig] [TuxCare][tux]
4. With KernelCare, run `kcarectl --patch-info | grep -i 33367`. CloudLinux warns that `kcarectl --info` returns nothing for a specific issue even on a patched server. [CloudLinux][cl]

### Read-only exposure checks

Run on the host itself, not only inside a container:

```sh
uname -r
sysctl user.max_user_namespaces
sysctl kernel.unprivileged_userns_clone 2>/dev/null   # Debian-specific knob, if present
lsmod | grep -E '^(esp4|esp6|nlmon|act_pedit|nfnetlink_queue|nft_queue|cls_u32|act_mirred|xfrm_user) '
for m in esp4 esp6 nlmon act_pedit; do modprobe -n -v "$m"; done
```

- `user.max_user_namespaces = 0` closes the namespace step for ordinary accounts. **Any non-zero value means the path is open**; the number itself has no further meaning. On CloudLinux 8/9/10 the 0 default applies only to servers installed since mid-2024. [CloudLinux][cl] Sysdig names `kernel.unprivileged_userns_clone=0` as the Debian equivalent. [Sysdig][sysdig]
- **Do not count** Ubuntu's `kernel.apparmor_restrict_unprivileged_userns` as a mitigation. The PoC bypasses it through the AppArmor profile of an installed container-launcher package. [TuxCare][tux]
- `lsmod` shows only modules loaded now. These modules auto-load on demand, so an empty result does not mean they are unavailable. `modprobe -n -v <module>` printing `install /bin/false` confirms a block is configured, not that the exploit is stopped. [TuxCare][tux]
- Container platforms: check whether workloads can call `unshare(CLONE_NEWUSER)` or hold `CAP_NET_ADMIN`. Kubernetes pods run seccomp Unconfined unless `RuntimeDefault` is set per pod or with kubelet `--seccomp-default`; Docker's default profile blocks the call. [Sysdig][sysdig] [CloudLinux][cl]
- CageFS and LVE do not block the namespace step. CloudLinux confirmed this with a compiled test program; a shell test that "fails" only shows a missing tool. [CloudLinux][cl]

The existing [Linux inventory script](../linux-service-inventory.sh) checks only KSMBD, SMB/Plex listeners and RDMA devices. It does not cover this issue. Extending it with the read-only `sysctl`, `lsmod` and `modprobe -n -v` checks above would be a reasonable follow-up; it was not changed for this entry.

### Indicators and evidence limits

- **Runtime behavior:** the PoC runs as one unprivileged process. It unshares into new user and network namespaces, writes sysctls, brings up an `nlmon` interface, installs XFRM state over netlink, adds an nftables `NFQUEUE` rule, attaches a `tc` pedit action with a redirect, and then calls `splice()` into a socket on `127.0.0.1`. Sysdig says nothing legitimate does all of that from one unprivileged process. Sysdig Secure ships a rule, **Page Cache Poisoning via Spliced File Pages to Loopback**, in its Runtime Behavioral Analytics policy; it is available to Sysdig Secure customers. [Sysdig][sysdig]
- **Targets:** profiles in the public PoC source target `/usr/lib/x86_64-linux-gnu/security/pam_rootok.so` on Ubuntu and then run `su`. Earlier attacks of this class targeted setuid binaries such as `/usr/bin/su` and `/etc/passwd`. Other targets are possible. [ZDI report][report] [AlmaLinux][alma] [Sysdig][sysdig]
- **Evidence limits:**
  - The tampering lives only in the page cache. A reboot or eviction erases it, and the on-disk file stays unchanged. A disk image taken after the fact will not show the modification. [AlmaLinux][alma]
  - Package verification (`rpm -V`, `dpkg --verify`) on the live host reads through the page cache. A mismatch there can reflect tampered cached pages; a clean result after reboot or cache eviction proves nothing about earlier tampering. This is an inference from the mechanism, not a vendor-documented check.
  - The kernel write itself is not logged. Absence of alerts, kernel messages or file-integrity changes does not show the host was not attacked.

## Remediation

### Fixed kernels and live patches

The fix is a two-line change in `net/core/skbuff.c` that copies `SKBFL_SHARED_FRAG` to the destination buffer. It is in the netdev `net` tree as `79dc34beb1fd`, stable **Linux 7.2.15** (2026-11-01) backports it as `d7d6ff98d5d1`, and **Linux 7.3.2** (2026-11-06) backports it as `1a9c180cd843`. **Linux 7.4-rc1** (tagged 2026-11-01 21:26:31 UTC) contains the same line in `skb_zerocopy()`. **Linux 7.3 (2026-10-18) and stable 7.3.1 (2026-10-30) do not.** A 7.3 kernel is not fixed by moving to 7.3.1. Move it to 7.3.2 or later. 7.4-rc1 is a release candidate, not a kernel to deploy. Use a vendor build, or 7.2.15 if that is the line you run; do not apply maintainer-tree commits to production kernels yourself. [Fix commit][commit] [kernel.org releases][releases] [v7.3 history][v73] [ChangeLog-7.2.15][cl7215] [v7.4-rc1 skbuff.c][v74]

| Distribution / product | Fixed build or status (as of 2026-12-11) | Channel | Source |
|---|---|---|---|
| AlmaLinux 8 | `kernel-4.18.0-553.178.1.el8_10` or later | Production repository | [AlmaLinux][alma] |
| AlmaLinux 9 | `kernel-5.14.0-687.60.1.el9_8` or later | Production repository | [AlmaLinux][alma] |
| AlmaLinux 10 | `kernel-6.12.0-211.69.1.el10_2` or later | Production repository | [AlmaLinux][alma] |
| AlmaLinux Kitten 10 | Next regular kernel update; no separate build | — | [AlmaLinux][alma] |
| CloudLinux 7 hybrid | `kernel-4.18.0-553.177.1.lve.1.el7h` | Production as of 2026-10-30 (was beta) | [CloudLinux][cl] |
| CloudLinux 8 | `kernel-4.18.0-553.177.1.lve.1.el8` | Production as of 2026-10-30 (was beta) | [CloudLinux][cl] |
| CloudLinux 9 | `kernel-5.14.0-687.60.1.el9_8` or later | Production, through the AlmaLinux kernel update | [CloudLinux][cl] |
| CloudLinux 10 | `kernel-6.12.0-211.69.1.el10_2` or later | Production, through the AlmaLinux kernel update | [CloudLinux][cl] |
| CloudLinux 8 ELS | `kernel-lts-5.14.0-284.1101.el8.tuxcare.11.els17` or later | Production as of 2026-11-05. No live patch on this line. | [CloudLinux][cl] |
| CloudLinux 9 ELS | `kernel-lts-5.14.0-284.1101.el9.tuxcare.11.els17` or later | Production as of 2026-11-05. The live patch is still in preparation. | [CloudLinux][cl] |
| TuxCare ELS AlmaLinux 9.2 ESU | `kernel-5.14.0-284.1101.el9_2.tuxcare.11.els17` lists the fix | OSV-imported TuxCare data (unconfirmed on TuxCare's site) | [OSV][osv] |
| KernelCare live patch | CloudLinux 10 and AlmaLinux 10 since 2026-10-23; CloudLinux 9 since 2026-10-26; CloudLinux 7 hybrid and 8 since 2026-10-29; CloudLinux for Ubuntu 22.04 since 2026-11-02. CloudLinux 9 ELS is still in preparation. CloudLinux 8 ELS has no live-patch stream. | KernelCare production feed | [CloudLinux][cl] |
| Linux stable 7.2 | **7.2.15** (commit `d7d6ff98d5d1`, upstream `79dc34beb1fd`) | kernel.org, 2026-11-01. This line is EOL. | [ChangeLog-7.2.15][cl7215] |
| Linux 7.4-rc1 | The marker copy is in `skb_zerocopy()` on tag `v7.4-rc1` | kernel.org, tagged 2026-11-01 21:26:31 UTC. A release candidate, not a stable release. | [v7.4-rc1 skbuff.c][v74] |
| Linux 7.3.2 | **7.3.2** (commit `1a9c180cd843`, upstream `79dc34beb1fd`) | kernel.org, 2026-11-06 12:10:54 −0500. 7.3 and 7.3.1 do not have it. | [ChangeLog-7.3.2][cl732] |
| RHEL 9 | `kernel-5.14.0-687.64.1.el9_8` (the errata also ships `kernel-rt` at the same version) | [RHSA-2026:93412][rhsa9], issued 2026-11-01. The fixes list names ZDI-CAN-33367 with no CVE id. | [RHSA-2026:93412][rhsa9] |
| RHEL 8 | `kernel-4.18.0-553.181.1.el8_10`; real-time `kernel-rt-4.18.0-553.181.1.rt7.522.el8_10` | [RHSA-2026:93436][rhsa8z] and [RHSA-2026:93437][rhsa8rt], issued 2026-11-02. Both name ZDI-CAN-33367 with an empty CVE field. These are not the November 1 TCP kernels. | [RHSA-2026:93436][rhsa8z] |
| RHEL 8.8 | `kernel-4.18.0-477.178.1.el8_8` | [RHSA-2026:94303][rhsa88], issued 2026-11-03, rated Critical. RHEL 8.8 SAP Solutions, Telecommunications Update Service, and Extended Life Cycle Long Life. Names CVE-2026-98432 and ZDI-CAN-33367. Not the 8.10 kernel above. | [RHSA-2026:94303][rhsa88] |
| RHEL 8.6 | `kernel-4.18.0-372.227.1.el8_6` | [RHSA-2026:94996][rhsa86], issued 2026-11-04, rated Critical. RHEL 8.6 Advanced Mission Critical Update Support and Extended Update Support Long-Life Add-On. Names CVE-2026-98432 and ZDI-CAN-33367 (empty CVE field). No `kernel-rt` package. Not the 8.8 or 8.10 kernels. | [RHSA-2026:94996][rhsa86] |
| RHEL 7 ELS | `kernel-3.10.0-1160.169.1.el7` | [RHSA-2026:95556][rhsa7], issued 2026-11-05, rated Important. Red Hat Enterprise Linux 7 Extended Lifecycle Support, including the IBM Z and Power channels. The fixes list names ZDI-CAN-33367 with an empty CVE field. This is not CentOS 7, which the detection table still calls unaffected, and it is not the CloudLinux 7 hybrid kernel. | [RHSA-2026:95556][rhsa7] |
| RHEL 8.4 | `kernel-4.18.0-305.217.1.el8_4` | [RHSA-2026:94596][rhsa84z], issued 2026-11-03, rated Important. RHEL 8.4 Advanced Mission Critical Update Support and Extended Update Support Long-Life Add-On. Names ZDI-CAN-33367 with an empty CVE field. Does not name CVE-2026-98432. No `kernel-rt` package. The same day's `kernel-4.18.0-305.218.1.el8_4` names the TCP flaw and not this bug. Neither replaces the 8.8 or 8.10 kernels. | [RHSA-2026:94596][rhsa84z] |
| Rocky Linux 9 | `kernel-5.14.0-687.64.1.el9_8` | [RLSA-2026:93412][rlsa9], issued 2026-11-03. The description names ZDI-CAN-33367. The same errata also ships `kernel-rt` at that version. | [RLSA-2026:93412][rlsa9] |
| RHEL 9.4 | `kernel-5.14.0-427.161.1.el9_4` and `kernel-rt-5.14.0-427.161.1.el9_4` | [RHSA-2026:94109][rhsa94], issued 2026-11-02, for 9.4 Update Services for SAP Solutions. Names ZDI-CAN-33367 with an empty CVE field, and CVE-2026-98432. Not the 9.8 kernel above. | [RHSA-2026:94109][rhsa94] |
| RHEL 9.6 | `kernel-5.14.0-570.154.1.el9_6` and `kernel-rt-5.14.0-570.154.1.el9_6` | [RHSA-2026:94438][rhsa96], issued 2026-11-03, for 9.6 Extended Update Support. Names ZDI-CAN-33367 with an empty CVE field, and CVE-2026-98432. | [RHSA-2026:94438][rhsa96] |
| RHEL 9.2 | `kernel-5.14.0-284.202.1.el9_2` | [RHSA-2026:94477][rhsa92], issued 2026-11-03, for 9.2 Update Services for SAP Solutions. Names ZDI-CAN-33367 with an empty CVE field, and CVE-2026-98432. No `kernel-rt` package was listed. | [RHSA-2026:94477][rhsa92] |
| RHEL 10 | `kernel-6.12.0-211.72.1.el10_2` | The erratum page does not name ZDI-CAN-33367. Red Hat's CVE API lists this package under CVE-2026-99284, and the Rocky build of the same kernel contains the `skb_zerocopy()` marker copy. Issued 2026-11-01. | [RHSA-2026:93413][rhsa10] |
| RHEL 10.0 | `kernel-6.12.0-55.117.1.el10_0` and `kernel-rt-6.12.0-55.117.1.el10_0` | [RHSA-2026:94508][rhsa100], issued 2026-11-03, for 10.0 Extended Update Support. Names ZDI-CAN-33367 with an empty CVE field, and CVE-2026-98432. This is not the 10.2 kernel. | [RHSA-2026:94508][rhsa100] |
| Oracle Linux 8 | `kernel-4.18.0-553.182.1.el8_10` | [ELSA-2026-93414][elsa8], 2026-11-02. The 4.18.0-553.181.1 changelog line is the marker copy; the same build fixes CVE-2026-98432. | [ELSA-2026-93414][elsa8] |
| Oracle Linux 10 | `kernel-6.12.0-211.72.1.el10_2` | [ELSA-2026-93413][elsa10] (2026-11-02). The changelog has `net: skbuff: propagate shared-frag marker in skb_zerocopy()` at 6.12.0-211.71.1 and does not name ZDI-CAN-33367. | [ELSA-2026-93413][elsa10] |
| Oracle Linux UEK | `kernel-uek-5.4.17-2136.361.4.4` (OL7, OL8), `kernel-uek-5.15.0-326.224.5.2` (OL8, OL9), `kernel-uek-6.12.0-208.112.5.3` (OL9, OL10) | ELSA-2026-500637, ELSA-2026-500643, and ELSA-2026-500644, all 2026-11-19. Each changelog names `skb_zerocopy()` and CVE-2026-99284. These are the UEK kernels, not the RHEL-compatible rows above. | [ELSA-2026-500644](https://linux.oracle.com/errata/ELSA-2026-500644.html) |
| Amazon Linux 2 | `kernel-4.14.355-287.768.amzn2`, plus the extras `kernel-5.4.302-229.516.amzn2`, `kernel-5.10.272-274.1151.amzn2`, and `kernel-5.15.223-159.273.amzn2` | ALAS2-2026-4082, ALAS2KERNEL-5.4-2026-136, ALAS2KERNEL-5.10-2026-138, and ALAS2KERNEL-5.15-2026-122. Released 2026-11-09; the CVE was added to the notes on 2026-11-18. Install the package that matches the booted kernel. | [ALAS2-2026-4082](https://alas.aws.amazon.com/ALAS2-2026-4082.html) |
| Amazon Linux 2023 | `kernel-6.1.190-237.431.amzn2023`, `kernel6.12-6.12.114-139.210.amzn2023`, `kernel6.18-6.18.56-126.188.amzn2023` | ALAS2023-2026-3389, ALAS2023-2026-3402, and ALAS2023-2026-3390. Released 2026-11-09; the CVE was added on 2026-11-18. | [ALAS2023-2026-3389](https://alas.aws.amazon.com/ALAS2023/ALAS2023-2026-3389.html) |
| RHEL 9.2 real-time | `kernel-rt-5.14.0-284.202.1.rt14.487.el9_2` | [RHSA-2026:94558][rhsa92rt], issued 2026-11-03, for 9.2 Update Services for SAP Solutions and Extended Life Cycle. Names ZDI-CAN-33367 with an empty CVE field. Not general RHEL 9 `kernel-rt`. | [RHSA-2026:94558][rhsa92rt] |
| Debian 13 (trixie) | `linux` 6.12.116-1 (fixed from 6.12.115-1) | trixie security, accepted 2026-11-08. | [Debian tracker](https://security-tracker.debian.org/tracker/CVE-2026-99284) |
| Debian 12 (bookworm), default kernel | `linux` 6.1.192-2, still vulnerable | The default bookworm kernel is not fixed. | [Debian tracker](https://security-tracker.debian.org/tracker/CVE-2026-99284) |
| Debian 12 (bookworm), optional `linux-6.12` | `linux-6.12` 6.12.117-1~deb12u1 | [DLA-4904-1](https://lists.debian.org/debian-lts-announce/2026/11/msg00029.html), 2026-11-13. Fixed from 6.12.115-2~deb12u1. This is a separate backport, not the default bookworm kernel. | [Debian tracker](https://security-tracker.debian.org/tracker/CVE-2026-99284) |
| Ubuntu generic `linux` | **26.10:** `7.3.0-15.15` or later; **26.04:** `7.0.0-44.44` or later. **24.04:** Vulnerable, work in progress in `6.8.0-163.163`; **22.04:** Vulnerable, work in progress in `5.15.0-217.227`; **20.04** and **18.04:** Vulnerable. | Tracker/USN state, 2026-12-10. Install the package for the installed flavour; the tracker statuses above do not establish fixes for every flavour. | [Ubuntu tracker][ubuntu] [USN-9765-1][usn9765] |
| SUSE Linux Enterprise Server 15 SP7, 16.0, and 16.1; SLES 15 SP4–SP6 LTSS and 12 SP5/LTSS | Affected (`kernel-default` and/or `kernel-source`); no fixed package is listed. | SUSE tracker, unresolved as checked 2026-12-11. | [SUSE tracker][suse] |

- Install the fixed kernel and **reboot into it**. AlmaLinux's original testing builds are superseded by regular production updates; disable `almalinux-testing` again if it was enabled for this issue (`dnf config-manager --disable almalinux-testing`). [AlmaLinux][alma]
- Keep the previous kernel as a boot fallback; if you roll back, reapply the temporary mitigations below before returning the host to service.
- A live patch counts only when the vendor states coverage for this issue and `kcarectl --patch-info` shows it applied.

### Temporary mitigations

None of these has been confirmed by its source to stop every path to the bug. CloudLinux and TuxCare state they have **not tested** the user-namespace or module mitigations against the PoC. Treat them as compensating controls until a fixed kernel boots. [CloudLinux][cl] [TuxCare][tux]

1. **Disable unprivileged user namespaces** where nothing needs them. It applies without a reboot. It breaks rootless Podman/Docker, unprivileged LXC, Flatpak and some browser sandboxes. Existing namespaces keep running.

   ```sh
   echo 'user.max_user_namespaces = 0' > /etc/sysctl.d/99-zdi-33367.conf
   sysctl --system
   ```

   [CloudLinux][cl] [TuxCare][tux]
2. **Block `esp4` and `esp6`** on hosts that do not use IPsec. AlmaLinux says this blocks the PoC's write path; hosts that kept the Dirty Frag/Fragnesia module block are already covered. **IPsec workloads will break.** If `lsmod` still lists either module afterwards, it is in use and the host stays exposed until reboot.

   ```sh
   printf 'install esp4 /bin/false\ninstall esp6 /bin/false\n' > /etc/modprobe.d/zdi-can-33367.conf
   lsmod | grep -E '^esp(4|6)'   # no output = not loaded
   ```

   [AlmaLinux][alma]
3. **Block `nlmon` and `act_pedit`** where namespaces cannot be disabled (for example CI runners). Low impact on most servers, but confirm nobody uses `tc pedit` or `nlmon` first. It may not cover every path: the fix commit names Open vSwitch upcalls as a second `skb_zerocopy()` user. [CloudLinux][cl] [TuxCare][tux] [Fix commit][commit]

   ```sh
   printf 'install nlmon /bin/false\ninstall act_pedit /bin/false\n' > /etc/modprobe.d/zdi-33367.conf
   lsmod | grep -E '^(nlmon|act_pedit) '   # must print nothing, else unload safely or reboot
   ```

4. **Kubernetes:** enforce seccomp `RuntimeDefault` cluster-wide (kubelet `--seccomp-default`) so pods cannot create user namespaces, and avoid granting `CAP_NET_ADMIN` to untrusted workloads. [Sysdig][sysdig]
5. Ubuntu's AppArmor user-namespace restriction and CloudLinux CageFS are **not** mitigations for this issue. [TuxCare][tux] [CloudLinux][cl]

Do not force-unload modules that an active IPsec tunnel or tooling depends on; schedule a reboot instead. To revert a mitigation, remove the file under `/etc/sysctl.d/` or `/etc/modprobe.d/` and reload or reboot.

## Verification

- After reboot, confirm `uname -r` matches a fixed build in the table above (or later), on every node, and that the default boot entry cannot fall back to an unfixed kernel.
- For live patches, confirm with `kcarectl --patch-info | grep -i 33367`. [CloudLinux][cl]
- For interim controls, confirm `sysctl user.max_user_namespaces` prints `0`, `modprobe -n -v` prints `install /bin/false` for each blocked module, and `lsmod` lists none of them.
- Run benign functional controls: rootless containers or sandboxes you still need, IPsec tunnels you rely on, and `tc`/nftables tooling. Do **not** run the public PoC on production hosts; it modifies system files in memory.
- Record the result as **fixed build running**, **live patch applied and verified**, **mitigated pending fix**, or **unknown**. A scanner that finds no matching CVE is not a pass.

## Compromise response

- Treat suspected exploitation as **full root compromise** of the host, and on shared hosts as compromise of every tenant. [CloudLinux][cl]
- If forensics matter, capture memory before rebooting: the tampered page-cache contents are lost on reboot or eviction. [AlmaLinux][alma]
- AlmaLinux suggests `echo 3 > /proc/sys/vm/drop_caches` to evict tampered pages if a host may have been targeted before mitigation. Pages still mapped by running processes are not evicted; rebooting into the fixed kernel is more reliable. Neither removes persistence the attacker installed after gaining root. [AlmaLinux][alma]
- Investigate what ran as root after the likely exploitation time: new accounts, SSH keys, cron/systemd units, modified binaries on disk, kernel modules and container images. Rotate credentials and keys stored on or reachable from the host. Rebuild from trusted media where root compromise is confirmed or cannot be ruled out.
- Review which local account, CI job or web application provided the initial foothold; fixing the kernel does not close that entry point.

## Sources

- [CVE-2026-99284][cve99284] — kernel.org CNA, published 2026-11-07. No score. Title is the fix commit. Unaffected from 7.2.15 on the 7.2 line, from 7.3.2 on the 7.3 line, and at 7.4-rc1.
- [ZDI-CAN-33367 report on LKML][report] (public report, CVSS vector, tested version 7.3-rc1 on Debian trixie, PoC source) and [ZDI upcoming advisories][zdi] (reported date, deadline, CVSS 3.0 calculator link).
- [Eric Dumazet's reply][dumazet], [v2 patch][patch] and [netdev `net` commit `79dc34beb1fd`][commit] — fix authorship, review, stable tag and commit time.
- [AlmaLinux, 2026-10-23][alma] — affected releases, testing kernels, `esp4`/`esp6` mitigation, cache-eviction guidance.
- [CloudLinux, updated 2026-10-30][cl] — confirmed root, affected matrix, production kernels for CloudLinux 7 hybrid, 8, 9 and 10, KernelCare status, user-namespace and module mitigations, CageFS test.
- [TuxCare, 2026-10-22 (modified 2026-10-23)][tux] — tested kernels, AppArmor bypass, prerequisites, KernelCare status, exploitation status.
- [Sysdig, 2026-10-24][sysdig] — syscall sequence, detection rule, related CVEs, seccomp guidance, exploitation status.
- [Red Hat RHSB-2026-014][rh] — Red Hat severity and status.
- [RHSA-2026:93412][rhsa9] — RHEL 9 kernel issued 2026-11-01. Its fixes list names ZDI-CAN-33367 with an empty CVE field.
- [RHSA-2026:93436][rhsa8z] — RHEL 8 kernel issued 2026-11-02, `kernel-4.18.0-553.181.1.el8_10`. The fixes list names ZDI-CAN-33367 (bug 2559835) and leaves the CVE field empty. It does not list CVE-2026-98432.
- [RHSA-2026:93437][rhsa8rt] — RHEL 8 real-time kernel issued 2026-11-02, `kernel-rt-4.18.0-553.181.1.rt7.522.el8_10`. Same empty-CVE ZDI-CAN-33367 bullet.
- [OSV CLSA-2026-1792751700][osv] — TuxCare ELS AlmaLinux 9.2 ESU kernel.
- [Ubuntu CVE tracker][ubuntu] and [USN-9765-1][usn9765] — 26.10 and 26.04 generic package floors; 24.04 and 22.04 work in progress; 20.04 and 18.04 vulnerable.
- [SUSE tracker][suse] — affected SLES products and unresolved packages.
- [The Hacker News, updated 2026-10-26][thn] — secondary summary; no new primary facts.
- [kernel.org releases][releases] and [kernel CVE process][kernelcve] — release and CVE status.

[report]: https://lore.kernel.org/lkml/BYAPR01MB3830CECF5D0871064C59BA0280662@BYAPR01MB3830.prod.exchangelabs.com/
[zdi]: https://www.zerodayinitiative.com/advisories/upcoming/
[dumazet]: https://lore.kernel.org/lkml/CAL4WiipTihtytPEPj5cSY+=t9NwRwRTfUQ_efCSWPT7nQ=0K0Q@mail.gmail.com/
[patch]: https://lore.kernel.org/all/20261022104217.1852191-1-pointerliu@126.com/
[commit]: https://github.com/kernelorg-mirror/linux_kernel_git_netdev_net/commit/79dc34beb1fdb3da79753e51e15c68591a2561fe
[v73]: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/net/core/skbuff.c?h=v7.3
[alma]: https://almalinux.org/blog/2026-10-23-zdi-can-33367/
[cl]: https://blog.cloudlinux.com/zdi-can-33367
[tux]: https://tuxcare.com/blog/zdi-ksmbd-bugs-cve/
[sysdig]: https://www.sysdig.com/blog/detecting-and-mitigating-zdi-can-33367-and-five-other-linux-flaws
[rh]: https://access.redhat.com/security/vulnerabilities/RHSB-2026-014
[rhsa9]: https://access.redhat.com/errata/RHSA-2026:93412
[rhsa8]: https://access.redhat.com/errata/RHSA-2026:93414
[rhsa8z]: https://access.redhat.com/errata/RHSA-2026:93436
[rhsa88]: https://access.redhat.com/errata/RHSA-2026:94303
[rhsa86]: https://access.redhat.com/errata/RHSA-2026:94996
[rhsa84z]: https://access.redhat.com/errata/RHSA-2026:94596
[rlsa9]: https://errata.rockylinux.org/RLSA-2026:93412
[rhsa8rt]: https://access.redhat.com/errata/RHSA-2026:93437
[rhsa10]: https://access.redhat.com/errata/RHSA-2026:93413
[rhsa94]: https://access.redhat.com/errata/RHSA-2026:94109
[rhsa96]: https://access.redhat.com/errata/RHSA-2026:94438
[rhsa92]: https://access.redhat.com/errata/RHSA-2026:94477
[rhsa92rt]: https://access.redhat.com/errata/RHSA-2026:94558
[rhsa100]: https://access.redhat.com/errata/RHSA-2026:94508
[rhsa7]: https://access.redhat.com/errata/RHSA-2026:95556
[elsa8]: https://linux.oracle.com/errata/ELSA-2026-93414.html
[elsa10]: https://linux.oracle.com/errata/ELSA-2026-93413.html
[osv]: https://osv.dev/vulnerability/CLSA-2026-1792751700
[thn]: https://thehackernews.com/2026/10/two-cvss-90-linux-ksmbd-rce-flaws.html
[cl7215]: https://cdn.kernel.org/pub/linux/kernel/v7.x/ChangeLog-7.2.15
[cl732]: https://cdn.kernel.org/pub/linux/kernel/v7.x/ChangeLog-7.3.2
[v74]: https://raw.githubusercontent.com/torvalds/linux/v7.4-rc1/net/core/skbuff.c
[releases]: https://www.kernel.org/releases.json
[kernelcve]: https://docs.kernel.org/process/cve.html
[almarepo]: https://repo.almalinux.org/almalinux/8/BaseOS/x86_64/os/Packages/
[cve99284]: https://www.cve.org/CVERecord?id=CVE-2026-99284
[ubuntu]: https://ubuntu.com/security/CVE-2026-99284
[usn9765]: https://ubuntu.com/security/notices/USN-9765-1
[suse]: https://www.suse.com/security/cve/CVE-2026-99284.html
