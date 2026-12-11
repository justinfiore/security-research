# Mirth Connect: a new install keeps the default administrator

**Last updated:** 2026-12-11 (America/New_York)

[Main Mirth Connect summary](../black-october-2026.md#mirth-connect-a-new-install-keeps-the-default-administrator) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 CISA published [ICSMA-26-335-01](https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-01). CISA ICS-CERT, the CNA, rates [CVE-2026-128050](https://www.cve.org/CVERecord?id=CVE-2026-128050) **CVSS 3.1 9.8 Critical** and **CVSS 4.0 9.3 Critical**. The 3.1 vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. The 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`. The record was published 2026-12-01 at 19:59 UTC. NVD has not scored it.

A new install of Mirth Connect, BridgeLink, or Open Integration Engine keeps the default administrator password. When that password is unchanged, the API port is reachable, and, for Mirth Connect only, the Role Based Access Control extension is not limiting API privileges, a caller logs in with the default credentials and creates channels that run scripts on the machine. The record covers **Mirth Connect below 4.7.0**, **BridgeLink below 26.3.1**, and **Open Integration Engine through 4.6.0**. Nextgen Healthcare says 4.7.0 disables channel scripts server-wide until an administrator sets a configuration variable. BridgeLink is addressed in **26.3.1**. Open Integration Engine recommends **4.6.1**. Jeroen van der Ham-de Vos and Gus Verbeek reported it. CISA says no known public exploitation targeting these vulnerabilities has been reported to it.

The same advisory covers two more. [CVE-2026-128061](https://www.cve.org/CVERecord?id=CVE-2026-128061) is CVSS 3.1 **6.4 Medium** and CVSS 4.0 **7.1 High**: keystore credentials left unset stay at their defaults, and for Mirth Connect that applies only to the official Docker image. The record names Mirth Connect through **4.7.1** and BridgeLink below **26.3.1**. [CVE-2026-128062](https://www.cve.org/CVERecord?id=CVE-2026-128062) is CVSS 3.1 **6.5 Medium** and CVSS 4.0 **6.9 Medium**: a default install sets no minimum password length or character requirements. It names the same two plus Open Integration Engine through **4.6.0**. The advisory's wording of the Mirth Connect fix for those two points back at 4.7.0, while the records say through 4.7.1 is affected.

BridgeLink **26.12.0** enables `password.restrictgracesessions=true` by default for new installs and container upgrades. On BridgeLink **26.9.0 or later**, set the property and verify it after an upgrade. It restricts a user whose password violates the password rules—including the default `admin` password—to changing that password; other requests are refused until then.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01) for any of the three. CISA says no known public exploitation targeting them has been reported to it. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-12-01; time/TZ unknown** | ICSMA-26-335-01. CVE-2026-128050 is 9.8 and 9.3. [Advisory][cisa] |
| CVE records | 2026-12-01 19:59 UTC | CISA ICS-CERT is the CNA. |
| **Last updated** | **2026-12-11 (America/New_York)** | Added BridgeLink 26.12.0 password-grace-session guidance. |

## Detection

Read the product and the version from the administration page. Mirth Connect below **4.7.0** is inside CVE-2026-128050. BridgeLink below **26.3.1** and Open Integration Engine through **4.6.0** are inside it too. An instance whose administrator password was changed at install, whose API port is not reachable, or whose Role Based Access Control extension limits the API, is outside the conditions the record states for the script path. Reading the version changes no state. A version you cannot read is unknown, not safe.

CVE-2026-128061 and CVE-2026-128062 reach further: the records name Mirth Connect through **4.7.1**, although the advisory says 4.7.0 addressed the vulnerabilities.

For BridgeLink 26.9.0 or later, inspect `mirth.properties` after an upgrade. A new 26.12.0 install or container upgrade enables `password.restrictgracesessions` by default; do not assume an installer upgrade did so.

## Remediation

1. Update Mirth Connect to **4.7.0 or later**. In 4.7.0 channel scripts are off server-wide until an administrator sets the configuration variable. Change the administrator password if it is still the default.
2. Update BridgeLink to **26.3.1 or later**, and Open Integration Engine to **4.6.1 or later**.
3. On BridgeLink **26.9.0 or later**, set `password.restrictgracesessions=true` in `mirth.properties` and restart BridgeLink. Verify the setting after every upgrade. BridgeLink 26.12.0 applies it by default only to new installs and container upgrades; verify installer upgrades explicitly. Ensure automation and service-account passwords meet the password rules before enabling it.
4. For the keystore and password-policy flaws, the records still name Mirth Connect through 4.7.1, while the advisory says 4.7.0 addressed them. Set the keystore credentials explicitly, and set minimum password requirements in the Install Wizard or in `mirth.properties`. The advisory says editing `mirth.properties` covers the password requirements when you cannot update BridgeLink or Open Integration Engine.
5. The update does not remove a channel or a script that was already created.

## Verification

- Mirth Connect reports 4.7.0 or later, and the administrator password is not the default.
- BridgeLink reports 26.3.1 or later, and Open Integration Engine reports 4.6.1 or later.
- On BridgeLink 26.9.0 or later, confirm `mirth.properties` contains `password.restrictgracesessions=true` after the upgrade. Do not rely on the 26.12.0 default unless this was a new install or a container upgrade.
- Do not log in with the default credentials to test it.

## Compromise response

CISA says no known public exploitation targeting these vulnerabilities has been reported to it. Updating does not remove a channel an attacker already created. Review channels and scripts the owner did not add, and change the administrator password and the keystore credentials.

## Sources

- [ICSMA-26-335-01][cisa] — released 2026-12-01. Mirth Connect, BridgeLink, and Open Integration Engine. CVE-2026-128050 is CVSS 3.1 9.8 and CVSS 4.0 9.3. CISA says no known public exploitation targeting these vulnerabilities has been reported to it.
- [CVE-2026-128050](https://www.cve.org/CVERecord?id=CVE-2026-128050) — published 2026-12-01T19:59:21Z. CISA ICS-CERT is the CNA. Mirth Connect below 4.7.0, BridgeLink below 26.3.1, Open Integration Engine through 4.6.0. Credit Jeroen van der Ham-de Vos and Gus Verbeek.
- [CVE-2026-128061](https://www.cve.org/CVERecord?id=CVE-2026-128061) — CVSS 3.1 6.4 Medium, CVSS 4.0 7.1 High. Keystore defaults. Mirth Connect through 4.7.1, and only the official Docker image. BridgeLink below 26.3.1.
- [CVE-2026-128062](https://www.cve.org/CVERecord?id=CVE-2026-128062) — CVSS 3.1 6.5 Medium, CVSS 4.0 6.9 Medium. No password requirements. Mirth Connect through 4.7.1, BridgeLink below 26.3.1, Open Integration Engine through 4.6.0.
- [BridgeLink security](https://www.bridgelink.net/security) — 26.9.0 introduced `password.restrictgracesessions`; 26.12.0 enables it by default for new installs and container upgrades. Recommends setting it and checking it after an installer upgrade.
- [BridgeLink documentation](https://www.bridgelink.net/docs) — BridgeLink quick-start guides and release notes.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. None of the three is listed.

[cisa]: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-01
