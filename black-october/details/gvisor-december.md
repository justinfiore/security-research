# gVisor: Sentry code execution and CUSE host-root escape

**Last updated:** 2026-12-11 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents)

[CVE-2026-95702](https://www.cve.org/CVERecord?id=CVE-2026-95702) is a VFS `MemoryFile` double-free/use-after-free in gVisor before release `20260831.0`. Google rates it **CVSS 4.0 8.5 High**: a user with ordinary container privileges can execute code in the host Sentry process through an in-sandbox overlay filesystem. The CNA explicitly says that Sentry remains confined by host Linux seccomp and namespace boundaries; this is not, by itself, evidence of unrestricted host-root execution.

[CVE-2026-96812](https://www.cve.org/CVERecord?id=CVE-2026-96812) is a Linux-only gofer character-device passthrough issue before commit `573a9e73cf844f`, with **CVSS 4.0 8.8 High** from Google. It requires CUSE to be enabled and an attacker able to deploy a container image containing `/dev/cuse`; the CNA says that path can lead to root code execution on the host through CUSE ioctl handling and a root udev helper.

**CISA KEV:** [CVE-2026-95702](https://www.cve.org/CVERecord?id=CVE-2026-95702) and [CVE-2026-96812](https://www.cve.org/CVERecord?id=CVE-2026-96812) are not listed (catalog 2026.12.10, checked 2026-12-11). No primary source reviewed here establishes in-the-wild exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Qualification and scope](#qualification-and-scope)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date | Evidence |
|---|---|---|
| CVE-2026-96812 published | 2026-09-25 | Google CNA record; affected before commit `573a9e73cf844f`. [CVE-2026-96812][cve96812] |
| CVE-2026-95702 published | 2026-10-09 | Google CNA record; affected before release `20260831.0`. [CVE-2026-95702][cve95702] |
| Downstream package status checked | 2026-12-11 | Ubuntu lists `golang-gvisor-gvisor` as **Needs evaluation** on 24.04, 26.04 and 26.10, and **Not in release** on 22.04, for CVE-2026-95702. Its CVE-2026-96812 URL returned 404. Debian marks `golang-gvisor-gvisor` fixed in forky/sid at `0.0~20261026.0-3` (first fixed unstable version `0.0~20261026.0-1`) and vulnerable in bookworm (`0.0~20221219.0-2`) and trixie (`0.0~20240729.0-4`) for both CVEs. [Ubuntu 95702][ubuntu95702] · [Debian 95702][debian95702] · [Debian 96812][debian96812] |

## Qualification and scope

Qualify CVE-2026-95702 only where the actual gVisor runtime/Sentry is deployed and a workload can obtain normal container privileges plus access to an overlay filesystem inside that sandbox. Inventory `runsc` and the deployment configuration; a host merely carrying a Go library or a non-gVisor OCI runtime is not established as affected.

Qualify CVE-2026-96812 only on Linux gVisor deployments where the vulnerable gofer is used, CUSE is enabled on the host, and an untrusted principal can cause deployment of a container image with a `/dev/cuse` character-device node. Do not reduce the prerequisite to “a container user exists”: the CNA specifically requires image-deployment privileges and CUSE. Conversely, do not treat a container-image admission policy as proof of safety until it has been reviewed for device-node handling and the gVisor build is known fixed.

The upstream floors are not downstream package dispositions. For Ubuntu, CVE-2026-95702 is **Needs evaluation** on 24.04, 26.04 and 26.10, and **Not in release** on 22.04; none is a released Ubuntu fix. The Ubuntu status page for CVE-2026-96812 was unavailable (HTTP 404) at this review, so no Ubuntu package disposition can be claimed for it. Obtain Canonical's package mapping before declaring an Ubuntu build fixed.

For Debian, the tracker marks `golang-gvisor-gvisor` fixed in forky/sid and vulnerable in bookworm and trixie for both CVEs. That is Debian's package disposition, separate from the upstream `20260831.0` release and `573a9e73cf844f` commit floors. No other distribution's gVisor package status was established from the reviewed sources; do not infer one from either Debian's mapping or an upstream version.

## Detection

1. Inventory every node that executes gVisor workloads: record the `runsc --version` output, package source/version, image digest or build commit, runtime class, and the Sentry/gofer configuration. Check the running artifact, not only a CI manifest.
2. For CVE-2026-95702, identify sandboxed overlay-filesystem use and tenants that can execute code with normal container privileges. This establishes exposure conditions, not exploitation.
3. For CVE-2026-96812, determine whether CUSE is enabled and whether workload image build, registry, or admission controls permit character-device nodes—especially `/dev/cuse`. Also establish whether the affected gofer mode is in use.
4. Preserve runtime, orchestration, image-admission, udev and host audit logs for unexpected device registration, anomalous Sentry crashes/restarts, unexpected privileged helper activity, or image-policy exceptions. Those signals are investigation leads, not unique IOCs.

An absent device node in one inspected image, missing logs, or an unavailable Ubuntu tracker does not prove a fleet is unaffected. Do not deploy a crafted device node or double-free proof of concept to test production systems.

## Remediation

1. Upgrade CVE-2026-95702 deployments upstream to gVisor release **20260831.0 or later**, or to a supplier package explicitly documented as carrying that release's fixes. The CNA references commits [90bc4fc][fix95702a], [25c7514][fix95702b], and [e4efb89][fix95702c]; use a supported release/package mapping rather than assuming an arbitrary cherry-pick covers every branch.
2. For CVE-2026-96812, move to a gVisor build containing commit [573a9e73cf844f][fix96812] or to a supplier package explicitly documented as carrying it. Debian maps that commit to release `20260824.0`; that mapping is not proof for another distributor.
3. On Debian, the tracked fixed package is `golang-gvisor-gvisor` `0.0~20261026.0-1` or later in unstable; current forky/sid is `0.0~20261026.0-3`. Do not treat the tracked bookworm or trixie packages as fixed. On Ubuntu, wait for a Canonical package disposition or use an independently verified gVisor build; do not substitute Debian's version for Ubuntu.
4. Until the upgrade is deployed, prevent untrusted image deployment and reject or quarantine images containing character-device nodes, particularly `/dev/cuse`; disable CUSE where operationally feasible. These measures address the CUSE path only and do not replace the VFS update for CVE-2026-95702.
5. Roll out runtime changes through the supported node-drain/redeploy process. Existing sandboxes retain their running Sentry processes; restart or redeploy affected workloads after updating the host runtime. Keep a tested rollback image, but do not roll back to a vulnerable runtime.

## Verification

- Confirm the installed and **running** `runsc`/gVisor build meets the applicable release or commit floor, and reconcile it with the vendor package advisory for the actual distribution.
- Drain/redeploy workloads and verify new sandboxes use the updated runtime; normal container start, filesystem, and network tests should succeed without exploit probes.
- Recheck image admission and CUSE policy with approved benign test images. Record the exception process for workloads that legitimately need devices.
- For Debian, verify the actual suite and `golang-gvisor-gvisor` version against the tracker: bookworm and trixie remain marked vulnerable, while forky/sid are marked fixed. For Ubuntu, leave CVE-2026-95702 unconfirmed until Canonical replaces “Needs evaluation” and CVE-2026-96812 unknown until it publishes a status page or notice. Treat other distributions as unknown unless their maintainer supplies a package mapping.

## Compromise response

Treat a suspected CVE-2026-96812 event as a potential host-root incident: isolate the host, preserve volatile evidence and orchestration/audit/udev logs, rotate host and cluster credentials reachable from it, and rebuild from trusted media if root compromise cannot be excluded. For CVE-2026-95702, investigate the affected Sentry and tenant boundary while preserving the CNA's qualification that Sentry confinement remains in place; do not assume either host-root compromise or no impact. Patching/redeploying does not remove persistence or reverse credential access.

## Sources

- [Google CNA: CVE-2026-95702][cve95702] and [gVisor 20260831.0 release][gvisor95702release] — upstream scope, score and fixed release.
- [Google CNA: CVE-2026-96812][cve96812] — Linux/CUSE prerequisites, impact and fixing commit.
- [Ubuntu tracker for CVE-2026-95702][ubuntu95702] — Ubuntu package status; the CVE-2026-96812 page returned 404 at review.
- [CISA KEV JSON feed][kev] — catalog 2026.12.10, checked 2026-12-11.
- [Debian trackers for CVE-2026-95702][debian95702] and [CVE-2026-96812][debian96812] — package dispositions and upstream-fix mappings; not a substitute for Ubuntu or other vendor confirmation.

[cve95702]: https://www.cve.org/CVERecord?id=CVE-2026-95702
[cve96812]: https://www.cve.org/CVERecord?id=CVE-2026-96812
[ubuntu95702]: https://ubuntu.com/security/CVE-2026-95702
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[gvisor95702release]: https://github.com/google/gvisor/releases/tag/release-20260831.0
[debian95702]: https://security-tracker.debian.org/tracker/CVE-2026-95702
[debian96812]: https://security-tracker.debian.org/tracker/CVE-2026-96812
[fix95702a]: https://github.com/google/gvisor/commit/90bc4fc36fe442257a06ba15df00371561c183ed
[fix95702b]: https://github.com/google/gvisor/commit/25c75149bc0eeaa6a3a49b9bbe3473588b2af6df
[fix95702c]: https://github.com/google/gvisor/commit/e4efb89c787ef15b09e68d561f1303380e1d5a77
[fix96812]: https://github.com/google/gvisor/commit/573a9e73cf844f
