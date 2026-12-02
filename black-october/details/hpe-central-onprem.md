# HPE Networking: Central On-Premises ships a password that logs in as administrator

**Last updated:** 2026-12-02 (America/New_York)

[Main HPE Networking summary](../black-october-2026.md#hpe-networking-central-on-premises-ships-a-password-that-logs-in-as-administrator) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 HPE published [HPESBNW05189](https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05189en_us&docLocale=en_US), revision 1. HPE rates [CVE-2026-137285](https://www.cve.org/CVERecord?id=CVE-2026-137285) **CVSS 3.1 10.0 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`. A hard-coded credential lets an attacker who has not logged in open an SSH session and take full administrative control of the appliance. HPE is the CNA. The record was published 2026-12-01. NVD has not scored it.

[CVE-2026-137286](https://www.cve.org/CVERecord?id=CVE-2026-137286) is the second 10.0, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:N`: another hard-coded credential, and this one needs no network access to the management interface. [CVE-2026-137289](https://www.cve.org/CVERecord?id=CVE-2026-137289) is 9.8: an API endpoint deserializes a request with no login. [CVE-2026-137287](https://www.cve.org/CVERecord?id=CVE-2026-137287) and [CVE-2026-137288](https://www.cve.org/CVERecord?id=CVE-2026-137288) are 9.9 and need a low-privileged account: the first raises that account, and the second runs a command. The bulletin lists twenty-one CVEs in all, down to a 6.1. The whole set covers **Central On-Premises 2.5.8.12 and below**, and the fix is **2.5.8.13 and above**. HPE says the cloud service is not affected.

HPE says it found these through its own research, and that as of the bulletin it knows of no public discussion or exploit code for the ones it found internally. The bulletin does not say that every one of the twenty-one was found internally.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02) for any of the twenty-one. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement and fix** | **2026-12-01; time/TZ unknown** | HPESBNW05189 rev.1. The page's last-updated stamp is 2026-12-02. [Bulletin][hpe] |
| CVE records | 2026-12-01; time unknown | HPE is the CNA. CVE-2026-137285 is 10.0. |
| **Last updated** | **2026-12-02 (America/New_York)** | New item. |

## Detection

The product is the on-premises appliance, **HPE Networking Central On-Premises**, also called COP. The affected builds are **2.5.8.12 and below**. The bulletin says any other HPE Networking product is not affected, and it does not name the cloud service. A build you cannot read is unknown, not safe. Reading the version changes no state.

## Remediation

1. Upgrade the appliance to **2.5.8.13 or later**. The download is on the HPE Networking Support Portal, and the bulletin says a version past End of Maintenance is presumed affected and gets no fix.
2. Until the upgrade is on, HPE's workaround is to keep the CLI and the web management interface on a dedicated VLAN, or behind a firewall, and to log who uses them. That reduces who can reach the appliance. It does not remove the credential.
3. The upgrade does not show whether the credential was already used. Change the administrative passwords after it.

## Verification

- The appliance reports 2.5.8.13 or later.
- Do not try the hard-coded credential to confirm the flaw.

## Compromise response

The bulletin does not report exploitation. An SSH session that reached the appliance before the upgrade, from an address you do not recognize, needs a review of what that session did. The upgrade does not undo a change that session made.

## Sources

- [HPESBNW05189 rev.1][hpe] — released 2026-12-01, last updated 2026-12-02, version 1. Central On-Premises 2.5.8.12 and below, fixed in 2.5.8.13 and above. Twenty-one CVEs. CVE-2026-137285 and CVE-2026-137286 are 10.0. HPE says it knows of no public exploit code for the internally identified vulnerabilities.
- [CVE-2026-137285](https://www.cve.org/CVERecord?id=CVE-2026-137285) — published 2026-12-01. HPE is the CNA. CVSS 3.1 10.0. Affected from 2.5.8.0 through 2.5.8.12.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. None of the twenty-one is listed.

[hpe]: https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05189en_us&docLocale=en_US
