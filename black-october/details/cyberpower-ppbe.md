# CyberPower PowerPanel Business Edition: an authenticated profile import runs code on Windows

**Last updated:** 2026-12-14 (America/New_York)

[Main CyberPower PowerPanel Business Edition summary](../black-october-2026.md#cyberpower-powerpanel-business-edition-an-authenticated-profile-import-runs-code-on-windows) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

CISA's [ICSA-26-344-02][cisa] covers two vulnerabilities in **CyberPower Systems PowerPanel Business Edition (PPBE) 4.12.4**. CISA says successful exploitation could let an attacker upload and execute arbitrary code. The vendor fix is **PowerPanel Business 4.13**. CISA reports that no known public exploitation specifically targeting either vulnerability has been reported to it.

- [CVE-2026-120992][cve-upload] is unrestricted upload of a dangerous file type (CWE-434). An **authenticated user** can upload arbitrary files because the application checks only the filename extension against an allowlist, not the file's content or format. CISA rates it CVSS 3.1 **6.8 Medium** (`CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:N/I:H/A:N`) and CVSS 4.0 **8.2 High** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N/VC:N/VI:H/VA:N/SC:N/SI:H/SA:N`).
- [CVE-2026-123004][cve-traversal] is path traversal (CWE-22) in profile import. An **authenticated administrator** can provide a malicious profile whose executable path lies outside the intended command directory; on Windows, CISA says this can produce arbitrary code execution with elevated privileges. CISA rates it CVSS 3.1 **9.1 Critical** (`CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:H/A:H`) and CVSS 4.0 **9.4 Critical** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`).

**CISA KEV:** Neither CVE is listed in the CISA Known Exploited Vulnerabilities catalog version 2026.12.11, released 2026-12-11T20:18:40.5654Z and checked 2026-12-14. CISA's advisory separately says no known public exploitation specifically targeting these vulnerabilities has been reported to CISA. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **CISA advisory and vendor fix** | **2026-12-10; time/TZ unknown** | ICSA-26-344-02 initial publication. CISA identifies PowerPanel Business 4.12.4 as affected and says CyberPower released 4.13 to address both CVEs. [CISA][cisa] |
| CVE records published | 2026-12-11; time/TZ unknown | CISA ICS is the CNA for both records. [CVE-2026-120992][cve-upload] · [CVE-2026-123004][cve-traversal] |
| **Last updated** | **2026-12-14 (America/New_York)** | New item. KEV catalog 2026.12.11 does not list either CVE. |

## Detection

1. Inventory systems running **CyberPower PowerPanel Business Edition** and record their installed version. CISA identifies **4.12.4** as affected; a system that cannot establish its version is unknown, not shown safe.
2. Identify which users can sign in to PPBE, especially administrator accounts that can import profiles. CVE-2026-120992 requires an authenticated user; CVE-2026-123004 requires an authenticated administrator. Restrict this review to read-only inventory and account review; do not import a crafted profile or upload a test payload.
3. Identify every network that can reach the PPBE system and every remote-access path to it. CISA specifically recommends minimizing network exposure, keeping control-system networks and remote devices behind firewalls and isolated from business networks, and using a current VPN when remote access is required.
4. CISA publishes no indicators of compromise, log signatures, file names, endpoints, or detection procedure for these CVEs. Preserve and review the PPBE, Windows, authentication, firewall, and remote-access logs available in your environment for unapproved uploads, profile imports, administrator sign-ins, or process execution. Those are investigation leads, not vendor or CISA signatures.

## Remediation

1. Perform the impact analysis and risk assessment CISA recommends for defensive changes, then update PowerPanel Business to **v4.13**, the vendor fix CISA names for both CVEs. Obtain the installer and product-specific update instructions from CyberPower's [product security advisory][vendor].
2. Until every affected system is updated, do not expose PPBE to the internet. Place the system and associated control-system devices behind firewalls, isolate them from business networks, and allow only the management hosts that need access. These are CISA's recommended exposure reductions; they do not remove either vulnerability from an unpatched product.
3. Limit PPBE accounts to the users who need them and limit profile-import administration to designated administrators. This reduces the stated authentication preconditions but is not a fix.
4. Where remote access is required, use a current VPN as CISA recommends, while recognizing CISA's warning that a VPN is only as secure as its connected devices and must itself be kept current.

## Verification

- Confirm the installed PowerPanel Business version is **4.13** using the product's supported version-reporting method, and retain the update record for each system.
- Confirm that PPBE is not internet reachable and that firewall rules permit only intended management paths. Confirm legitimate monitoring and administration still work from those paths.
- Review the PPBE administrator list and profile-import authority after the update; remove access that is no longer needed.
- Do not test by uploading a disguised file or importing a malicious profile. Version and access-control verification are safer than exercising either vulnerability on a production system.

## Compromise response

CISA reports no known public exploitation specifically targeting these vulnerabilities and publishes no incident indicators. That does not establish that an exposed or affected installation is clean.

- If an unapproved upload, profile import, administrator login, or process execution is found, follow established incident-response procedures. Preserve PPBE, Windows, authentication, firewall, VPN, and remote-access evidence before making changes where practicable.
- Isolate the affected PPBE host and associated control-system network as needed to contain the incident while maintaining safe operations. CISA says organizations observing suspected malicious activity should follow internal procedures and report findings to CISA for tracking and correlation.
- Update to 4.13, then review administrator accounts, profile configurations, uploaded files, scheduled tasks or services, and Windows process activity for changes that cannot be explained. Rotate credentials that may have been accessible to the affected PPBE account or host under the organization's response plan.
- Escalate suspected arbitrary-code execution, especially on Windows, to the organization's incident-response team or qualified responder. An update removes the reported vulnerable paths; it does not establish whether they were previously used.

## Sources

- [CISA ICSA-26-344-02][cisa] — released 2026-12-10. Affected version 4.12.4; vulnerability descriptions, CWEs, CVSS scores and vectors; CyberPower v4.13 vendor fix; CISA defensive practices; and CISA's statement that no known public exploitation specifically targeting these vulnerabilities has been reported.
- CISA ICS CNA records: [CVE-2026-120992][cve-upload] and [CVE-2026-123004][cve-traversal] — published 2026-12-11. They identify 4.13 as unaffected and reproduce the per-CVE affected-version, weakness, prerequisite, and CVSS details.
- [CyberPower product security advisory index][vendor] — CISA's linked vendor advisory location; it lists PSA-051-26001, “Multiple Vulnerabilities in PowerPanel Business (PPB),” last updated 2026-12-10.
- [CISA KEV JSON feed][kev] — catalog version 2026.12.11, released 2026-12-11T20:18:40.5654Z, checked 2026-12-14. Neither CVE is listed.

[cisa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-02
[cve-upload]: https://www.cve.org/CVERecord?id=CVE-2026-120992
[cve-traversal]: https://www.cve.org/CVERecord?id=CVE-2026-123004
[vendor]: https://www.cyberpower.com/content/support/product-security-advisory
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
