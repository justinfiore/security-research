# Acronis Backup plugins: information disclosure and cPanel local privilege escalation

**Last updated:** 2026-12-19 (America/New_York)

[Main Acronis Backup summary](../black-october-2026.md#acronis-backup-plugins-unauthorized-information-disclosure) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-87887](https://www.cve.org/CVERecord?id=CVE-2026-87887): High, CVSS 3.0 7.5 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`), per Acronis, the CNA.** Incorrect authorization (CWE-863) allows sensitive information disclosure in the Linux Acronis Backup plugin for cPanel & WHM and extension for Plesk. Acronis reports limited, targeted exploitation against **cPanel & WHM deployments**; its Plesk update says it sees no signs of active exploitation. This does not establish that Plesk is safe from attack.

**New cPanel flaws: [CVE-2026-152070][cve-152070] and [CVE-2026-152079][cve-152079] are High, CVSS 3.0 8.8 (`AV:L/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`).** They affect the Linux Acronis Backup plugin for cPanel & WHM before build **1.9.3.1039**. CVE-2026-152070 is improper authorization in system-log collection (CWE-863); CVE-2026-152079 is OS command injection (CWE-78). Acronis says exploitation of both was detected in limited, targeted attacks against cPanel deployments. [HF5 update][hf5-update] [CNA records][cve-152070]

**Assessment note:** The Acronis CNA containers describe the flaws but do not make an exploitation claim. CISA added both CVEs to KEV on 2026-12-18, and Acronis independently reports detected exploitation in the HF5 update. [CNA records][cve-152070] [HF5 update][hf5-update] [KEV feed][kev]

**CISA KEV:** [CVE-2026-87887](https://www.cve.org/CVERecord?id=CVE-2026-87887) listed — added 2026-12-03, federal due date 2026-12-17; [CVE-2026-152070][cve-152070] and [CVE-2026-152079][cve-152079] listed — added 2026-12-18, federal due date 2027-01-01. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery | Unknown | No date established in the reviewed primary sources. |
| Exploitation | Start unknown | Acronis reports limited targeted attacks against cPanel & WHM; its Plesk update reports no signs of active exploitation. [Advisory][advisory] [Plesk update][plesk-update] |
| Advisory and CNA record published | 2026-12-03, time/TZ unknown | Acronis disclosed the issue and affected builds. [Advisory][advisory] [CNA record][cve] |
| Security updates published | 2026-12-03, time/TZ unknown | Acronis published cPanel 1.9.3 HF4 and Plesk 1.8.12 updates; the advisory identifies fixed builds 1.9.3.1031 and 1.8.12-659 respectively. A fixed cPanel 1.9.4 build was still being prepared. [cPanel update][cpanel-update] [Plesk update][plesk-update] [Advisory][advisory] |
| CISA KEV addition | 2026-12-03, time/TZ unknown | Due 2026-12-17; ransomware campaign use unknown, forensic triage flag No. [KEV feed][kev] |
| cPanel 1.9.3 HF5 published | 2026-12-15, time/TZ unknown | Acronis published fixed build 1.9.3.1039, which fixes five High and one Medium issues. [HF5 update][hf5-update] |
| New advisories and CNA records published | 2026-12-17, time/TZ unknown | Acronis published SEC-12765 and SEC-12778; the Acronis CNA records identify CVE-2026-152070 and CVE-2026-152079. [SEC-12765][sec-12765] [SEC-12778][sec-12778] [CNA records][cve-152070] |
| Exploitation of new cPanel flaws reported | Start unknown; reported 2026-12-17 | Acronis reports detected, limited targeted attacks against cPanel & WHM deployments involving SEC-12765 and SEC-12778. [HF5 update][hf5-update] |
| CISA KEV additions | 2026-12-18, time/TZ unknown | CISA added CVE-2026-152070 and CVE-2026-152079. Both have a federal due date of 2027-01-01; the feed records known ransomware campaign use as Unknown and forensic triage as No. [KEV feed][kev] |

## Detection

- Inventory Linux hosts with the Acronis cPanel & WHM plugin or Plesk extension, including hosted or provider-managed instances. Record the **complete build**, not just the major version, and assess whether the management interface is internet-accessible.
- For CVE-2026-87887, the CNA lists cPanel builds before **1.9.3.1031** and **1.9.4 through 1.9.4.1022** as affected. For Plesk, builds before **1.8.12.659** are affected. [CNA record][cve] [Advisory][advisory]
- For CVE-2026-152070 and CVE-2026-152079, the Acronis CNA records list the Linux cPanel plugin before **1.9.3.1039** as affected. Build 1.9.3.1031 HF4 fixed the earlier disclosure issue but is not the stated fix for these local privilege-escalation flaws. Acronis says a fixed 1.9.4 build is still being prepared and directs 1.9.4 users to downgrade to the HF5-fixed 1.9.3 build; do not assume 1.9.4 is protected. [CNA records][cve-152070] [HF5 update][hf5-update]
- Acronis recommends checking for unexpected protection-plan changes and unknown pre/post commands in Backup Options. Compare settings with an approved baseline; review available control-panel, backup, administrative and network logs for unexplained access or configuration changes. These are investigative leads, not definitive CVE-specific indicators. [Advisory][advisory]
- The reviewed advisory does not provide a specific exploit signature or an exploitation start date. Missing logs or no suspicious changes do not prove that disclosure or compromise did not occur.

## Remediation

1. **cPanel & WHM 1.9.3:** update to build **1.9.3.1039** (1.9.3 HF5). It is the vendor's stated fixed build for CVE-2026-152070 and CVE-2026-152079; 1.9.3.1031 HF4 alone is not the stated fix for the new cPanel flaws. For **1.9.4**, Acronis says a fixed build is being prepared and recommends downgrading to the HF5-fixed **1.9.3.1039** build in the interim. Follow the current [HF5 update][hf5-update] for its root-privileged RPM command and any later branch-specific update. Check compatibility, change controls and rollback implications before downgrading.
2. **Plesk:** update to **1.8.12-659**. If the catalog does not yet offer it, use Acronis's [command-line installation and update instructions](https://www.acronis.com/en/support/documentation/Plesk/installation-update-uninstallation.html). [Advisory][advisory]
3. Prioritize cPanel remediation because Acronis reports detected exploitation of the two new local flaws. Restrict management and local shell access to trusted administrators where operationally possible as defense in depth, not as a vendor-confirmed fix. CISA added both new CVEs to KEV with a federal due date of 2027-01-01 and directs affected organizations to apply vendor mitigations or discontinue use if mitigations are unavailable, with applicable federal BOD 26-04 guidance. The due date applies to federal civilian agencies; other organizations should use it as an urgency signal. [HF5 update][hf5-update] [KEV feed][kev]
4. Patching or downgrading does not undo prior disclosure, local privilege escalation or unauthorized configuration changes. Preserve evidence and follow the response steps below when compromise is suspected.

## Verification

- Confirm the installed **and running** plugin or extension build through the product interface and package or deployment records. Verify cPanel is on 1.9.3.1039 HF5 or an explicitly vendor-confirmed fixed build for its branch; verify Plesk is on 1.8.12-659 or a vendor-confirmed fixed build. Resolve discrepancies rather than relying on a version label alone.
- Follow vendor instructions for any service restart or reload required by the installation, then confirm the management interface and expected protection plans work. Perform an authorized ordinary backup and test restore to a controlled destination; check that pre/post commands match the approved configuration.
- Check intended management access restrictions from authorized networks. Do not send production exploit probes; functional and version checks do not establish that historical disclosure did not occur.

## Compromise response

- If suspicious activity is found, involve the incident-response team, preserve relevant logs and configuration snapshots, and contain affected access in accordance with the organization's response plan. Avoid running unknown pre/post commands.
- Investigate the exposure period, unexpected plan or command changes, and potentially accessed sensitive information; assess connected systems and backup accounts where evidence warrants. For suspected compromise, Acronis specifically directs administrators to delete the existing local API client and create and register a replacement client with a new ID and secret. [HF5 update][hf5-update]
- Validate backup integrity and restoration from trusted copies, monitor for recurrence, and assess customer notification and legal obligations. Contact Acronis support for product-specific investigation and recovery guidance. These are precautionary response steps, not a claim that the observed attacks necessarily changed plans or executed commands.

## Sources

- [Acronis SEC-12645][advisory]: affected products, fixed builds, 1.9.4 downgrade guidance, targeted cPanel exploitation and configuration checks.
- [Acronis CNA record][cve]: affected build ranges, publication date and CVSS vector.
- [Acronis SEC-12765][sec-12765] and [SEC-12778][sec-12778]: new cPanel local privilege-escalation flaws, affected build, CVSS and CWEs.
- [Acronis cPanel 1.9.3 HF5 update][hf5-update]: fixed build, 1.9.4 downgrade guidance, detected targeted exploitation and post-update compromise actions.
- [Acronis CNA records for CVE-2026-152070][cve-152070] and [CVE-2026-152079][cve-152079]: publication date, affected product/build, CWE and CVSS vector.
- [cPanel 1.9.3 HF4 update][cpanel-update] and [Plesk 1.8.12 update][plesk-update]: security update publication and product-specific exploitation statements.
- [CISA KEV JSON feed][kev]: listing dates, federal due dates, required action, ransomware and forensic-triage fields.

[advisory]: https://security-advisory.acronis.com/advisories/SEC-12645
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-87887
[sec-12765]: https://security-advisory.acronis.com/advisories/SEC-12765
[sec-12778]: https://security-advisory.acronis.com/advisories/SEC-12778
[hf5-update]: https://security-advisory.acronis.com/UPD-2612-a721-d5bc
[cve-152070]: https://www.cve.org/CVERecord?id=CVE-2026-152070
[cve-152079]: https://www.cve.org/CVERecord?id=CVE-2026-152079
[cpanel-update]: https://security-advisory.acronis.com/UPD-2611-c372-1368
[plesk-update]: https://security-advisory.acronis.com/UPD-2612-32e5-ab54
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
