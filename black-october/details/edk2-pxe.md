# TianoCore EDK II: PXE pre-boot remote code execution

**Last updated:** 2026-12-11 (America/New_York)

[Main summary](../black-october-2026.md#tianocore-edk-ii-pxe-pre-boot-remote-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents)

**[CVE-2026-97631](https://www.cve.org/CVERecord?id=CVE-2026-97631): TianoCore rates this CVSS 4.0 9.5 Critical** (`CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`). The affected `NetworkPkg/UefiPxeBcDxe` driver can copy oversized ICMP errors beyond its fixed receive buffer while a system is PXE booting.

The fix commit `fa789071` was merged on 2026-10-15. The stable tag **edk2-stable202611**, committed 2026-11-17 and released 2026-11-23, contains that commit: GitHub's compare shows the tag 209 commits ahead of it and zero behind. The release notes do not name the CVE. The advisory page, read 2026-12-01, still says "Not patched currently" and names the affected version as EDK II master as of 2026-09-14. A firmware vendor's own image is a separate build. Anthropic's write-up, published 2026-11-30, says the flaw was found in early September and that vendor firmware will take months. This guide did not re-check each vendor's firmware list.

Red Hat issued **RHSA-2026:104701** on 2026-11-30 for RHEL 8.8 ELLL, TUS, and SAP Update Services: `edk2-ovmf-20220126gitbb1bba3d77-4.el8_8.10.noarch`. Amazon Linux 2 Core's **ALAS2-2026-4047**, updated 2026-11-02, supplies `edk2-ovmf-20240813-315.amzn2.noarch` and the matching `edk2` tools packages. These are distribution packages for virtual-machine firmware, not evidence that an arbitrary physical-server firmware image is fixed.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). The advisory does not report active exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Public announcement | 2026-10-22; time/TZ unknown | TianoCore published GHSA-99cj-7hg9-mp4m. |
| Source fix | 2026-10-15 00:09 UTC | Pull request 13302 merged as `fa789071`. |
| Stable tag | 2026-11-23 01:37 UTC | edk2-stable202611 contains `fa789071`. The notes do not name the CVE. The advisory still says "Not patched currently". |
| Distribution packages | 2026-11-02 to 2026-11-30; time/TZ unknown | ALAS2-2026-4047 updates Amazon Linux 2 Core. RHSA-2026:104701 updates supported RHEL 8.8 service streams. |

## Detection

Inventory systems that PXE boot over IPv4 or IPv6, including provisioning and recovery workflows. Determine the firmware vendor and exact installed firmware build; EDK II is reference code, so a source-level fix does not establish that an OEM image includes it. A system not using PXE is not exposed through this driver path. Missing firmware inventory is **unknown**, not fixed.

For affected virtual machines, also inspect the installed distribution package: RHSA-2026:104701 identifies `edk2-ovmf-20220126gitbb1bba3d77-4.el8_8.10` for its RHEL 8.8 streams, and ALAS2-2026-4047 identifies `edk2-ovmf-20240813-315.amzn2` for Amazon Linux 2 Core.

## Remediation

For a build of the reference code, use **edk2-stable202611** or later: it contains `fa789071`. For an affected RHEL 8.8 service stream, install the RHSA-2026:104701 `edk2-ovmf` package; for Amazon Linux 2 Core, run `yum update --advisory ALAS2-2026-4047` (or `yum update edk2`). For a physical server, obtain a firmware update from the system or motherboard vendor that incorporates the fix; the stable tag and VM packages do not update a vendor image, and flashing an arbitrary upstream snapshot onto production hardware is not the remediation. Until that firmware is installed, disable PXE where it is not required and isolate provisioning networks so untrusted hosts cannot send ICMP errors to PXE clients. These controls reduce exposure only while a system is booting.

## Verification

Confirm the installed firmware version against the vendor's release notes, then test an ordinary authorized PXE boot on an isolated provisioning network. Do not send malformed ICMP traffic as a test.

## Compromise response

Treat suspected exploitation as firmware-level compromise: isolate the host, preserve provisioning and network logs, reflash from a vendor-trusted image where supported, and review OS deployment artifacts and credentials used during provisioning. OS reinstallation alone may not remove firmware persistence.

## Sources

- [TianoCore GHSA-99cj-7hg9-mp4m](https://github.com/tianocore/edk2/security/advisories/GHSA-99cj-7hg9-mp4m) — severity, affected component, conditions and patch status.
- [TianoCore PR 13302](https://github.com/tianocore/edk2/pull/13302) — proposed source fix.
- [edk2-stable202611](https://github.com/tianocore/edk2/releases/tag/edk2-stable202611) — released 2026-11-23T01:37:53Z. Contains `fa789071`. The notes do not name CVE-2026-97631.
- [Anthropic, server firmware vulnerability](https://www.anthropic.com/research/server-firmware-vulnerability) — published 2026-11-30. Found in early September. The reference fix was merged 2026-10-15. Vendor firmware is still rolling out.
- [RHSA-2026:104701](https://access.redhat.com/errata/RHSA-2026:104701) — issued 2026-11-30. Critical RHEL 8.8 service-stream update; `edk2-ovmf-20220126gitbb1bba3d77-4.el8_8.10`.
- [ALAS2-2026-4047](https://alas.aws.amazon.com/AL2/ALAS2-2026-4047.html) — Amazon Linux 2 Core, updated 2026-11-02. `edk2-ovmf-20240813-315.amzn2` and matching tools packages.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, checked 2026-12-01. Not listed.
