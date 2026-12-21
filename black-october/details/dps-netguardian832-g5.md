# DPS Telecom NetGuardian832-G5: end-of-life device management vulnerabilities

**Last updated:** 2026-12-21 (America/New_York)

[Main NetGuardian832-G5 summary](../black-october-2026.md#dps-telecom-netguardian832-g5-end-of-life-device-management-vulnerabilities) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

CISA's [ICSA-26-351-02][icsa], released 2026-12-17, covers vulnerabilities in DPS Telecom NetGuardian832-G5 versions **v5.0B through v5.6I.0093**. CISA says successful exploitation could give an attacker full control of the device. The affected G5 product is end-of-life: DPS Telecom says it will receive no further updates and that no remediation is planned.

**CVEs:** [CVE-2026-134590](https://www.cve.org/CVERecord?id=CVE-2026-134590), [CVE-2026-134906](https://www.cve.org/CVERecord?id=CVE-2026-134906), [CVE-2026-134911](https://www.cve.org/CVERecord?id=CVE-2026-134911), [CVE-2026-140328](https://www.cve.org/CVERecord?id=CVE-2026-140328), [CVE-2026-140438](https://www.cve.org/CVERecord?id=CVE-2026-140438), [CVE-2026-141678](https://www.cve.org/CVERecord?id=CVE-2026-141678), [CVE-2026-144494](https://www.cve.org/CVERecord?id=CVE-2026-144494), [CVE-2026-144495](https://www.cve.org/CVERecord?id=CVE-2026-144495), [CVE-2026-146742](https://www.cve.org/CVERecord?id=CVE-2026-146742), [CVE-2026-146745](https://www.cve.org/CVERecord?id=CVE-2026-146745), [CVE-2026-147469](https://www.cve.org/CVERecord?id=CVE-2026-147469), and [CVE-2026-149190](https://www.cve.org/CVERecord?id=CVE-2026-149190).

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-21). CISA reports no known public exploitation specifically targeting these vulnerabilities. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Affected vulnerabilities and severity](#affected-vulnerabilities-and-severity)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Public announcement | 2026-12-17; time/TZ unknown | CISA initial publication of ICSA-26-351-02. [CISA][icsa] |
| CISA KEV checked | 2026-12-21 | Catalog 2026.12.18 does not list any CVE tracked here. [KEV feed][kev] |

## Affected vulnerabilities and severity

All twelve CVEs below affect NetGuardian832-G5 **v5.0B–v5.6I.0093**. Scores are CISA's CVSS base scores; v4 and v3 differ for two otherwise qualifying CVEs, so both are retained.

| CVE | CISA CVSS v4 | CISA CVSS v3.1 | CISA-described issue and attack condition |
|---|---|---|---|
| CVE-2026-134590 | 7.0 High | 6.8 Medium | Stack buffer overflows in SSH transport and key exchange; an unauthenticated attacker can send crafted SSH traffic. |
| CVE-2026-134906 | 8.7 High | 7.5 High | Nonunique default administrative and SNMP credentials, plaintext password storage/display, and case-insensitive password comparison can expose credentials or permit unauthorized service access. |
| CVE-2026-134911 | 9.3 Critical | 9.8 Critical | Web administration authorizes the apparent source address instead of a unique authenticated session; another client sharing that apparent address can obtain administrative access. |
| CVE-2026-140328 | 8.8 High | 8.2 High | An unauthenticated attacker can send crafted DCP network data to cause an out-of-bounds write. |
| CVE-2026-140438 | 8.8 High | 8.2 High | DCP messages are not authenticated before critical device operations; an unauthenticated attacker can retrieve the alarm and point map or restart the device. |
| CVE-2026-141678 | 8.7 High | 7.5 High | Administrative credentials can traverse unencrypted HTTP and management services support legacy cryptography; an observer can recover cleartext-management credentials. |
| CVE-2026-144494 | 7.1 High | 6.5 Medium | An authenticated attacker can use management functions to read unintended process memory or cause bounded out-of-bounds writes; disclosed memory can include credentials and key material. |
| CVE-2026-144495 | 8.8 High | 8.2 High | An unauthenticated attacker can submit a crafted HTTP request that corrupts stack memory, restarts the device, or potentially alters program control flow. |
| CVE-2026-146742 | 8.7 High | 7.5 High | Reversible XOR obfuscation of stored configuration data lets an attacker with a configuration file recover credentials and sensitive settings. |
| CVE-2026-146745 | 8.7 High | 7.5 High | A nonunique TLS private key is shared across devices; an attacker with the key can decrypt captured HTTPS communication when RSA key exchange is used. |
| CVE-2026-147469 | 8.7 High | 7.5 High | A hard-coded key protects optional encrypted configuration transfer; an attacker with the key material and a captured transfer can decrypt credentials and configuration data. |
| CVE-2026-149190 | 8.7 High | 8.8 High | An authenticated attacker with firmware-update privileges can install a modified firmware image that persists after restart because authenticity is not cryptographically verified. |

The CISA advisory also includes CVEs whose v4 and v3 base scores are both below the collection's 7.0 admission threshold; they are not tracked in this guide.

## Detection

1. Inventory every NetGuardian832-G5 and record its installed software version using approved device-management procedures. Treat versions from **v5.0B through v5.6I.0093** as affected. CISA does not publish a command, network signature, port list, or other product-specific safe version-query method.
2. Identify every path to the device's web, SSH, DCP, and, where enabled, management interfaces. Record whether those paths are reachable from the internet, business networks, shared-address/proxy environments, or other untrusted networks. Reachability is an exposure condition, not evidence that a vulnerability was exploited.
3. Preserve and review available authorized device, management, authentication, firewall, and network records for unexpected administrative access, configuration transfers, firmware updates, restarts, or management traffic. The advisory does not establish any as a CVE-specific indicator of compromise; missing records or indicators cannot prove a device was not compromised.

Do not send crafted DCP, SSH, or HTTP traffic, attempt an administrative session, retrieve memory, install firmware, or test key or credential exposure against a production device.

## Remediation

1. **There is no vendor update or other planned remediation.** DPS Telecom states that the affected G5 product is end-of-life, will not receive further updates, and has no remediation planned. Do not represent network controls as a patch. [CISA][icsa]
2. Apply CISA's network-exposure controls after appropriate impact analysis and risk assessment: minimize exposure of control-system devices, ensure they are not internet-accessible, and place control-system networks and remote devices behind firewalls isolated from business networks. [CISA][icsa]
3. When remote access is necessary, CISA recommends a more secure method such as a current VPN, while warning that a VPN is only as secure as its connected devices and can itself have vulnerabilities. Limit access to authorized operators and required paths; this reduces exposure but does not repair the device. [CISA][icsa]
4. Plan to retire or replace affected units with a supported product. Maintain the compensating controls until a replacement is installed and the affected device is removed from service; neither segmentation nor access restriction changes vulnerable software or reverses an earlier unauthorized firmware installation.

## Verification

- Confirm the inventory accounts for every NetGuardian832-G5 and identifies all versions from v5.0B through v5.6I.0093 as affected. There is no fixed version to verify.
- After authorized network changes, verify that affected devices are not internet-accessible and that the intended firewall isolation and approved remote-access path operate as designed.
- Confirm replacement or retirement records before considering a device no longer exposed. A successful connectivity-control check, a clean inventory, or the absence of indicators does not establish that prior credential exposure, administration, configuration access, restart, or firmware modification did not occur.

## Compromise response

CISA reports no known public exploitation specifically targeting these vulnerabilities and publishes no CVE-specific indicators. If suspicious activity is observed, follow established control-system safety and incident-response procedures; preserve available device, management, authentication, firewall, and network evidence before making changes where safe to do so. Investigate unexpected administrative access, configuration transfers, firmware updates, restarts, and exposure of credentials or keys as leads in context, not conclusive evidence of a specific CVE. Contain access according to the organization's risk assessment and report suspected malicious activity to CISA for tracking and correlation. [CISA][icsa]

## Sources

- [CISA ICSA-26-351-02][icsa] — initial release 2026-12-17. Affected range, all vulnerability descriptions, CISA CVSS v4/v3.1 scores, end-of-life/no-remediation statement, defensive controls, and statement on known public exploitation.
- [CISA advisory CSAF][csaf] — machine-readable primary advisory with the product range, per-CVE scores, and mitigation status.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, checked 2026-12-21; none of the twelve tracked CVEs is listed.

[icsa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-02
[csaf]: https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-351-02.json
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
