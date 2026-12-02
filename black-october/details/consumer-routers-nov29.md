# D-Link and Tenda: a request runs a command before login

**Last updated:** 2026-12-01 (America/New_York)

[Main guide](../black-october-2026.md#d-link-and-tenda-a-request-runs-a-command-before-login)

VulDB published ten Critical records on November 29 and November 30 for four consumer routers. None names a fixed firmware. D-Link's open notice for the R95 is a different, older flaw.

**[CVE-2026-138226](https://www.cve.org/CVERecord?id=CVE-2026-138226), [CVE-2026-138225](https://www.cve.org/CVERecord?id=CVE-2026-138225), and [CVE-2026-138227](https://www.cve.org/CVERecord?id=CVE-2026-138227): VulDB (CNA) CVSS 4.0 10.0 Critical and CVSS 3.1 10.0 Critical.** Each vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:P`. The weakness is CWE-78. On a D-Link **R95 at firmware 1.04B04Beta**, the DHMAPI interface in `/bin/ssi` passes a request value to a command. The arguments are `URI` in `SetSecureDNSSettings`, `Hostname` in `SetQoSHostInfo`, and `TZLocation` in `SetTimeSettings`. [CVE-2026-138355](https://www.cve.org/CVERecord?id=CVE-2026-138355), published 2026-11-30, is a fourth on the same firmware and the same file: `Username` in `SetTriggerPPPoEValidate`. The records say the attack is remote and that a proof of concept is public. They name no other firmware and no fix. NVD has not scored them.

**[CVE-2026-138165](https://www.cve.org/CVERecord?id=CVE-2026-138165): VulDB CVSS 4.0 10.0 and CVSS 3.1 10.0.** Same vector. On a D-Link **R15 through firmware 1.22**, the upload handler at `/flupl/nodered` passes the `filename` argument to a command. The record lists 1.0 through 1.22 as affected and names no fix.

**[CVE-2026-138361](https://www.cve.org/CVERecord?id=CVE-2026-138361), [CVE-2026-138362](https://www.cve.org/CVERecord?id=CVE-2026-138362), [CVE-2026-138365](https://www.cve.org/CVERecord?id=CVE-2026-138365), and [CVE-2026-138366](https://www.cve.org/CVERecord?id=CVE-2026-138366): VulDB CVSS 4.0 10.0 and CVSS 3.1 10.0.** Same vector. The weakness is CWE-121, a stack overflow. On a D-Link **R18 at firmware 1.20.B01**, `httpd` overflows in `is_session_valid` (including the `API-AUTH` argument), `GetDeviceSettings`, and `GetDeviceSettings_put` (the `Target` argument). The records say the attack is remote and that a proof of concept is public. They name no other firmware and no fix.

**[CVE-2026-138274](https://www.cve.org/CVERecord?id=CVE-2026-138274): VulDB CVSS 4.0 10.0 and CVSS 3.1 10.0.** Same vector. The weakness is CWE-287. On a Tenda **W12 at firmware 3.0.0.7**, `loginCheck` in `/bin/httpd` does not check authentication. The record says the attack is remote and that a proof of concept is public. It names no other firmware and no fix.

Two more on the D-Link **DIR-629 at 1.03.B01** need a low-privileged login. [CVE-2026-138201](https://www.cve.org/CVERecord?id=CVE-2026-138201) and [CVE-2026-138199](https://www.cve.org/CVERecord?id=CVE-2026-138199) are CVSS 4.0 9.4 and CVSS 3.1 9.9: the NTP time service and the DHCP server pass a request value to a command. D-Link's SAP10491, updated February 2, 2026, lists the DIR-629 (non-US, revision A, 1.03.B01 and earlier) as end of support on August 30, 2016, and says no security update will be released.

D-Link's [SAP10518][sap], still Open and last updated October 7, 2026, covers the R95 at firmware **BE9500_1.00.16**, which is [CVE-2026-93958](https://www.cve.org/CVERecord?id=CVE-2026-93958). That one needs an administrator login. The page links a file named `R95_REVA_FIRMWARE_v1.04.B04_HOTFIX.zip` and says the investigation is not finished. It does not mention the November records, and 1.04B04Beta is the firmware those records call affected. The US support pages for the R15, R18, and R95 name the models and do not list a firmware file that claims to fix these flaws.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-11-30) for any of these CVEs. The records say a proof of concept is public. They do not say the flaws have been exploited. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| DIR-629 end of support | 2016-08-30; time unknown | D-Link SAP10491, updated 2026-02-02. Non-US revision A, 1.03.B01 and earlier. No security update. [SAP10491][eol] |
| R95 notice, a different flaw | 2026-09-21 10:04 GMT; updated 2026-10-07 10:49 GMT | SAP10518, status Open. CVE-2026-93958 on BE9500_1.00.16. Links a 1.04.B04 hotfix and does not name the November flaws. [SAP10518][sap] |
| R15 and DIR-629 records | 2026-11-29 04:30 through 06:45 UTC | CVE-2026-138165, CVE-2026-138199, CVE-2026-138201. [CVE-2026-138165][r15] |
| R95 and Tenda records | 2026-11-29 12:45 through 13:30 UTC | CVE-2026-138225, CVE-2026-138226, CVE-2026-138227, CVE-2026-138274. [CVE-2026-138226][r95] |
| R95, fourth call | 2026-11-30; time/TZ unknown | CVE-2026-138355, `SetTriggerPPPoEValidate`. Same firmware, no fix. [CVE-2026-138355][r95b] |
| R18 records | 2026-11-30 02:30 through 03:45 UTC | CVE-2026-138361, CVE-2026-138362, CVE-2026-138365, CVE-2026-138366. [CVE-2026-138366][r18] |
| **Public announcement** | **2026-11-29 04:30:18 UTC** | First of the set, CVE-2026-138165. The R18 records followed on November 30. |
| **Last updated** | **2026-12-01 (America/New_York)** | CVE-2026-138355, a fourth R95 call. No fixed firmware. |

## Detection

1. Read the model and the firmware on the label and in the administration page. The records name **R95 1.04B04Beta**, **R15 1.0 through 1.22**, **R18 1.20.B01**, **Tenda W12 3.0.0.7**, and **DIR-629 1.03.B01**. A different model is outside this item. A firmware string the records do not name is not proof of either state.
2. The records say the R95, R15, R18, and W12 flaws are reachable from the network with no login. A management page or SOAP service reachable from the internet is the exposure the scores describe. A guest network that can reach the router is still a network path.
3. DIR-629's two flaws need a low-privileged login. D-Link says that model is end of support.
4. The records publish no indicators. A new administrator account, a changed DNS server, or a new port forward is a lead, not proof.

## Remediation

1. No vendor page read for this run names a firmware that fixes these CVEs. Do not install the R95 file linked from SAP10518 for this purpose: that notice is CVE-2026-93958, and its hotfix name is the beta the November records call affected.
2. Take the administration page, remote management, and any SOAP or upload service off the internet. Limit them to a network you trust. That is a containment step, not a fix.
3. Replace a DIR-629. D-Link says it is end of support and that no security update will be released.
4. For an R95, R15, R18, or W12 that is still in service, watch the vendor's support page for that exact model and hardware revision. A file for a different revision is not the fix. Until a fixed build is named, treat the router as unpatched.

## Verification

- The model and firmware match what you wrote down, and remote administration is off.
- A guest client cannot open the administration page.
- Do not send a crafted request to a production router.

## Compromise response

If the administration service was reachable from a network you do not trust while one of these builds was running, preserve the configuration before you reset the device. Look for a changed administrator password, a new DNS server, a new port forward, a VPN you did not turn on, and a firmware file you did not install. Replacing the router, or installing a fixed build once one exists, closes the path the records describe. It does not show whether a command already ran, and it does not undo a setting that was changed. Treat a router that may have been reached as a foothold into the network behind it, and replace passwords and keys that passed through it.

## Sources

- [CVE-2026-138226][r95] — VulDB, published 2026-11-29. R95 1.04B04Beta, `SetSecureDNSSettings`. CVSS 4.0 10.0. No fixed version.
- [CVE-2026-138355][r95b] — VulDB, published 2026-11-30. R95 1.04B04Beta, `SetTriggerPPPoEValidate`, the `Username` argument. Same score. No fixed version.
- [CVE-2026-138225](https://www.cve.org/CVERecord?id=CVE-2026-138225) and [CVE-2026-138227](https://www.cve.org/CVERecord?id=CVE-2026-138227) — the same firmware, `SetQoSHostInfo` and `SetTimeSettings`. Same score.
- [CVE-2026-138165][r15] — VulDB, published 2026-11-29. R15 through 1.22, upload handler. Same score. No fixed version.
- [CVE-2026-138366][r18] — VulDB, published 2026-11-30. R18 1.20.B01, stack overflow. CVE-2026-138361, CVE-2026-138362, and CVE-2026-138365 are the same firmware.
- [CVE-2026-138274][w12] — VulDB, published 2026-11-29. Tenda W12 3.0.0.7, `loginCheck`. Same score. No fixed version.
- [CVE-2026-138201](https://www.cve.org/CVERecord?id=CVE-2026-138201) and [CVE-2026-138199](https://www.cve.org/CVERecord?id=CVE-2026-138199) — DIR-629 1.03.B01, CVSS 4.0 9.4, low-privileged login.
- [D-Link SAP10518][sap] — Open, last updated 2026-10-07. A different R95 flaw, CVE-2026-93958, on BE9500_1.00.16. Links a 1.04.B04 hotfix.
- [D-Link SAP10491][eol] — updated 2026-02-02. DIR-629 is end of support. No security update.
- [CISA KEV JSON][kev] — catalog 2026.11.30, checked 2026-11-30. None of these CVEs is listed.

[r95]: https://www.cve.org/CVERecord?id=CVE-2026-138226
[r95b]: https://www.cve.org/CVERecord?id=CVE-2026-138355
[r15]: https://www.cve.org/CVERecord?id=CVE-2026-138165
[r18]: https://www.cve.org/CVERecord?id=CVE-2026-138366
[w12]: https://www.cve.org/CVERecord?id=CVE-2026-138274
[sap]: https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10518
[eol]: https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10491
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
