# Acronis Backup plugins: unauthorized information disclosure

**Last updated:** 2026-12-10 (America/New_York)

[Main Acronis Backup summary](../black-october-2026.md#acronis-backup-plugins-unauthorized-information-disclosure) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-87887](https://www.cve.org/CVERecord?id=CVE-2026-87887): High, CVSS 3.0 7.5 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`), per Acronis, the CNA.** Incorrect authorization (CWE-863) allows sensitive information disclosure in the Linux Acronis Backup plugin for cPanel & WHM and extension for Plesk. Acronis reports limited, targeted exploitation against **cPanel & WHM deployments**; its Plesk update says it sees no signs of active exploitation. This does not establish that Plesk is safe from attack.

**CISA KEV:** [CVE-2026-87887](https://www.cve.org/CVERecord?id=CVE-2026-87887) listed — added 2026-12-03, federal due date 2026-12-17. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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

## Detection

- Inventory Linux hosts with the Acronis cPanel & WHM plugin or Plesk extension, including hosted or provider-managed instances. Record the **complete build**, not just the major version, and assess whether the management interface is internet-accessible.
- For cPanel & WHM, the CNA lists builds before **1.9.3.1031** and **1.9.4 through 1.9.4.1022** as affected. Acronis explicitly says 1.9.4 needs a pending fix and recommends a downgrade; do not treat 1.9.4 as fixed merely because it sorts after 1.9.3.1031. For Plesk, builds before **1.8.12.659** are affected. Check uncertain builds with Acronis rather than assuming they are fixed. [CNA record][cve] [Advisory][advisory]
- Acronis recommends checking for unexpected protection-plan changes and unknown pre/post commands in Backup Options. Compare settings with an approved baseline; review available control-panel, backup, administrative and network logs for unexplained access or configuration changes. These are investigative leads, not definitive CVE-specific indicators. [Advisory][advisory]
- The reviewed advisory does not provide a specific exploit signature or an exploitation start date. Missing logs or no suspicious changes do not prove that disclosure or compromise did not occur.

## Remediation

1. **cPanel & WHM 1.9.3:** update to build **1.9.3.1031** (1.9.3 HF4). For **1.9.4**, Acronis says a fixed build is being prepared and recommends downgrading to the fixed **1.9.3.1031** build in the interim. Follow the current [vendor advisory][advisory] for its root-privileged RPM command and any later branch-specific update; plain 1.9.3 without HF4 is not the stated fix. Check compatibility, change controls and rollback implications before downgrading.
2. **Plesk:** update to **1.8.12-659**. If the catalog does not yet offer it, use Acronis's [command-line installation and update instructions](https://www.acronis.com/en/support/documentation/Plesk/installation-update-uninstallation.html). [Advisory][advisory]
3. Prioritize exposed deployments. Restrict management access to trusted networks where operationally possible as defense in depth, not as a vendor-confirmed fix. CISA directs affected organizations to apply vendor mitigations or discontinue use if mitigations are unavailable, with applicable federal BOD 26-04 guidance. Its due date applies to federal civilian agencies; other organizations should use it as an urgency signal. [KEV feed][kev]
4. Patching or downgrading does not undo prior disclosure or unauthorized configuration changes. Preserve evidence and follow the response steps below when compromise is suspected.

## Verification

- Confirm the installed **and running** plugin or extension build through the product interface and package or deployment records. Verify cPanel is on 1.9.3.1031 HF4 or an explicitly vendor-confirmed fixed build for its branch; verify Plesk is on 1.8.12-659 or a vendor-confirmed fixed build. Resolve discrepancies rather than relying on a version label alone.
- Follow vendor instructions for any service restart or reload required by the installation, then confirm the management interface and expected protection plans work. Perform an authorized ordinary backup and test restore to a controlled destination; check that pre/post commands match the approved configuration.
- Check intended management access restrictions from authorized networks. Do not send production exploit probes; functional and version checks do not establish that historical disclosure did not occur.

## Compromise response

- If suspicious activity is found, involve the incident-response team, preserve relevant logs and configuration snapshots, and contain affected access in accordance with the organization's response plan. Avoid running unknown pre/post commands.
- Investigate the exposure period, unexpected plan or command changes, and potentially accessed sensitive information; assess connected systems and backup accounts where evidence warrants. Rotate potentially exposed credentials or keys, remove unauthorized changes and restore trusted configurations after evidence preservation.
- Validate backup integrity and restoration from trusted copies, monitor for recurrence, and assess customer notification and legal obligations. Contact Acronis support for product-specific investigation and recovery guidance. These are precautionary response steps, not a claim that the observed attacks necessarily changed plans or executed commands.

## Sources

- [Acronis SEC-12645][advisory]: affected products, fixed builds, 1.9.4 downgrade guidance, targeted cPanel exploitation and configuration checks.
- [Acronis CNA record][cve]: affected build ranges, publication date and CVSS vector.
- [cPanel 1.9.3 HF4 update][cpanel-update] and [Plesk 1.8.12 update][plesk-update]: security update publication and product-specific exploitation statements.
- [CISA KEV JSON feed][kev]: listing date, federal due date, required action, ransomware and forensic-triage fields.

[advisory]: https://security-advisory.acronis.com/advisories/SEC-12645
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-87887
[cpanel-update]: https://security-advisory.acronis.com/UPD-2611-c372-1368
[plesk-update]: https://security-advisory.acronis.com/UPD-2612-32e5-ab54
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
