# VMware ESX: a 3D-enabled VM can run code on the host

**Last updated:** 2026-12-18 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-17 Broadcom published [VMSA-2026-0012][vmsa], covering 13 CVEs in ESX, vCenter, Workstation, Fusion, and Remote Console. Broadcom rates the advisory Critical, with CVSS 3.1 scores from 4.4 through 9.3. **[CVE-2026-149556][cve149556] is the ESX issue: Critical, CVSS 3.1 9.3 (`CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`).** It is a heap out-of-bounds memory-access flaw in the SVGA device. A malicious actor with administrative privileges in a virtual machine with 3D graphics acceleration enabled may execute code on the host. Broadcom's FAQ confirms that this can be a VM escape.

This is distinct from the network-reachable I/O-filter flaws in [VMSA-2026-0011](vmware-esx.md). The ESX fixed builds are the same ones from that advisory, so a host already on the VMSA-2026-0011 fixed build does not need another ESX update for CVE-2026-149556. The patch is cumulative; no prior patch is required.

The other two Critical 9.3 flaws are not ESX flaws: [CVE-2026-149557](https://www.cve.org/CVERecord?id=CVE-2026-149557) is a 9PFS shared-folder heap overflow in Workstation and Fusion, and [CVE-2026-149558](https://www.cve.org/CVERecord?id=CVE-2026-149558) is an out-of-bounds write in their VMXNET3 adapter. Each can let a guest administrator run code on that product's host; 9PFS is disabled by default, and non-VMXNET3 adapters are outside the latter issue. The same VMSA also fixes three Important vCenter flaws, including [CVE-2026-149565](https://www.cve.org/CVERecord?id=CVE-2026-149565), an 8.8 SMB-backup-workflow command injection.

**CISA KEV:** Not listed (catalog 2026.12.17, checked 2026-12-18) for any CVE in VMSA-2026-0012. The advisory does not report exploitation or publish compromise indicators. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private reports | Unknown | Broadcom says the vulnerabilities were privately reported but gives no report date. [VMSA][vmsa] |
| **Public announcement and fixes** | **2026-12-17; time/TZ unknown** | VMSA-2026-0012, initial advisory. [VMSA][vmsa] |
| **Last updated** | **2026-12-18 (America/New_York)** | New, distinct guest-to-host code-execution item. The ESX builds match VMSA-2026-0011. |

## Detection

- ESX 9.1.x below **ESXi-9.1.2.0-25946735**, ESX 9.0.x below **ESXi-9.0.2.0200-25953133**, and ESX 8.0 below **ESXi80U3m-25926933** are affected by CVE-2026-149556. Cloud Foundation 5.x is fixed in **5.2.5** through its asynchronous patching process. Telco Cloud Platform ESX 5.0.x and 5.1.x follow [KB467817][kb467817].
- Broadcom does not list ESX 7.0 in the response matrix. Its FAQ says to presume an end-of-general-support line is affected; an organization with extended support should contact Broadcom Support. Treat an unconfirmed ESX 7.0 installation as unresolved rather than as unaffected.
- Inventory virtual machines with 3D graphics acceleration enabled. Broadcom names the virtual-video-card 3D option and the `mks.enable3d` advanced setting as the configuration paths. The described attack path needs both a 3D-enabled VM and guest administrative privileges; their absence is not evidence that the host has the fixed build.
- Update the vSAN Witness Appliance to the fixed ESX version even though it does not run the affected virtual-machine workload, and update the ESX host that runs the appliance. [FAQ][faq]

## Remediation

1. Update ESX 9.1 to **ESXi-9.1.2.0-25946735**, ESX 9.0 to **ESXi-9.0.2.0200-25953133**, or ESX 8.0 to **ESXi80U3m-25926933**. Cloud Foundation 5.x uses **5.2.5** and its asynchronous patching process. These are the same ESX builds required by VMSA-2026-0011; do not repeat an already-complete host update solely for this advisory.
2. Put each host in maintenance mode and restart it through the supported remediation process. Running workloads can migrate with DRS/vMotion; workloads that cannot migrate must be shut down. The fixed version must be running, not only downloaded.
3. Broadcom lists **no workaround**. Disabling 3D graphics can reduce exposure to this individual vector, but it requires a guest reboot and is not a substitute for the update. Do not use `svga.vgaOnly` as a general mitigation: Broadcom warns it causes serious display problems on most supported guests. [FAQ][faq]
4. Apply the other VMSA-2026-0012 product updates where deployed: Workstation and Fusion 26H1 or 26H1u1 to **26H2**, and Remote Console 13.x to **13.1.2**. vCenter 9.1.x moves to **9.1.2.0100** and 8.0 to **8.0 U3n**; Broadcom lists the vCenter 9.0.x fix as **Patch pending**. For Cloud Foundation 5.x, use the asynchronous patch to vCenter 8.0 U3n. The VMSA's response matrix is the authority for Telco Cloud paths.
5. Restrict write access to a vCenter file-based backup repository to the vCenter backup account and the administrators who manage that repository. That reduces the stated precondition for CVE-2026-149565 but does not replace the vCenter update. [FAQ][faq]

## Verification

- Verify each ESX host reports the applicable fixed build and has restarted onto it: ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, or ESXi80U3m-25926933.
- Verify that every vSAN Witness Appliance and its underlying ESX host are at their applicable fixed versions.
- Where deployed, verify Workstation and Fusion report 26H2, Remote Console reports 13.1.2, and vCenter reports 9.1.2.0100 or 8.0 U3n. vCenter 9.0.x remains unremediated until Broadcom releases the pending patch.
- Do not attempt a malformed SVGA, shared-folder, VMXNET3, link, backup, or API request to test any of these flaws.

## Compromise response

The VMSA does not provide indicators of compromise. A host that ran an affected build with a 3D-enabled VM should be assessed using its normal ESX and vCenter incident-response process; preserve relevant host, vCenter, and guest records before cleanup. Review unexpected host configuration changes, installed packages, and privileged changes associated with affected workloads. Applying the update prevents the stated vulnerability path but cannot determine whether code ran before remediation.

## Sources

- [VMSA-2026-0012][vmsa] — Broadcom's initial advisory, issued and last updated 2026-12-17. It lists all 13 CVEs, affected products, CVSS vectors, fixed versions, and no workarounds.
- [VMSA-2026-0012 questions and answers][faq] — Broadcom's supplement. It confirms that CVE-2026-149556 can be a VM escape, the ESX builds match VMSA-2026-0011, and the 3D configuration conditions.
- [CVE-2026-149556][cve149556] — VMware by Broadcom CNA record, updated 2026-12-17. It gives the SVGA description, 9.3 vector, affected ESX ranges, and fixed builds.
- [CVE-2026-149565](https://www.cve.org/CVERecord?id=CVE-2026-149565) — VMware by Broadcom CNA record, updated 2026-12-17. It gives the vCenter SMB-backup command-injection description and affected/fixed branches.
- [CISA KEV JSON][kev] — catalog 2026.12.17, checked 2026-12-18. No VMSA-2026-0012 CVE is listed.

[vmsa]: https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937
[faq]: https://brcm.tech/vmsa-2026-0012-qna
[cve149556]: https://www.cve.org/CVERecord?id=CVE-2026-149556
[kb467817]: https://knowledge.broadcom.com/external/article/467817
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
