# Linux kernel: reuseport classic BPF race

**Last updated:** 2026-12-10 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-reuseport-bpf-race) · [Main TOC](../black-october-2026.md#table-of-contents)

[CVE-2026-52910](https://www.cve.org/CVERecord?id=CVE-2026-52910) is a Linux kernel classic BPF (cBPF) reuseport use-after-free. The Linux CNA scores it **CVSS 3.1 7.8 High**, `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`. Red Hat scores it **6.4 Moderate**, `AV:L/AC:H/PR:H/UI:N/S:U/C:H/I:H/A:H`; its assessment is product-specific. CISA says local exploitation may escalate privileges to root. Crash, memory corruption and potential kernel compromise are consequences, not proof that every attempt succeeds.

The CNA describes a local user creating a UDP `SO_REUSEPORT` group, attaching a classic filter, and replacing or detaching it while packets arrive. The old program is freed before concurrent RCU readers finish. The CNA says this local path can be reached without `CAP_NET_ADMIN` or user namespaces; do not assume disabling unprivileged **eBPF** blocks classic socket filters. Its description distinguishes the existing eBPF lifetime path from this cBPF bug. Distributions may backport or restrict features differently.

**CISA KEV:** Listed — added 2026-12-09, federal due date 2026-12-12. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
  - [Upstream fix floors](#upstream-fix-floors)
  - [Distribution tracking](#distribution-tracking)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Discovery and private report | Unknown | The CNA credits Eulgyu Kim; it does not establish a discovery date. |
| CNA publication | 2026-06-19 14:43:33 UTC | The published record lists upstream fixes; individual tag release dates are not established here. |
| Observed attempt | 2026-10-04 04:02–04:13 UTC | CrowdStrike reports three attempts in a container; it found no evidence the escape succeeded. This is not evidence of all exploitation outcomes. |
| Research publication | 2026-12-07; time unknown | [CrowdStrike incident report](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas). |
| CISA KEV added | 2026-12-09; time unknown | Federal due date 2026-12-12; listing date is not exploitation start. |

## Detection

1. Inventory hosts, VMs and container hosts: record `uname -r`, OS release, architecture, kernel flavor and installed package version. Containers share the host kernel; an image update alone is not a host fix. Cloud or appliance kernels need their own supplier's guidance.
2. Compare the **running** package with the exact vendor CVE advisory and flavor, including backports. An upstream version comparison alone cannot establish distribution status. Restricted local accounts, workloads and containers matter even without a publicly exposed UDP service: the CNA describes a locally created socket group.
3. Review available process, syscall/audit, container and kernel logs for suspicious local socket/filter activity, unusual binaries, privilege changes and crashes. The CNA's KASAN report names `reuseport_select_sock` and `vmalloc-out-of-bounds`; a similar trace warrants investigation but is not a unique exploitation signature. KASAN may not be enabled, and missing logs or alerts do not establish safety.
4. CrowdStrike observed an actor inspecting `/tmp/poc.log` during its attempts; this filename is only a contextual lead, not a reliable signature. Correlate with process and host evidence, not the filename alone. Do not execute a proof of concept to test production systems.

## Remediation

Prioritize a vendor-fixed kernel for each affected flavor, install it and **reboot into it**; installing a package does not replace the running kernel. If no fix is available, isolate affected hosts from untrusted users and workloads, restrict shell and workload deployment access, and move workloads to a fixed host where feasible. This reduces exposure, not a proven complete workaround; blocking external UDP or disabling unprivileged eBPF alone does not eliminate the locally created cBPF path. Review workload impact before applying restrictions.

CISA's [KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) requires vendor-directed mitigations and applicable [BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) and [forensic triage guidance](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk); it marks forensic triage **Yes** and ransomware use **Unknown**. The deadline binds U.S. federal civilian agencies; it is an urgency signal for others.

### Upstream fix floors

The [CNA record](https://cveawg.mitre.org/api/cve/CVE-2026-52910) identifies introduction in upstream 4.5 and mainline fix [18fc650ccd7f](https://git.kernel.org/linus/18fc650ccd7fe3376eca89203668cfb8268f60df), which defers cBPF freeing until an RCU grace period. Its first unaffected release in each listed line is **5.10.259, 5.15.210, 6.1.176, 6.6.143, 6.12.94, 6.18.36, 7.0.13 and 7.1**. These are branch-specific, not a single global floor. The CNA does not list fixed tags for other affected branches; their status is unconfirmed here. Vendor kernels can backport the change to older version numbers.

### Distribution tracking

Status checked 2026-12-10. Versions are vendor source/package versions, not interchangeable across flavors; consult linked advisories for architecture, subscription and exact binary packages. An unknown or deferred row is not a claim that no fix exists elsewhere. **Tracking status: awaiting-distros**: Ubuntu's Xilinx line is work in progress and Amazon's tracker still lists pending lines.

| Distribution / release | Status and primary source |
|---|---|
| RHEL 8 | [Red Hat API](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-52910.json): `kernel` and `kernel-rt` fix deferred; no affected-release erratum in the API. |
| RHEL 9 | Same API: `kernel` and `kernel-rt` fix deferred; no affected-release erratum. |
| RHEL 10 | Same API: `kernel` fix deferred; no affected-release erratum. EUS/E4S-specific package status is not separately established by this response; check the subscribed stream with Red Hat. [CVE page](https://access.redhat.com/security/cve/CVE-2026-52910). |
| Ubuntu 26.04 LTS | [Ubuntu tracker](https://ubuntu.com/security/CVE-2026-52910): generic `linux` fixed `7.0.0-31.31`; AWS `7.0.0-1012.12`, Azure `7.0.0-1014.14`. |
| Ubuntu 24.04 LTS | Generic `6.8.0-146.146`; HWE 7.0 `7.0.0-31.31~24.04.1`; AWS `6.8.0-1066.69`; Azure `6.8.0-1070.78`. `linux-xilinx` is vulnerable, work in progress at `6.8.0-1043.44`, not a released fix. [Tracker](https://ubuntu.com/security/CVE-2026-52910). |
| Ubuntu 22.04 LTS | Generic `5.15.0-198.208`; HWE 6.8 `6.8.0-149.149~22.04.1`; AWS `5.15.0-1117.124`; Azure `5.15.0-1123.132`. [Tracker](https://ubuntu.com/security/CVE-2026-52910). |
| Ubuntu 20.04 LTS | Generic `5.4.0-242.262`, HWE 5.15 `5.15.0-198.208~20.04.1`; Ubuntu Pro required. [Tracker](https://ubuntu.com/security/CVE-2026-52910). |
| Ubuntu 18.04 LTS | Generic `4.15.0-262.274`; HWE 5.4 `5.4.0-242.262~18.04.1`, Ubuntu Pro required. [USN-9032-1](https://ubuntu.com/security/notices/USN-9032-1), 2026-11-10, covers multiple older cloud kernels. |
| Ubuntu 16.04 / 14.04 extended support | Generic `linux` not affected per [tracker](https://ubuntu.com/security/CVE-2026-52910); some backported HWE/cloud kernels are affected and fixed via Pro/Legacy Support. Consult exact flavor, including [USN-9032-1](https://ubuntu.com/security/notices/USN-9032-1). |
| Debian 11 bullseye LTS | `linux` fixed `5.10.259-1`, [DLA-4664-1](https://security-tracker.debian.org/tracker/DLA-4664-1); `linux-6.1` fixed `6.1.176-1~deb11u1`, [DLA-4671-1](https://security-tracker.debian.org/tracker/DLA-4671-1). |
| Debian 12 bookworm | `linux` fixed `6.1.176-1`, [DLA-4665-1](https://security-tracker.debian.org/tracker/DLA-4665-1); security repository currently `6.1.194-1`. [Tracker](https://security-tracker.debian.org/tracker/CVE-2026-52910). |
| Debian 13 trixie | `linux` fixed `6.12.94-1`, [DSA-6355-1](https://security-tracker.debian.org/tracker/DSA-6355-1); current security version `6.12.121-1`. [Tracker](https://security-tracker.debian.org/tracker/CVE-2026-52910). |
| Debian testing forky | [Tracker](https://security-tracker.debian.org/tracker/CVE-2026-52910) marks `linux` `7.3.6-1` fixed; sid `7.3.8-1` also fixed. |
| SLES 12 SP5 LTSS | [SUSE tracker](https://www.suse.com/security/cve/CVE-2026-52910.html) lists `kernel-default` `4.12.14-122.323.1` for listed cloud images; verify product and repository. |
| SLES 15 SP4 / SP5 / SP6 LTSS | SUSE lists `kernel-default` respectively `5.14.21-150400.24.240.2`, `5.14.21-150500.55.189.1`, `6.4.0-150600.23.135.1` for listed products/images. [Tracker and advisories](https://www.suse.com/security/cve/CVE-2026-52910.html). |
| SLES 15 SP7 | `kernel-default` released `6.4.0-150700.53.78.1`; [SUSE-SU-2026:3790-1](https://lists.suse.com/pipermail/sle-security-updates/2026-August/028533.html), 2026-08-25. Some separately listed public-cloud and live-patching product components remain marked affected. [Tracker](https://www.suse.com/security/cve/CVE-2026-52910.html). |
| SLES 16.0 / 16.1 | SUSE lists 16.0 `kernel-default` `6.12.0-160000.37.1` for listed images; 16.1 `kernel-default` released, exact version not established here. [Tracker](https://www.suse.com/security/cve/CVE-2026-52910.html). |
| Amazon Linux 2 | [ALAS tracker](https://explore.alas.aws.amazon.com/CVE-2026-52910.html): core and 5.4 Extra pending; 5.10 Extra fixed [ALAS2KERNEL-5.10-2026-124](https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.10-2026-124.html), and 5.15 Extra fixed [ALAS2KERNEL-5.15-2026-110](https://alas.aws.amazon.com/AL2/ALAS2KERNEL-5.15-2026-110.html), 2026-07-20. The tracker gives 2026-07-06 for 5.10, whereas its advisory says 2026-07-08. |
| Amazon Linux 2023 | [ALAS tracker](https://explore.alas.aws.amazon.com/CVE-2026-52910.html) lists `kernel`, `kernel6.12`, `kernel6.18` fixed: [ALAS2023-2026-1924](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-1924.html), [1968](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-1968.html), [1925](https://alas.aws.amazon.com/AL2023/ALAS2023-2026-1925.html). The first and third advisories are dated 2026-07-07, versus 2026-07-06 in the tracker; 1968 is dated 2026-07-20. |
| AlmaLinux 8 / 9 / 10 | Exact CVE-specific errata and package status not established from the [AlmaLinux errata index](https://errata.almalinux.org/); do not infer fixes from RHEL. |
| Rocky Linux 8 / 9 / 10 | Exact CVE-specific errata and package status not established from the [Rocky errata index](https://errata.rockylinux.org/); verify the individual release. |
| Oracle Linux 8 | [Oracle CVE tracker](https://linux.oracle.com/cve/CVE-2026-52910.html) lists UEK [ELBA-2026-500163](https://linux.oracle.com/errata/ELBA-2026-500163.html), 2026-08-11. RHCK status not established. |
| Oracle Linux 9 | UEK [ELBA-2026-500163](https://linux.oracle.com/errata/ELBA-2026-500163.html), 2026-08-11, and [ELSA-2026-500248](https://linux.oracle.com/errata/ELSA-2026-500248.html), 2026-09-04; select the actual UEK branch. RHCK status not established. |
| Oracle Linux 10 | UEK [ELSA-2026-500248](https://linux.oracle.com/errata/ELSA-2026-500248.html), 2026-09-04. RHCK status not established. [Oracle tracker](https://linux.oracle.com/cve/CVE-2026-52910.html). |

Canonical names this CVE in [LSN-0123-1](https://ubuntu.com/security/notices/LSN-0123-1), 2026-11-30; check that the specific running kernel and Livepatch version are covered and applied using `canonical-livepatch status`. Do not generalize coverage to other builds or live-patch vendors. Other Ubuntu HWE, OEM and cloud flavors have separate statuses in the tracker; the examples above are not exhaustive.

## Verification

After reboot, compare `uname -r` with the installed vendor package and advisory for the actual flavor, architecture and stream; confirm the booted package includes this CVE fix. Check the package manager's installed version and vendor advisory, not merely the presence of a newer package. If using a vendor-confirmed live patch instead, confirm its reported application to the running build and CVE. If build mapping or live-patch coverage is unknown, verification is inconclusive. No exploit, packet generation or destructive test is required.

## Compromise response

For suspected activity, follow incident procedures: preserve volatile evidence, kernel logs and crash dumps where safe; isolate affected systems, examine local accounts, process ancestry, persistence and container/host boundaries, and investigate possible credential exposure. Follow the linked CISA forensic requirements where applicable. A patch or reboot does not remove persistence or undo credential theft. CrowdStrike's observed failed attempt does not prove other attempts failed, and lack of a kernel crash does not rule out exploitation.

## Sources

- [Linux CNA record](https://cveawg.mitre.org/api/cve/CVE-2026-52910) and [mainline fix](https://git.kernel.org/linus/18fc650ccd7fe3376eca89203668cfb8268f60df).
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.09, checked 2026-12-10.
- [CrowdStrike incident report](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas), 2026-12-07.
- Distribution trackers and advisories are linked per row above; their status can change. Unlisted appliances, downstream releases and exact unsupported branch backports require supplier confirmation.
