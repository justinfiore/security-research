# Linux kernel: Use-After-Rebirth socket-reuse flaws

**Last updated:** 2026-12-13 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-use-after-rebirth---socket-reuse-local-root-flaws) · [Main TOC](../black-october-2026.md#table-of-contents)

[CVE-2026-143204](https://www.cve.org/CVERecord?id=CVE-2026-143204) and [CVE-2026-143466](https://www.cve.org/CVERecord?id=CVE-2026-143466) are Linux TCP/IP memory-safety flaws disclosed by Hyunwoo Kim as **Use-After-Rebirth**. The Linux kernel CNA rates each **CVSS 3.1 7.8 High** (`CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`). A local low-privileged process is required; neither record describes a remote-only path or a user-namespace prerequisite.

- **CVE-2026-143204** blocks unsafe transitions between TCP listener and connected roles, including `listen()` + `shutdown()` + `connect()` and `connect()` + `connect(AF_UNSPEC)` + `listen()`.
- **CVE-2026-143466** removes the `IPV6_ADDRFORM` IPv6-to-IPv4 conversion that can leave a listener child with a stale IPv6-state pointer.

The researcher reports public Ubuntu proofs of concept that obtain a root shell on Ubuntu 26.04 with `7.0.0-30-generic`, and reports container escape potential. Those local-root claims are researcher-reported and have **not** been independently reproduced for this guide. The disclosure does not establish exploitation in the wild.

**CISA KEV:** Not listed (catalog 2026.12.11, checked 2026-12-12). Neither CVE is listed. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
  - [Upstream fixes](#upstream-fixes)
  - [Distribution tracking](#distribution-tracking)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Private discovery/report | Unknown | The oss-security post says an embargo agreed with linux-distros had expired; it does not establish the private-report date. |
| Researcher patch series | 2026-08-24; time/TZ unknown | The upstream fixes cite Kim's netdev series. |
| Upstream fixes | 2026-09-08 UTC | Mainline commits [`8cc3aef0cb19`](https://git.kernel.org/linus/8cc3aef0cb198049805ecc061a2cc7b79b0ae43e) and [`31c5ea8a3296`](https://git.kernel.org/linus/31c5ea8a3296e1486ac34bccea452bfe8c0bb1f9) were committed on this UTC date; both are in 7.4-rc1. |
| CVE-2026-143204 published | 2026-12-03 09:20:28 UTC | Linux kernel CNA publication. |
| CVE-2026-143466 published | 2026-12-07 01:19:56 UTC | Linux kernel CNA publication. |
| Stable releases | 2026-12-06; time/TZ unknown | The CNA records identify fixed stable release floors. The later floor on a branch is required to address both CVEs. |
| Public disclosure and researcher PoCs | 2026-12-09; time/TZ unknown | Kim posted to oss-security after the embargo and published the UAR repository. Its local-root claims have not been independently reproduced for this guide. |

## Detection

1. Inventory each host, VM and container host: record `uname -r`, OS release, architecture, kernel flavor and installed package version. Containers share the host kernel; an updated container image does not update the host kernel.
2. Match the **running** kernel to the exact distribution tracker or advisory for **both** CVEs. Do not infer a distribution fix from its apparent upstream version: distributions can backport fixes without changing that version string.
3. Identify exposure to the documented local paths. CVE-2026-143204 requires a process able to create TCP sockets and drive the listener/connected role transitions. CVE-2026-143466 requires a process able to use `IPV6_ADDRFORM` on an established, IPv4-mapped IPv6 socket and subsequently reuse it as a listener. Restricting user namespaces alone does not remove either reported path.
4. Review process, audit, container-runtime and kernel/crash logs for unexpected local socket manipulation, abnormal privilege changes, suspicious binaries and kernel memory-safety faults. A TCP or IPv6 kernel oops is not a unique indicator of either CVE, and the absence of an oops, audit event or retained logs does not establish that a host is safe or uncompromised.
5. Do not run the public proof of concepts against production systems to determine applicability.

## Remediation

Install a vendor package that explicitly fixes **both** CVEs, then **reboot into the fixed kernel**. Installing a package alone does not replace the running kernel. Test rollout and rollback plans first, particularly for networking workloads.

The upstream fixes intentionally change UAPI behavior: software relying on the blocked TCP role transitions must be rewritten, and software using `IPV6_ADDRFORM` must move to supported dual-stack socket behavior. The upstream commit notes that `SO_DOMAIN` can replace `getsockopt(IPV6_ADDRFORM)`. Do not cherry-pick an upstream change into a production distribution kernel unless the distribution supports that approach.

Until a vendor-fixed kernel is available, reduce the opportunity for untrusted local code to run: restrict shell access, CI jobs, workload deployment and multi-tenant/container placement on affected hosts, and move sensitive workloads to a confirmed fixed host where feasible. These are exposure reductions, not a proven complete workaround.

### Upstream fixes

The Linux CNA marks kernels from 2.6.12 as affected and identifies the following first unaffected stable releases. For a branch to be protected from this pair, use the later floor in the last column. The CNA lists no fixed release for 5.10 or 5.15; those retired upstream branches need a supported kernel line or a vendor-confirmed backport.

| Upstream branch | CVE-2026-143204 first fixed | CVE-2026-143466 first fixed | First release fixing both |
|---|---:|---:|---:|
| 6.1 | 6.1.194 | 6.1.194 | **6.1.194** |
| 6.6 | 6.6.164 | 6.6.164 | **6.6.164** |
| 6.12 | 6.12.120 | 6.12.121 | **6.12.121** |
| 6.18 | 6.18.66 | 6.18.67 | **6.18.67** |
| 7.3 | 7.3.7 | 7.3.8 | **7.3.8** |
| mainline | 7.4-rc1 | 7.4-rc1 | **7.4-rc1** |

Commit `8cc3aef0cb19` records socket state while unhashing and rejects the unsafe rehash transitions with `-EINVAL`. Commit `31c5ea8a3296` removes `IPV6_ADDRFORM`. They are mainline fixes; distribution package availability is tracked separately below.

### Distribution tracking

Status checked 2026-12-12. Package versions and release status are distribution- and flavor-specific. **Tracking status: awaiting-distros**: supported rows in the Red Hat, Ubuntu and SUSE trackers remain affected or vulnerable, and Amazon Linux still has pending packages. A row without a released package is not a claim that no other distribution has a backport.

| Distribution / release | Status and primary source |
|---|---|
| RHEL 8 | Both `kernel` and `kernel-rt` are **Affected** and the Red Hat security-data API lists no affected-release erratum or fixed package. [CVE-2026-143204 API](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-143204.json); [CVE-2026-143466 API](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-143466.json), checked 2026-12-12. |
| RHEL 9 | Both `kernel` and `kernel-rt` are **Affected**; no erratum or fixed package is listed in the same Red Hat API responses (checked 2026-12-12). Check the subscribed EUS/E4S stream before deployment. |
| RHEL 10 | `kernel` is **Affected**; no erratum or fixed package is listed in the same Red Hat API responses (checked 2026-12-12). |
| Ubuntu 26.04 LTS | `linux` is **Vulnerable** for both CVEs; no fixed package is listed. [Ubuntu CVE-2026-143204](https://ubuntu.com/security/CVE-2026-143204) (last updated 2026-12-09) and [CVE-2026-143466](https://ubuntu.com/security/CVE-2026-143466) (last updated 2026-12-10). |
| Ubuntu 24.04 LTS | `linux` is **Vulnerable** for both CVEs; listed HWE/cloud flavors must be checked separately and no fixed package is listed. [Ubuntu trackers](https://ubuntu.com/security/CVE-2026-143204). |
| Ubuntu 22.04 LTS | `linux` is **Vulnerable** for both CVEs; the trackers also list vulnerable HWE, cloud and real-time flavor rows. No fixed package is listed. [Ubuntu trackers](https://ubuntu.com/security/CVE-2026-143466). |
| Ubuntu 20.04 LTS | `linux` is **Vulnerable** for both CVEs; listed HWE/cloud flavors require their own tracker status. No fixed package is listed. [Ubuntu trackers](https://ubuntu.com/security/CVE-2026-143204). |
| Debian 12 bookworm (oldstable) | `linux` is fixed in bookworm-security **6.1.194-1**, [DLA-4974-1](https://security-tracker.debian.org/tracker/DLA-4974-1), dated 2026-12-08. The regular bookworm `6.1.176-1` row remains vulnerable. [CVE-2026-143204](https://security-tracker.debian.org/tracker/CVE-2026-143204) and [CVE-2026-143466](https://security-tracker.debian.org/tracker/CVE-2026-143466). |
| Debian 13 trixie (stable) | `linux` is fixed in trixie-security **6.12.121-1**, [DSA-6688-1](https://security-tracker.debian.org/tracker/DSA-6688-1), dated 2026-12-07. The regular trixie `6.12.117-1` row remains vulnerable. |
| Debian testing forky | `linux` **7.3.8-1** is fixed; sid is also fixed at that version. [Debian trackers](https://security-tracker.debian.org/tracker/CVE-2026-143466). |
| SUSE / SLES | **Pending** overall: SLES 15 SP7, 16.0 and 16.1 `kernel-default` rows are **Affected**, with no SUSE security announcement or fixed package. [CVE-2026-143204](https://www.suse.com/security/cve/CVE-2026-143204.html) and [CVE-2026-143466](https://www.suse.com/security/cve/CVE-2026-143466.html), last modified 2026-12-09. Track the exact SLES, LTSS and real-time product row. |
| Amazon Linux 2 | Core `kernel` is **Pending Fix** for both CVEs. `kernel-5.4`, `kernel-5.10`, and `kernel-5.15` Extra are fixed for both by ALAS advisories dated 2026-12-09: [ALAS2KERNEL-5.4-2026-141](https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.4-2026-141.html), [5.10-2026-142](https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.10-2026-142.html), and [5.15-2026-125](https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.15-2026-125.html). [ALAS CVE-2026-143204 tracker](https://explore.alas.aws.amazon.com/CVE-2026-143204.html); [CVE-2026-143466 tracker](https://explore.alas.aws.amazon.com/CVE-2026-143466.html), checked 2026-12-13. |
| Amazon Linux 2023 | `kernel` and `kernel6.18` are fixed for both CVEs by [ALAS2023-2026-3613](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3613.html) and [ALAS2023-2026-3608](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3608.html), dated 2026-12-09; `kernel6.12` is fixed for CVE-2026-143466 by [ALAS2023-2026-3611](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-3611.html) but remains **Pending Fix** for CVE-2026-143204. Use the per-CVE [ALAS CVE-2026-143204 tracker](https://explore.alas.aws.amazon.com/CVE-2026-143204.html) and [CVE-2026-143466 tracker](https://explore.alas.aws.amazon.com/CVE-2026-143466.html) for the booted flavor, checked 2026-12-13. |
| AlmaLinux 8 / 9 / 10 | **Needs triage:** no CVE-specific fixed package or erratum was established from the [AlmaLinux errata index](https://errata.almalinux.org/) on 2026-12-12. Do not infer coverage from RHEL. |
| Rocky Linux 8 / 9 / 10 | **Needs triage:** no CVE-specific fixed package or erratum was established from the [Rocky Linux errata index](https://errata.rockylinux.org/) on 2026-12-12. Do not infer coverage from RHEL. |
| Oracle Linux 8 / 9 / 10 | **Needs triage:** no CVE-specific Oracle Linux tracker/erratum package was established on 2026-12-12. Check both UEK and RHCK before treating a host as fixed. |

No vendor-confirmed live-patch coverage was found in the checked sources. Do not assume that kpatch, Livepatch, KernelCare or Ksplice covers either CVE without a vendor statement naming it.

## Verification

1. Reboot, then record `uname -r` and verify it is the intended booted kernel, not merely an installed package.
2. Verify the installed package and kernel flavor against the applicable vendor row and advisory above; confirm that it covers **both** CVEs. A release that fixes CVE-2026-143204 alone is insufficient on 6.12, 6.18 and 7.3.
3. For an approved vendor live patch, confirm through that vendor's supported status command and advisory that both CVEs are applied to the running build. Otherwise, live-patch status is unknown.
4. Exercise normal application networking in a staged environment after the update. In particular, find and replace dependencies on the rejected TCP transitions and `IPV6_ADDRFORM`. Do not use an exploit or proof of concept as a production verification method.

## Compromise response

Treat suspected exploitation as a host-kernel incident: preserve volatile evidence, relevant process and container metadata, audit logs, kernel logs and crash dumps where safe; isolate the host; review local accounts, process ancestry, privileged containers, workload deployment, persistence and credentials; and rotate secrets that may have been exposed. Examine adjacent hosts that accepted the same untrusted workload. Patching and rebooting close the known path but do not remove persistence, restore altered data or establish that no exploitation occurred. The researcher-reported PoC claim and lack of KEV listing do not answer that question.

## Sources

- Linux CNA records: [CVE-2026-143204](https://www.cve.org/CVERecord?id=CVE-2026-143204) and [CVE-2026-143466](https://www.cve.org/CVERecord?id=CVE-2026-143466). These establish the CNA, CVSS 3.1 7.8 High ratings, affected ranges and stable fix floors.
- Upstream mainline fixes: [`8cc3aef0cb19`](https://git.kernel.org/linus/8cc3aef0cb198049805ecc061a2cc7b79b0ae43e) and [`31c5ea8a3296`](https://git.kernel.org/linus/31c5ea8a3296e1486ac34bccea452bfe8c0bb1f9); associated stable backports are referenced by the CNA records.
- Hyunwoo Kim's [oss-security disclosure](https://www.openwall.com/lists/oss-security/2026/12/09/12) and [V4bel/UAR repository](https://github.com/V4bel/UAR). PoC and local-root assertions are attributed to the researcher and were not independently reproduced for this guide.
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.11, checked 2026-12-12.
- Distribution trackers and advisories are linked in [Distribution tracking](#distribution-tracking). Status can change; unlisted products and downstream backports require supplier confirmation.
