# Barracuda Email Security Gateway: unauthenticated command injection from mail logs

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-151754](https://www.cve.org/CVERecord?id=CVE-2026-151754)** is an unauthenticated command-injection flaw in a Barracuda Email Security Gateway (ESG) mail-log-related web endpoint. **Mandiant**, the CNA, rates it **CVSS 4.0 9.2 Critical** (`CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`). An attacker who can reach the web interface and cause crafted mail metadata to be accepted into a log that the endpoint processes can run commands as the web service. Barracuda says it observed exploitation on a limited number of appliances, including root access, persistence, and log deletion.

The affected range is ESG firmware earlier than **9.4.0.033**. Barracuda's patch is **BNSF-40690** for 9.2.x, 9.3.x, and 9.4.x; firmware 9.1.x and earlier has no patch and must upgrade to **9.4.0.033**. This is separate from November's CVE-2026-116606 and CVE-2026-111560 fixes.

**CISA KEV:** Not listed (catalog 2026.12.16, checked 2026-12-17). Barracuda reports limited observed exploitation outside KEV. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Issue confirmed | 2026-12-11; time/TZ unknown | Barracuda confirmation date reported by Mandiant. [MNDT-2026-0059][mandiant] |
| **Patch and public advisory** | **2026-12-16; time/TZ unknown** | Barracuda published BNSF-40690 guidance; Mandiant published CVE-2026-151754 and identifies 9.4.0.033 as the fixed ESG version. [Barracuda][barracuda] [MNDT-2026-0059][mandiant] |
| Exploitation status | 2026-12-16; time/TZ unknown | Barracuda reports limited exploitation, including root access, persistence, and log deletion. [Barracuda][barracuda] |
| **Last updated** | **2026-12-17 (America/New_York)** | New guide. |

## Detection

1. Inventory every ESG appliance's firmware version and whether **BNSF-40690** is installed. Barracuda says an appliance shows the latest available firmware; multiple upgrades can be necessary when it is several releases behind.
2. Treat ESG firmware earlier than **9.4.0.033** as affected unless Barracuda Support confirms the installed patch state. On 9.2–9.4 trains, check the BNSF-40690 installation specifically; 9.1 and earlier needs an upgrade to 9.4.0.033.
3. Determine whether the ESG web interface is reachable from the internet or other untrusted networks. Barracuda says a trusted-network restriction lowers exposure, but it does not remediate the flaw.
4. Review appliance evidence for unexpected files, unexpected scheduled tasks, and unexplained gaps in logs—the compromise indicators Barracuda names. The vendor does not publish a safe endpoint probe or a signature that proves a missing compromise.

## Remediation

1. Apply **BNSF-40690** immediately on ESG 9.2.x, 9.3.x, or 9.4.x, and move to the latest supported firmware. Appliances with automatic patching enabled should receive the patch automatically; otherwise apply it manually using Barracuda's supported procedure.
2. Upgrade ESG 9.1.x and earlier to **9.4.0.033**; Barracuda says no patch will be released for those versions. Contact Barracuda Support if the appliance requires stepped firmware upgrades.
3. Restrict web-interface access to trusted networks with appropriate network controls. This is exposure reduction only and is particularly important while an update is pending.
4. Do not assume patching cleans an already affected appliance. Barracuda explicitly says the patch prevents further exploitation but does not remove attacker files or configuration changes.

## Verification

- Confirm the appliance reports firmware **9.4.0.033 or later** and, where applicable, reports **BNSF-40690** installed.
- Confirm the web interface is not reachable from an untrusted network under the operator's control; do not submit crafted mail metadata or invoke the log endpoint.
- Confirm normal mail flow and approved administration paths remain functional after updating.

## Compromise response

Barracuda is contacting customers whose appliances show signs of compromise. If an appliance has unexpected files or scheduled tasks, missing log periods, or any reason to suspect compromise, contact Barracuda Support immediately and preserve available logs and configuration evidence. Treat reported root access as a full appliance compromise: investigate persistence and configuration changes, rotate appliance-held administrative credentials and connected-service secrets, and rebuild or recover according to Barracuda's incident guidance. Patching alone does not remove persistence.

## Sources

- [Barracuda advisory][barracuda] — affected ESG firmware, BNSF-40690, 9.1.x upgrade requirement, trusted-network mitigation, limited observed exploitation, compromise indicators, and patch limitation.
- [Mandiant MNDT-2026-0059][mandiant] — CNA disclosure, CVSS 4.0 9.2 vector, mail-log precondition, fixed 9.4.0.033 version, and disclosure timeline.
- [CVE-2026-151754][cve] — Mandiant CNA record, published 2026-12-16; affected before 9.4.0.033 and CVSS 4.0 9.2 Critical.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, checked 2026-12-17; CVE-2026-151754 is not listed.

[barracuda]: https://trust.barracuda.com/security/cve-2026-151754
[mandiant]: https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-151754
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
