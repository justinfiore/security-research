# ASUS routers: AiCloud root command from the LAN, and a nearby denial of service

**Last updated:** 2026-12-02 (America/New_York)

[Main ASUS summary](../black-october-2026.md#asus-routers-aicloud-root-command-from-the-lan) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Two November 4, 2026 bulletins cover ASUSWRT firmware. Neither names a firmware build number. Both say to install the latest firmware for the model.

**[CVE-2026-84730](https://www.cve.org/CVERecord?id=CVE-2026-84730): ASUS (CNA) CVSS 4.0 8.7 High** (`AV:A/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`). A stack-based buffer overflow in the AiCloud feature lets an unauthenticated attacker on an adjacent network run commands as root through a crafted device name. ASUS's bulletin says the same flaw can cause a denial of service or execute arbitrary code. The record names ASUSWRT **3.0.0.4_386**, **3.0.0.4_388**, and **3.0.0.6_102**. The vector is adjacent, not internet-facing. NVD has not scored it. [Bulletin][aicloud] [CVE record][cve-aicloud]

**[CVE-2026-84729](https://www.cve.org/CVERecord?id=CVE-2026-84729): ASUS (CNA) CVSS 4.0 7.2 High** (`AV:A/AC:L/AT:N/PR:N/UI:N/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N`). An out-of-bounds write in a network service lets an unauthenticated nearby attacker write past the buffer or cause a denial of service with a crafted packet. The same three firmware series are affected. The bulletin's workaround is to turn off USB sharing and printer sharing you do not use. [Bulletin][firmware] [CVE record][cve-dos]

On November 10, ASUS published another Router Firmware update covering three High-severity flaws in its remote-file-access feature. **[CVE-2026-88707][cve-88707]** is a 7.1 adjacent-network, unauthenticated out-of-bounds write through oversized HTTP parameters that can crash the router. **[CVE-2026-88709][cve-88709]** is a 7.0 physical-access command injection: a USB device with a crafted directory name can run commands as root. **[CVE-2026-88710][cve-88710]** is an 8.7 adjacent-network, unauthenticated chain that can run commands as root. ASUS's entry lists the **3.0.0.4_386**, **3.0.0.4_388**, and **3.0.0.6_102** firmware series as affected products. [ASUS advisory API][asus-api-nov10]

ASUS's November 18 Router Firmware update includes **[CVE-2026-88711][cve-88711]**, CVSS 4.0 8.7 High: inducing a logged-in administrator to visit a malicious page can lead to root command execution. The ASUS CNA record identifies only the **3.0.0.6_102** series for this CVE. It also includes **[CVE-2026-93459][cve-93459]**, CVSS 4.0 8.5 High: a nearby administrator can send crafted format specifiers to read or write process memory and potentially deny service; its CNA record identifies the **3.0.0.4_386**, **3.0.0.4_388**, and **3.0.0.6_102** series. The advisory entry groups those three series as affected products for the whole bulletin; that grouping must not be read as a claim that every CVE, or every individual router model in a series, is affected or has a fixed image. [ASUS advisory API][asus-api-nov18]

For all five November CVEs above, ASUS says the primary mitigation is the latest firmware for the router's model. The advisories do not give fixed build numbers. That guidance does not mean an end-of-life model has an update: ASUS says EOL models that receive no new firmware should use its compensating controls or be replaced with a supported model.

A third bulletin the same morning, [CVE-2026-112116](https://www.cve.org/CVERecord?id=CVE-2026-112116), is ASUS System Control Interface **3.1.66.0 through 3.1.69.0**, CVSS 4.0 8.5 High. That one is local: a low-privileged user on the PC can read and write physical memory through the driver. It is not a router flaw. Update it from MyASUS, the ASUS support site, or Windows Update.

On December 2 ASUS published two more. [CVE-2026-124614](https://www.cve.org/CVERecord?id=CVE-2026-124614) is **CVSS 4.0 7.1 High** (`AV:A/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N`): a stack-based buffer overflow lets an unauthenticated user on an adjacent network crash a network service with a crafted UDP packet. The record names the **3.0.0.6.102** series only. [CVE-2026-16688](https://www.cve.org/CVERecord?id=CVE-2026-16688) is in the same bulletin and is **5.3 Medium**, below this guide's floor: an unauthenticated adjacent request changes internal files so device names display wrong. The bulletin, "Security Update for ASUS Router Firmware," is dated 2026-12-02 09:31 UTC (17:31 +0800). It names no firmware build number and says to install the latest firmware for the model. Its interim steps are a strong administration password, trusted devices only, and the web administration page off the WAN.

The same morning's System Control Interface bulletin is [CVE-2026-122998](https://www.cve.org/CVERecord?id=CVE-2026-122998), **CVSS 4.0 8.5 High**. A low-privileged local user is accepted as a trusted caller and reaches a package-update handler that runs a command as SYSTEM. The record names v3 **3.1.70.0 and earlier** on x86, v3 **3.2.69.0 and earlier** on ARM, and **1.1.40.0 and earlier** of the earlier interface. The bulletin, dated 2026-12-02 07:49 UTC (15:49 +0800), says the fix is on Windows Update and the ASUS support site, and that MyASUS shows the installed version under Settings, About. It does not print the fixed version number. This is a PC driver, not a router flaw.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02) for [CVE-2026-84730](https://www.cve.org/CVERecord?id=CVE-2026-84730), [CVE-2026-84729](https://www.cve.org/CVERecord?id=CVE-2026-84729), [CVE-2026-124614](https://www.cve.org/CVERecord?id=CVE-2026-124614), or [CVE-2026-122998](https://www.cve.org/CVERecord?id=CVE-2026-122998). ASUS does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| CVE records published | 2026-11-04 02:02:52 UTC (84730); same morning for 84729 | ASUS CNA. Both reserved 2026-09-02. [CVE-2026-84730][cve-aicloud] |
| AiCloud bulletin | 2026-11-04 09:35 UTC (17:35 +0800) | "Security Update for ASUS Router AiCloud Feature." No firmware build number. [Bulletin][aicloud] |
| Denial-of-service bulletin | 2026-11-04 03:00 UTC (11:00 +0800) | "Security Update for ASUS Router Firmware," CVE-2026-84729. [Bulletin][firmware] |
| Remote-file-access bulletin | 2026-11-10 08:01 UTC (16:01 +0800) | CVE-2026-88707, CVE-2026-88709, and CVE-2026-88710. ASUS directs users to install the latest firmware for their model; no fixed build number. [ASUS advisory API][asus-api-nov10] |
| Router firmware bulletin | 2026-11-18 00:32 UTC (08:32 +0800) | CVE-2026-88711 and CVE-2026-93459, among other CVEs. ASUS directs users to install the latest firmware for their model; no fixed build number. [ASUS advisory API][asus-api-nov18] |
| December router bulletin | 2026-12-02 09:31 UTC (17:31 +0800) | "Security Update for ASUS Router Firmware." CVE-2026-124614, CVSS 4.0 7.1, and CVE-2026-16688, 5.3. No build number. [Bulletin][firmware] |
| System Control Interface bulletin | 2026-12-02 07:49 UTC (15:49 +0800) | CVE-2026-122998, CVSS 4.0 8.5. A PC driver, not a router flaw. [CVE record][cve-sci2] |

## Detection

1. On the router, read the firmware version. The November 10 CVEs and CVE-2026-93459 affect **3.0.0.4_386**, **3.0.0.4_388**, and **3.0.0.6_102**; CVE-2026-88711's ASUS CNA record identifies **3.0.0.6_102** only. ASUS does not publish the build that contains the fix, so a version string inside one of those series is not proof of either state. Compare it with the current file on the model's support page; do not assume a model has a fix because another model in the same series does.
2. AiCloud is the feature CVE-2026-84730 names. A router with AiCloud off is outside the path that bulletin describes. The denial-of-service flaw is a separate network service; turning AiCloud off does not close it.
3. Both flaws need an attacker on an adjacent network: the LAN or the wireless LAN. A guest network that can still reach the router is adjacent. Remote WAN access is a separate exposure the bulletin tells you to turn off; the CVE records do not say the flaws are reachable from the internet.
4. ASUS publishes no indicators. A crash of a network service, or a new device name you did not set, is a lead, not proof.

## Remediation

1. Install the latest firmware for that model from the ASUS support page or the model's product page, then reboot. ASUS does not print a fixed build number in these router bulletins. A firmware file for a different model is not the fix; an EOL model without a new firmware image is not remediated by this instruction.
2. Until that firmware is running, turn **AiCloud** off. ASUS states that as the interim step for CVE-2026-84730. Also turn off USB sharing and printer sharing you do not use; that is the interim step for CVE-2026-84729.
3. Keep the web administration page off the WAN, and do not let untrusted devices onto the LAN or the wireless LAN. ASUS lists both. Neither replaces the firmware update.
4. The System Control Interface driver on a PC is a different product. Update it from MyASUS or Windows Update. A router firmware update does not change it.

## Verification

- The running firmware matches the current file on that model's ASUS support page, and the router was rebooted after the update.
- AiCloud, USB sharing, and printer sharing are off if you did not mean to leave them on.
- WAN remote administration is off, and a guest client cannot open the router's administration page.
- Do not send a crafted device name or an overlong packet to a production router.

## Compromise response

If the LAN was shared with untrusted devices while an affected build was running, preserve the configuration before you reset anything. Look for a changed administrator password, new port forwards, a changed DNS setting, and VPN or remote-access features you did not turn on. Updating the firmware closes the overflow ASUS describes. It does not show whether a command already ran, and it does not undo a setting an attacker changed. Treat a router that may have been reached as a foothold into the LAN behind it.

## Sources

- [AiCloud bulletin][aicloud] — 2026-11-04 09:35 UTC. CVE-2026-84730, CVSS 4.0 8.7. Adjacent, unauthenticated, denial of service or code execution. No firmware build number. Interim step is to disable AiCloud.
- [Router firmware bulletin][firmware] — 2026-11-04 03:00 UTC. CVE-2026-84729, CVSS 4.0 7.2. Adjacent denial of service. Interim step is to disable unused USB and printer sharing.
- [CVE-2026-84730][cve-aicloud] — ASUS CNA, published 2026-11-04. Root commands through a crafted device name. Series 3.0.0.4_386, 3.0.0.4_388, and 3.0.0.6_102.
- [CVE-2026-84729][cve-dos] — ASUS CNA, published 2026-11-04. Out-of-bounds write, denial of service. Same three series.
- [ASUS Router Firmware advisory API entry, 2026-11-10][asus-api-nov10] — CVE-2026-88707, CVE-2026-88709, and CVE-2026-88710. Lists the three firmware series as affected products and directs users to the latest firmware for their model.
- [CVE-2026-88707][cve-88707] — ASUS CNA, published 2026-11-10. Adjacent, unauthenticated out-of-bounds write, CVSS 4.0 7.1. The three firmware series.
- [CVE-2026-88709][cve-88709] — ASUS CNA, published 2026-11-10. Physical USB-device command injection, CVSS 4.0 7.0. The three firmware series.
- [CVE-2026-88710][cve-88710] — ASUS CNA, published 2026-11-10. Adjacent, unauthenticated root command execution, CVSS 4.0 8.7. The three firmware series.
- [ASUS Router Firmware advisory API entry, 2026-11-18][asus-api-nov18] — CVE-2026-88711 and CVE-2026-93459, among other CVEs. The entry groups three firmware series as affected products and directs users to the latest firmware for their model.
- [CVE-2026-88711][cve-88711] — ASUS CNA, published 2026-11-18. Malicious-page-induced root command execution, CVSS 4.0 8.7. The 3.0.0.6_102 series only.
- [CVE-2026-93459][cve-93459] — ASUS CNA, published 2026-11-18. Nearby administrator format-string memory read/write, CVSS 4.0 8.5. The three firmware series.
- [CVE-2026-112116][cve-sci] — ASUS System Control Interface 3.1.66.0 through 3.1.69.0, local, CVSS 4.0 8.5. Not a router flaw.
- [CVE-2026-124614][cve-udp] — ASUS CNA, published 2026-12-02 02:00 UTC. Adjacent UDP denial of service, CVSS 4.0 7.1. The 3.0.0.6.102 series.
- [CVE-2026-122998][cve-sci2] — ASUS CNA, published 2026-12-02 02:00 UTC. System Control Interface, local command execution as SYSTEM, CVSS 4.0 8.5. Not a router flaw.
- [CISA KEV JSON feed][kev] — none of the four listed (catalog 2026.11.30, checked 2026-12-02).

[aicloud]: https://www.asus.com/security-advisory
[firmware]: https://www.asus.com/security-advisory
[cve-aicloud]: https://www.cve.org/CVERecord?id=CVE-2026-84730
[cve-dos]: https://www.cve.org/CVERecord?id=CVE-2026-84729
[asus-api-nov10]: https://security-advisory-api.asus.com/api/v1/security/securities?pageNum=2
[cve-88707]: https://www.cve.org/CVERecord?id=CVE-2026-88707
[cve-88709]: https://www.cve.org/CVERecord?id=CVE-2026-88709
[cve-88710]: https://www.cve.org/CVERecord?id=CVE-2026-88710
[asus-api-nov18]: https://security-advisory-api.asus.com/api/v1/security/securities?pageNum=2
[cve-88711]: https://www.cve.org/CVERecord?id=CVE-2026-88711
[cve-93459]: https://www.cve.org/CVERecord?id=CVE-2026-93459
[cve-sci]: https://www.cve.org/CVERecord?id=CVE-2026-112116
[cve-udp]: https://www.cve.org/CVERecord?id=CVE-2026-124614
[cve-sci2]: https://www.cve.org/CVERecord?id=CVE-2026-122998
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
