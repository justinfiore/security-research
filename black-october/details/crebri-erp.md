# Crebri ERP: password-reset tokens allow unauthenticated account takeover

**Last updated:** 2026-12-21 (America/New_York)

[Main Crebri ERP summary](../black-october-2026.md#crebri-erp-password-reset-tokens-allow-unauthenticated-account-takeover) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

CISA's [ICSA-26-351-01][icsa] and [CSAF][csaf] say that **all versions** of Crebri Technologies ERP (`vers:all/*`) are affected by [CVE-2026-147536](https://www.cve.org/CVERecord?id=CVE-2026-147536). An unauthenticated network attacker can obtain any user's password-reset token, reset that user's password, and take over the account. CISA rates it **CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and **CVSS 4.0 9.3 Critical** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`). CISA classifies the weakness as CWE-640, Weak Password Recovery Mechanism for Forgotten Password.

CVE.org currently displays this ID as **Reserved**: the assigning CNA has reserved it and will update the record when details are available. That publication state does not invalidate CISA's public advisory or its CSAF assessment.

**CISA KEV:** [CVE-2026-147536](https://www.cve.org/CVERecord?id=CVE-2026-147536) Not listed (catalog 2026.12.18, checked 2026-12-21). CISA says no known public exploitation specifically targeting this vulnerability had been reported to CISA at the time of its advisory. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private report | Unknown | CISA credits Abdullah Alannaz for reporting the vulnerability, but does not publish a report date. [ICSA][icsa] |
| **Public announcement** | **2026-12-17 06:00 UTC** | CISA initially released ICSA-26-351-01 and its CSAF version 1. [CSAF][csaf] |
| Patch availability | No fix planned as of 2026-12-17 | CISA says Crebri Technologies did not respond to requests to work with CISA on mitigation. [ICSA][icsa] |
| CVE record state checked | 2026-12-21; time/TZ unknown | CVE.org displays the ID as Reserved by a CNA; it says the record will be updated when details are available. [CVE.org][cve] |

## Detection

1. Inventory every Crebri Technologies ERP deployment, including instances managed by a service provider, and record its network address, owner, authentication provider, administrative accounts, and every password-reset or remote-access path. The advisory marks `vers:all/*` as affected, so no installed version can be cleared by version alone.
2. Determine whether an untrusted network can reach the ERP web application or a password-recovery endpoint. Inspect internet-facing firewall, reverse-proxy, VPN, load-balancer, and DNS records as well as direct paths from business and control-system networks. A reachable path establishes exposure, not compromise.
3. Review available ERP, identity-provider, reverse-proxy, and authentication logs for password-reset requests, reset-token access or use, password changes, account recovery, new sessions, privilege changes, and administrative activity that cannot be explained. Preserve the relevant time range before resetting or rotating accounts.
4. CISA publishes no exploit indicator, reset-token signature, or safe product-side test. Missing logs or no matching events cannot show that a reset token was not accessed or an account was not taken over. Do not request another user's reset token or attempt a password reset to test applicability.

## Remediation

1. **There is no vendor fix planned in the CISA advisory.** Escalate through Crebri Technologies customer support with the CISA advisory number, deployment version, exposure details, and a request for a supported mitigation, corrected release, and security-contact response. Retain the support case and re-evaluate any response before deploying it; CISA says the vendor had not responded to its mitigation requests as of the advisory.
2. Apply CISA's exposure containment: remove ERP and associated control-system devices or systems from direct internet access, and minimize their network exposure. Do not treat a reverse proxy, a hidden URL, or a private address with an unrestricted inbound path as equivalent to isolation.
3. Place control-system networks and remote devices behind firewalls and isolate them from business networks. Allow only the documented ERP flows from approved sources, and monitor or log allowed access. Plan and test the change with OT, ERP, and safety owners so segmentation does not disrupt an operational process.
4. Where remote access is necessary, use a current, securely managed VPN or another controlled remote-access method, restricted to authorized users and devices. CISA cautions that a VPN must be kept current and is only as secure as the connected devices; it is containment, not a repair for the password-reset defect.
5. Perform impact analysis and risk assessment before changing network paths, then maintain a replacement or migration plan if the vendor cannot provide a supported correction. These measures reduce exposure but do not make an affected ERP version fixed.

## Verification

- Confirm externally, through authorized firewall, proxy, and asset-inventory review, that no direct public path reaches ERP password-recovery or management functions.
- Confirm firewall and segmentation rules permit only approved remote-access and required business/control-system flows; verify normal business and operational workflows with their owners after the change.
- Confirm that the vendor-support case has an owner, an explicit request for a supported mitigation or fix, and a documented response status. A support ticket, VPN, or segmentation control does not establish that the flaw is corrected.
- Do not test by retrieving a reset token, resetting an account, or attempting account takeover.

## Compromise response

If ERP was reachable by an untrusted network, or log review identifies an unexplained reset, account change, or session, treat it as a potential identity compromise while preserving evidence and coordinating with ERP and OT owners.

- Preserve relevant ERP, identity-provider, proxy, VPN, firewall, and endpoint logs before retention expires; record account, source, time, and affected process information without placing reset tokens or passwords in tickets or reports.
- Revoke active sessions and reset passwords for accounts with suspicious recovery activity, beginning with administrators and accounts that can affect business or control operations. Review MFA, recovery contacts, API keys, role assignments, and newly created accounts for unauthorized changes.
- Review high-impact actions made by affected accounts and connected systems, then restore only validated configurations through normal change-control and safety procedures. Password changes do not undo data, configuration, or process changes made during an account takeover.
- Keep the affected system contained from untrusted networks, engage Crebri support, and follow organizational incident-reporting procedures. CISA asks organizations observing suspected malicious activity to follow internal procedures and report findings to CISA for tracking and correlation.

## Sources

- [CISA ICSA-26-351-01][icsa] — released 2026-12-17. Affected all ERP versions, impact, no-fix-planned status, vendor nonresponse, containment guidance, and CISA's statement that no known public exploitation specifically targeting the vulnerability had been reported to it.
- [CISA CSAF for ICSA-26-351-01][csaf] — advisory version 1, released 2026-12-17 06:00 UTC. Product range `vers:all/*`, CWE-640, CVSS 3.1 vector and score, remediation status, and CISA's recommended practices.
- [CVE.org record][cve] — checked 2026-12-21; the ID is reserved by a CNA and CVE.org says it will be updated when details are available.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, checked 2026-12-21. CVE-2026-147536 is not listed.

[icsa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-01
[csaf]: https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-351-01.json
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-147536
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
