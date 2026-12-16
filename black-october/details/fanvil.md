# Fanvil i16S and V64: public remote command-injection exploits

**Last updated:** 2026-12-16 (America/New_York)

[Main Fanvil summary](../black-october-2026.md#fanvil-i16s-and-v64-public-remote-command-injection-exploits) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

VulDB, the CNA, published two Critical Fanvil command-injection records on 2026-12-14. They concern different models, components, and version sets. Do not use one model's listed versions to judge the other.

**[CVE-2026-151104](https://www.cve.org/CVERecord?id=CVE-2026-151104): VulDB CVSS 4.0 10.0 Critical and CVSS 3.1 10.0 Critical.** The vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:P`. It affects the **Fanvil i16S** Diagnostic Endpoint, in an unknown part of `/customer/bin/I10V`. The CNA record lists **2.12.0 through 2.12.19** as affected. It says remote manipulation can cause OS command injection.

**[CVE-2026-151105](https://www.cve.org/CVERecord?id=CVE-2026-151105): VulDB CVSS 4.0 10.0 Critical and CVSS 3.1 10.0 Critical.** It has the same CVSS 4.0 vector. It affects the **Fanvil V64** XGUI Embedded Web Server, in unknown code. The CNA record lists **2.12.17.0 through 2.12.17.7**, plus **2.12.26.0** and **2.12.26.1**, as affected. It says remote manipulation can cause OS command injection. It does not establish that every V64 version between or after those enumerated versions has the same status.

Both records say a public exploit may be used and link a GitHub proof of concept. This is public exploit availability, not a report of in-the-wild exploitation. Both say Fanvil was contacted early and did not respond. **Neither VulDB CNA record names a fixed version or a vendor workaround.** Treat another model or an unlisted version as unknown rather than fixed.

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16) for either CVE. VulDB reports public exploit availability; it does not report exploitation in the wild. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public CNA record: i16S** | **2026-12-14 10:45:12 UTC** | VulDB published CVE-2026-151104. [CVE record][i16s] |
| **Public CNA record: V64** | **2026-12-14 11:00:16 UTC** | VulDB published CVE-2026-151105. [CVE record][v64] |
| **Last updated** | **2026-12-16 (America/New_York)** | New guide. No fixed version is known from the CNA records. |

## Detection

1. Inventory the model and the full firmware version of every Fanvil device that exposes its Diagnostic Endpoint or XGUI Embedded Web Server. The record's affected status is model-specific: **i16S 2.12.0 through 2.12.19** for CVE-2026-151104; **V64 2.12.17.0 through 2.12.17.7, 2.12.26.0, and 2.12.26.1** for CVE-2026-151105.
2. Identify devices whose management, diagnostic, or web interfaces are reachable from networks that do not need to administer them. The records establish remote attackability but do not identify a port, default listener, authentication configuration, or a safe request that proves exposure. Use the deployed device's configuration and authorized network-policy review; do not send the public exploit or a crafted request.
3. VulDB's CTI links require permissions, and the CNA records publish no usable indicator, log query, or vendor-supported detection tool. Review device administration logs and network logs for unexpected management-interface connections and unexplained configuration changes. A clean review cannot establish that a command did not run.

## Remediation

1. No fixed firmware or vendor workaround is known from either VulDB CNA record. Do not describe an unlisted firmware version as fixed, and do not substitute an i16S firmware conclusion for a V64 one, or vice versa.
2. Until Fanvil provides a model-specific fix, restrict the affected device's management, diagnostic, and web interfaces to the dedicated administrator network and only the hosts that require access. Block internet and untrusted-network access at the network boundary. This reduces exposure; it does not correct the command injection.
3. If the device cannot be isolated to trusted management hosts, remove it from service or replace it with an alternative product until a supported fix is available. This follows VulDB's stated alternative-product suggestion; it is not a Fanvil remediation notice.
4. Preserve logs and configuration before changing an exposed device. Network restriction, replacement, or a future firmware update cannot show whether a public exploit already ran a command.

## Verification

- Confirm the model and full installed firmware version against the separate i16S and V64 lists above.
- Confirm the device's management, diagnostic, and web interfaces are reachable only from approved management hosts, using authorized network-policy and connectivity checks.
- Do not execute the public proof of concept or submit a crafted diagnostic or web request to test the flaw.

## Compromise response

The VulDB records say the exploits are public but do not report a known incident or provide indicators. If an affected device's relevant interface was reachable from an untrusted network, preserve its logs and configuration before reset or replacement. Review administrator access, device configuration, and management-interface connections for activity that cannot be tied to an approved operator. A containment control or future fix prevents a new attack through this path; it does not undo a command that may already have run. Escalate unexplained activity through the organization's incident-response process and replace the device or restore a reviewed configuration when integrity cannot be established.

## Sources

- [CVE-2026-151104][i16s] — VulDB CNA record, published 2026-12-14 10:45:12 UTC. Fanvil i16S Diagnostic Endpoint `/customer/bin/I10V`; affected versions 2.12.0 through 2.12.19; CVSS 4.0 and 3.1 10.0 Critical; public exploit reference; and the statement that Fanvil did not respond. No fixed version is listed.
- [CVE-2026-151105][v64] — VulDB CNA record, published 2026-12-14 11:00:16 UTC. Fanvil V64 XGUI Embedded Web Server; affected versions 2.12.17.0 through 2.12.17.7, 2.12.26.0, and 2.12.26.1; same scores; public exploit reference; and the same vendor non-response statement. No fixed version is listed.
- [VulDB VDB-457251][vdb-i16s] and [VDB-457252][vdb-v64] — VulDB entries for the i16S and V64 records. Each says no countermeasure information is known and identifies its proof of concept as public.
- [i16S proof of concept][exploit-i16s] and [V64 proof of concept][exploit-v64] — GitHub references tagged `exploit` by the respective CNA records. They establish public availability, not in-the-wild use.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, checked 2026-12-16. Neither CVE is listed.

[i16s]: https://www.cve.org/CVERecord?id=CVE-2026-151104
[v64]: https://www.cve.org/CVERecord?id=CVE-2026-151105
[vdb-i16s]: https://vuldb.com/vuln/457251
[vdb-v64]: https://vuldb.com/vuln/457252
[exploit-i16s]: https://github.com/Zimo-666/cves/tree/main/fanvil-i16s/01-websocket-diagnostic-command-injection
[exploit-v64]: https://github.com/Zimo-666/cves/tree/main/fanvil-v64/01-websocket-diagnostic-command-injection
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
