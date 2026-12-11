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
| Ubuntu tracker status checked | 2026-12-11 | Ubuntu lists `golang-gvisor-gvisor` as **Needs evaluation** on 24.04, 26.04 and 26.10 for CVE-2026-95702. Ubuntu's CVE-2026-96812 URL returned 404, so no Ubuntu package disposition can be claimed for that CVE. [Ubuntu 95702][ubuntu95702] |

## Qualification and scope

Qualify CVE-2026-95702 only where the actual gVisor runtime/Sentry is deployed and a workload can obtain normal container privileges plus access to an overlay filesystem inside that sandbox. Inventory `runsc` and the deployment configuration; a host merely carrying a Go library or a non-gVisor OCI runtime is not established as affected.

Qualify CVE-2026-96812 only on Linux gVisor deployments where the vulnerable gofer is used, CUSE is enabled on the host, and an untrusted principal can cause deployment of a container image with a `/dev/cuse` character-device node. Do not reduce the prerequisite to “a container user exists”: the CNA specifically requires image-deployment privileges and CUSE. Conversely, do not treat a container-image admission policy as proof of safety until it has been reviewed for device-node handling and the gVisor build is known fixed.

For Ubuntu, the published tracker makes CVE-2026-95702 a **needs-evaluation** lead, not a released Ubuntu fix. The Ubuntu status page for CVE-2026-96812 was unavailable (HTTP 404) at this review, an external source blocker for Ubuntu-specific package status. The upstream commit remains the authoritative minimum evidence for that CVE; obtain Canonical's package mapping before declaring an Ubuntu build fixed.

## Detection

1. Inventory every node that executes gVisor workloads: record the `runsc --version` output, package source/version, image digest or build commit, runtime class, and the Sentry/gofer configuration. Check the running artifact, not only a CI manifest.
2. For CVE-2026-95702, identify sandboxed overlay-filesystem use and tenants that can execute code with normal container privileges. This establishes exposure conditions, not exploitation.
3. For CVE-2026-96812, determine whether CUSE is enabled and whether workload image build, registry, or admission controls permit character-device nodes—especially `/dev/cuse`. Also establish whether the affected gofer mode is in use.
4. Preserve runtime, orchestration, image-admission, udev and host audit logs for unexpected device registration, anomalous Sentry crashes/restarts, unexpected privileged helper activity, or image-policy exceptions. Those signals are investigation leads, not unique IOCs.

An absent device node in one inspected image, missing logs, or an unavailable Ubuntu tracker does not prove a fleet is unaffected. Do not deploy a crafted device node or double-free proof of concept to test production systems.

## Remediation

1. Upgrade CVE-2026-95702 deployments to gVisor release **20260831.0 or later**, or to a vendor package explicitly documented as carrying the upstream fixes. The CNA references commits [90bc4fc][fix95702a], [25c7514][fix95702b], and [e4efb89][fix95702c]; use a supported release/package mapping rather than assuming an arbitrary cherry-pick covers every branch.
2. For CVE-2026-96812, move to a gVisor build containing commit [573a9e73cf844f][fix96812] or a vendor release explicitly mapping to it. The Debian tracker identifies that commit in release `20260824.0`; that is Debian's mapping, not proof for another distributor.
3. Until the upgrade is deployed, prevent untrusted image deployment and reject or quarantine images containing character-device nodes, particularly `/dev/cuse`; disable CUSE where operationally feasible. These measures address the CUSE path only and do not replace the VFS update for CVE-2026-95702.
4. Roll out runtime changes through the supported node-drain/redeploy process. Existing sandboxes retain their running Sentry processes; restart or redeploy affected workloads after updating the host runtime. Keep a tested rollback image, but do not roll back to a vulnerable runtime.

## Verification

- Confirm the installed and **running** `runsc`/gVisor build meets the applicable release or commit floor, and reconcile it with the vendor package advisory for the actual distribution.
- Drain/redeploy workloads and verify new sandboxes use the updated runtime; normal container start, filesystem, and network tests should succeed without exploit probes.
- Recheck image admission and CUSE policy with approved benign test images. Record the exception process for workloads that legitimately need devices.
- For Ubuntu, leave status as unknown until Canonical replaces “Needs evaluation” with a package disposition for CVE-2026-95702 and publishes a CVE-2026-96812 status page or notice.

## Compromise response

Treat a suspected CVE-2026-96812 event as a potential host-root incident: isolate the host, preserve volatile evidence and orchestration/audit/udev logs, rotate host and cluster credentials reachable from it, and rebuild from trusted media if root compromise cannot be excluded. For CVE-2026-95702, investigate the affected Sentry and tenant boundary while preserving the CNA's qualification that Sentry confinement remains in place; do not assume either host-root compromise or no impact. Patching/redeploying does not remove persistence or reverse credential access.

## Sources

- [Google CNA: CVE-2026-95702][cve95702] and [Ubuntu tracker][ubuntu95702] — scope, score, Ubuntu status and upstream references.
- [Google CNA: CVE-2026-96812][cve96812] — Linux/CUSE prerequisites, impact and fixing commit.
- [CISA KEV JSON feed][kev] — catalog 2026.12.10, checked 2026-12-11.
- [Debian tracker for CVE-2026-96812][debian96812] — release `20260824.0` mapping for the upstream commit; not a substitute for Ubuntu/vendor package confirmation.

[cve95702]: https://www.cve.org/CVERecord?id=CVE-2026-95702
[cve96812]: https://www.cve.org/CVERecord?id=CVE-2026-96812
[ubuntu95702]: https://ubuntu.com/security/CVE-2026-95702
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[debian96812]: https://security-tracker.debian.org/tracker/CVE-2026-96812
[fix95702a]: https://github.com/google/gvisor/commit/90bc4fc36fe442257a06ba15df00371561c183ed
[fix95702b]: https://github.com/google/gvisor/commit/25c75149bc0eeaa6a3a49b9bbe3473588b2af6df
[fix95702c]: https://github.com/google/gvisor/commit/e4efb89c787ef15b09e68d561f1303380e1d5a77
[fix96812]: https://github.com/google/gvisor/commit/573a9e73cf844f
