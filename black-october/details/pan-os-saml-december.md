# PAN-OS: SAML signature validation

**Last updated:** 2026-12-11 (America/New_York)

[Main PAN-OS summary](../black-october-2026.md#pan-os-saml-signature-validation) · [Main TOC](../black-october-2026.md#table-of-contents)

[CVE-2026-0342](https://www.cve.org/CVERecord?id=CVE-2026-0342) is an improper signature validation flaw in PAN-OS SAML authentication. Palo Alto Networks rates it **High, CVSS 4.0 8.3**, with suggested urgency **Highest** (`CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:N/VA:H/SC:N/SI:N/SA:N/E:A/AU:N/R:U/V:D/RE:M/U:Red`). An unauthenticated user can send a crafted SAML response to cause denial of service or make the firewall send unauthorized requests to internal services. Repeated attempts can reboot the firewall into maintenance mode. The vendor reports exploit attempts against unpatched devices without mitigations, not necessarily successful compromise. [Vendor advisory][advisory]

**CISA KEV:** Listed on 2026-12-10. CISA requires applying vendor mitigations in accordance with BOD 26-04 guidance by **2026-12-24**; its entry marks forensic triage **No** and known ransomware campaign use **Unknown**. This is a federal-agency directive for covered civilian executive-branch agencies; other organizations should use it as an urgent remediation signal. [What KEV means](../black-october-2026.md#what-cisa-kev-means). [KEV feed][kev]

**Tracking status: awaiting-fix.** Several formerly ETA branch builds are now released, but seven PAN-OS branch targets remain scheduled for December 16. Do not defer available upgrades while waiting for a preferred branch build. [Vendor advisory][advisory]

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
  - [Branch-specific fixes](#branch-specific-fixes)
  - [Temporary mitigations](#temporary-mitigations)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Discovery or private report | Unknown | Vendor credits Rotem Bar, Hadrian and OpenAI; no discovery or report date is stated. [Advisory][advisory] |
| Frontier Virtual Patching | 2026-12-05, time/TZ unknown | Vendor says ATP Plus customers on PAN-OS 12.2.4 and later received advance coverage. [Advisory][advisory] |
| Public advisory and fixes | 2026-12-09, time/TZ unknown | Vendor published its advisory and listed fixed builds; release dates for individual builds are not specified. Some builds have a December 16 ETA. [Advisory][advisory] |
| KEV addition | 2026-12-10, time/TZ unknown | CISA added this CVE, with a 2026-12-24 due date for federal civilian executive-branch agencies. [KEV feed][kev] |
| 11.1.6-h43 release | 2026-12-10 | Vendor removed its ETA because the build was released. [Advisory][advisory] |
| Additional formerly ETA builds | 2026-12-11 | Vendor removed ETAs for some 12.1 and 11.1 builds, then for 12.1.4 and 11.2.10; see the branch table. [Advisory][advisory] |
| Remaining planned branch fixes | 2026-12-16, time/TZ unknown | Vendor ETA, not a confirmed release; see the branch table. [Advisory][advisory] |

## Detection

Inventory PA-Series and VM-Series firewalls, virtual and M-Series Panorama appliances, and Prisma Access, including running versions and hotfixes on both HA members. Cloud NGFW is not affected. The vendor says exposure requires at least one SAML authentication profile **configured and active** on an authentication-enabled service or interface; an unused configured profile alone does not meet its stated exposure conditions. Check **Device > Authentication Profile** for type SAML, then trace its assignments to GlobalProtect portals (including Clientless VPN) and gateways, firewall and Panorama management, User-ID Authentication Portal (Captive Portal), and authentication policy rules. Assess reachability from untrusted networks as well as internal sources. [Advisory][advisory]

Compare each running build to the appropriate branch and upgrade path below. Review available system and authentication logs for unexplained reboots, maintenance-mode events, unusual SAML traffic and authentication failures, and network or internal-service logs for unusual requests originating from the firewall. Review Threat Prevention logs for the threat IDs below where enabled. These are investigation leads, not proof that this particular CVE was exploited; the advisory does not provide a specific IOC or exploitation start date. Missing logs or alerts do not establish that a system is clean.

## Remediation

Prioritize affected, reachable systems because the vendor reports attempts. Upgrade to a fixed build appropriate to the installed minor line, using the vendor's supported upgrade procedure and the alternative targets in its [solution table][advisory]. Plan maintenance and HA failover, back up configuration, and ensure the fixed image is running after any required reboot. Rollback to an affected image restores exposure. Older unsupported PAN-OS versions should be upgraded to a supported fixed version, per the vendor.

### Branch-specific fixes

The table reproduces the advisory's minor-line mappings as checked December 11; the listed fixed build or a later suitable release is the vendor's target. **Released** means the advisory no longer marks that build as ETA; except for 11.1.6-h43, it does not give an individual release date. An ETA is **planned, not available**. The advisory also offers the latest fixed build in the same major branch as an alternative for older minor lines, as noted below. Confirm compatibility and upgrade path with the vendor. [Advisory][advisory]

| Product and affected minor line | Fixed target | Advisory status |
|---|---|---|
| PAN-OS 12.2.0–12.2.4 hotfixes before target | 12.2.4-h5 | No ETA stated |
| PAN-OS 12.1.2–12.1.4 hotfixes before target | 12.1.4-h16 | Released (ETA removed 2026-12-11) |
| PAN-OS 12.1.5–12.1.7 hotfixes before target | 12.1.7-h16 | Released (ETA removed 2026-12-11) |
| PAN-OS 12.1.8–12.1.10 hotfixes before target | 12.1.10-h7 | No ETA stated |
| PAN-OS 12.1.11 hotfixes before target | 12.1.11-h1 | No ETA stated |
| PAN-OS 11.2.0–11.2.4 hotfixes before target | 11.2.4-h26 | ETA 2026-12-16 |
| PAN-OS 11.2.5–11.2.7 hotfixes before target | 11.2.7-h26 | No ETA stated |
| PAN-OS 11.2.8–11.2.10 hotfixes before target | 11.2.10-h20 | Released (ETA removed 2026-12-11) |
| PAN-OS 11.2.11–11.2.13 hotfixes before target | 11.2.13-h7 | ETA 2026-12-16 |
| PAN-OS 11.2.15–11.2.16 hotfixes before target | 11.2.16-h4 | No ETA stated |
| PAN-OS 11.1.0–11.1.4 hotfixes before target | 11.1.4-h41 | ETA 2026-12-16 |
| PAN-OS 11.1.5–11.1.6 hotfixes before target | 11.1.6-h43 | Released 2026-12-10 |
| PAN-OS 11.1.7 hotfixes before target | 11.1.7-h15 | ETA 2026-12-16 |
| PAN-OS 11.1.8–11.1.10 hotfixes before target | 11.1.10-h39 | Released (ETA removed 2026-12-11) |
| PAN-OS 11.1.11–11.1.13 hotfixes before target | 11.1.13-h19 | Released (ETA removed 2026-12-11) |
| PAN-OS 11.1.14–11.1.16 hotfixes before target | 11.1.16-h8 | No ETA stated |
| PAN-OS 10.2.0–10.2.7 hotfixes before target | 10.2.7-h42 | ETA 2026-12-16 |
| PAN-OS 10.2.8–10.2.10 hotfixes before target | 10.2.10-h46 | No ETA stated |
| PAN-OS 10.2.11–10.2.13 hotfixes before target | 10.2.13-h30 | ETA 2026-12-16 |
| PAN-OS 10.2.14–10.2.16 hotfixes before target | 10.2.16-h15 | ETA 2026-12-16 |
| PAN-OS 10.2.17–10.2.18 hotfixes before target | 10.2.18-h16 | No ETA stated |
| Prisma Access 12.1.2–12.1.10 hotfixes before target | 12.1.10-h7 | No ETA stated |
| Prisma Access 11.2.0–11.2.7 hotfixes before target | 11.2.7-h26 | No ETA stated |
| Prisma Access 10.2.0–10.2.10 hotfixes before target | 10.2.10-h46 | No ETA stated |

For older minor lines, the vendor also offers **12.1.11-h1**, **11.2.16-h4**, **11.1.16-h8**, or **10.2.18-h16**, respectively, as an alternative in the same major line. The solution table does not explicitly map PAN-OS 12.1.0–12.1.1 or 11.2.14; consult the vendor rather than assuming a specific mapping. The Prisma Access footnote says customers normally have vulnerability profiles attached to Threat Signatures that mitigate this issue; customers needing an update should contact Support or their account team to schedule an on-demand upgrade. Verify the actual protections and running service version rather than assuming default configuration.

### Temporary mitigations

- Replace active SAML profiles with a tested alternative authentication method across **all** affected services: GlobalProtect portals and gateways, firewall and Panorama management, Captive Portal, and authentication policy rules. Follow the [vendor's configuration steps][advisory] and retain tested administrative access; changing only one assignment is insufficient.
- Restrict management and User-ID Authentication Portal access to trusted internal IP addresses. The vendor describes this as **partial risk reduction**, not a complete mitigation for other exposed services or internal attackers.
- With a Threat Prevention subscription, enable Threat IDs **510056, 510059 and 510060**, using Applications and Threats content **9183-10399 or later**. SSL Decryption is required only when those signatures inspect SAML traffic to a management interface, including a management profile on a dataplane interface; it is not required for GlobalProtect portal, gateway or Clientless VPN scenarios. The signatures do **not** protect Captive Portal, so use the workaround or upgrade for that exposure. Apply vulnerability protection to [GlobalProtect interfaces](https://live.paloaltonetworks.com/t5/globalprotect-articles/applying-vulnerability-protection-to-globalprotect-interfaces/ta-p/340184) and inspect management-bound traffic with Threat Prevention as applicable. On PAN-OS 12.2.4 or later, the vendor also recommends enabling [PAN-OS Shield](https://docs.paloaltonetworks.com/ngfw/administration/security-settings/panos-shield).
- Frontier Virtual Patching (ATP Plus) customers on PAN-OS 12.2.4 and later received advance coverage on December 5, according to the vendor; install ATP signatures when available. These protections do not replace updating the software.

## Verification

Check the **running** software and hotfix on each appliance and HA peer against its branch-specific target, not just the downloaded image. Confirm configuration and HA status after the update; test ordinary authorized GlobalProtect, management, captive-portal and policy authentication relevant to the deployment. For interim controls, verify all SAML assignments are removed where intended, trusted-source restrictions, content version, threat profile attachment and SSL decryption coverage. A successful login or absent alert does not prove a fix or rule out compromise. Do not send exploit probes to production.

## Compromise response

Treat suspicious events on exposed affected devices as incident leads. Preserve logs, configuration and support diagnostics before disruptive actions where practical; engage incident response and Palo Alto Networks Support. Investigate reboots and maintenance-mode events, authentication and network records, firewall-originated internal requests, and potentially impacted internal services. Contain affected devices as appropriate and recover from trusted configurations and images; rotate credentials if evidence indicates exposure. Patching does not establish whether prior exploitation occurred.

## Sources

- [Palo Alto Networks advisory CVE-2026-0342][advisory] — severity, exploit attempts, exposure conditions, product status, solution and mitigations; published 2026-12-09, updated 2026-12-11, checked 2026-12-11. Its revision timeline records the 2026-12-10 release of 11.1.6-h43 and the 2026-12-11 ETA removals.
- [CISA KEV JSON feed][kev] — catalog `2026.12.11`, released 2026-12-11T20:18:40.5654Z, checked 2026-12-11. The entry was added 2026-12-10, has a 2026-12-24 due date, and directs covered agencies to apply vendor mitigations in accordance with BOD 26-04 guidance.

[advisory]: https://security.paloaltonetworks.com/CVE-2026-0342
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
