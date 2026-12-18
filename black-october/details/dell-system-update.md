# Dell System Update: a remote request runs code before login

**Last updated:** 2026-12-18 (America/New_York)

[Main Dell System Update summary](../black-october-2026.md#dell-system-update-a-remote-request-runs-code-before-login) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Dell rates [DSA-2026-553][dsa] **Critical**. [CVE-2026-128955](https://www.cve.org/CVERecord?id=CVE-2026-128955) is a stack-based buffer overflow in **Dell System Update (DSU) before 2.3.0.2**. Dell rates it **CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and says that an unauthenticated attacker with remote access could execute arbitrary code. The remedied version is **2.3.0.2 or later**.

The CVE.org page was still Reserved by a CNA when checked on 2026-12-18, so Dell's advisory—not the unpublished CVE record—is the source for the description, score, affected range, and remediation. Dell's advisory covers eight additional DSU CVEs in the same update; this guide tracks the headline Critical remote-code-execution issue. Dell's driver page identifies the available package as **DSU 2.3.0.2, A00**, released 2026-11-10.

**CISA KEV:** Not listed (catalog 2026.12.17, checked 2026-12-18). Dell's advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Remediated DSU package released | 2026-11-10; time/TZ unknown | Dell's driver page lists DSU 2.3.0.2, A00 as the latest and recommended version. [Driver page][driver] |
| **Dell advisory** | **2026-12-16; time/TZ unknown** | DSA-2026-553 revision 1.0, the initial release. Dell's article properties also say Last Modified 16 Dec 2026. [Advisory][dsa] |
| CVE record status checked | 2026-12-18; time/TZ unknown | The CVE.org page says the identifier is Reserved by a CNA and supplies no vulnerability data. [CVE record](https://www.cve.org/CVERecord?id=CVE-2026-128955) |
| **Last updated** | **2026-12-18 (America/New_York)** | New guide from Dell's primary advisory, package page, CVE record, and KEV feed. |

## Detection

1. Inventory every server and workstation with Dell System Update installed, including separately managed Windows and Linux instances. Record the **installed and running DSU version**, its package source, and the system's network role. DSU before **2.3.0.2** is affected; a host without DSU is not affected by this DSU vulnerability.
2. Treat the advisory's remote, unauthenticated condition as an exposure question, not proof that every installed instance is reachable. Dell does not identify the network service, port, request format, or a configuration that removes the exposure. Document which networks can reach systems running an affected DSU version; do not send malformed input to discover the path.
3. Dell's download page publishes packages for several supported operating systems, including Windows Server, Red Hat Enterprise Linux, SUSE Linux Enterprise Server, and Ubuntu Server. The advisory defines the affected range by DSU version, not by one of those operating systems. Do not infer that an unlisted operating-system version is unaffected.
4. Dell does not provide a CVE-specific log signature, indicator of compromise, or safe detection query. Preserve DSU, operating-system, endpoint, authentication, and network logs from the time a pre-2.3.0.2 instance was exposed. Missing logs or indicators cannot establish that exploitation did not occur.

## Remediation

1. Upgrade Dell System Update to **version 2.3.0.2 or later** using Dell's [DSU package page][driver] and the supported installation procedure for the operating system. Dell lists 2.3.0.2, A00 as both the latest and recommended release.
2. Ensure the update replaces the version used by the managed host; downloading or staging the package is not remediation. Dell's Windows instructions install the downloaded executable, while its Linux instructions install the Dell Update Package with administrator privileges.
3. Dell's advisory names no workaround or alternative mitigation for CVE-2026-128955. Do not treat an access-control change as proof that an affected build is safe; prioritize the update where remote access to the host cannot be eliminated.
4. The update closes the disclosed vulnerability; it does not establish that arbitrary code did not run before remediation.

## Verification

- Confirm the DSU version reported by the installed application or package manager is **2.3.0.2 or later** on every affected host, rather than relying on a downloaded installer or central deployment status alone.
- Complete ordinary, authorized update-management checks after installation, such as opening DSU and confirming its normal inventory/update workflow still functions. Do not send buffer-overflow payloads or scan for the unspecified remote endpoint.
- Reconcile the asset inventory with update results so that offline, failed, or separately administered systems are not silently excluded.

## Compromise response

Dell does not report exploitation or publish CVE-specific indicators. For a host that ran a vulnerable DSU version while remotely reachable by an untrusted network, preserve relevant evidence before cleanup and investigate unexpected processes, service changes, administrator accounts, scheduled tasks, package installations, and outbound network activity. Scope findings to the privileges and credentials available to the compromised host. Upgrading DSU does not remove a persistence mechanism or reverse a change made through earlier code execution.

## Sources

- [DSA-2026-553][dsa] — Dell primary advisory. Revision 1.0 and Last Modified date: 2026-12-16. Impact Critical; CVE-2026-128955 is CVSS 3.1 9.8, affects DSU before 2.3.0.2, and is remediated in 2.3.0.2 or later.
- [Dell System Update 2.3.0.2, A00][driver] — Dell package page. Release date 2026-11-10, supported-platform information, and Windows/Linux installation instructions.
- [CVE-2026-128955](https://www.cve.org/CVERecord?id=CVE-2026-128955) — Reserved by a CNA when checked 2026-12-18; no published description or score.
- [CISA KEV JSON][kev] — catalog 2026.12.17, checked 2026-12-18. CVE-2026-128955 is not listed.

[dsa]: https://www.dell.com/support/kbdoc/en-us/000543474/dsa-2026-553-security-update-for-dell-system-update-dsu-vulnerabilities
[driver]: https://www.dell.com/support/home/en-us/drivers/DriversDetails?driverid=RDVR3
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
