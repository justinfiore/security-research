# Siemens SCALANCE LPE9403 and LPE9423: adjacent-network DCP memory corruption

**Last updated:** 2026-12-16 (America/New_York)

[Main Siemens SCALANCE LPE summary](../black-october-2026.md#siemens-scalance-lpe9403-and-lpe9423-adjacent-network-dcp-memory-corruption) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Siemens published [SSA-778413][ssa] V1.0 on 2026-12-08. It covers every version of **SCALANCE LPE9403 (6GK5998-3GS00-2AC2)** and **SCALANCE LPE9423 (6GK5998-3GS10-2AC2)** for both CVEs. Its summary describes devices with firmware **≤ V5.0**; the affected-products table and both Siemens CNA records say **all versions** are affected, so do not use a version newer than V5.0 to clear a device.

**[CVE-2026-101197](https://www.cve.org/CVERecord?id=CVE-2026-101197) is Siemens CVSS 3.1 7.1 High** (`CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:H`) and CVSS 4.0 6.0 Medium (`CVSS:4.0/AV:A/AC:L/AT:P/PR:N/UI:N/VC:N/VI:L/VA:H/SC:N/SI:N/SA:N`). Insufficient input-length validation enables an out-of-bounds write (CWE-787); an unauthenticated attacker with adjacent-network access could corrupt memory and cause a denial of service.

**[CVE-2026-101198](https://www.cve.org/CVERecord?id=CVE-2026-101198) is Siemens CVSS 3.1 6.5 Medium** (`CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`) and CVSS 4.0 6.0 Medium (`CVSS:4.0/AV:A/AC:L/AT:P/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N`). Insufficient input-length validation enables an integer underflow (CWE-191); an unauthenticated attacker with adjacent-network access could cause a denial of service. The CVSS 3.1 severity is lower than CVE-2026-101197 because Siemens records no integrity impact for this CVE.

**CISA KEV:** Not listed (catalog 2026.12.09, checked 2026-12-16) for either CVE. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | Siemens credits Leo Krambs for reporting and coordinated disclosure, but provides no report date. [SSA-778413][ssa] |
| **Public announcement** | **2026-12-08; time/TZ unknown** | SSA-778413 V1.0, which covers both CVEs. [SSA-778413][ssa] |
| Fix status | 2026-12-08; time/TZ unknown | LPE9403: **currently no fix is planned**. LPE9423: **currently no fix is available**. [SSA-778413][ssa] |
| **Last updated** | **2026-12-16 (America/New_York)** | New item. Both models and every version remain affected; use the DCP read-only mitigation. |

## Detection

1. Inventory devices by exact model and order number: **SCALANCE LPE9403 (6GK5998-3GS00-2AC2)** and **SCALANCE LPE9423 (6GK5998-3GS10-2AC2)**. The advisory applies to both CVEs on **all versions** of those two products. A different SCALANCE device is not covered by SSA-778413.
2. Record the installed firmware and the DCP setting for each affected device. Firmware **≤ V5.0** is named in Siemens's summary, but the advisory's affected-products table and the Siemens CNA records say all versions are affected; an unlisted or newer firmware string is not evidence of a fix.
3. Establish whether DCP is in read-only mode using the supported product administration path and retain the configuration evidence. Siemens says DCP is automatically switched to read-only after the first device login, but verify the running state rather than assuming that a login occurred. Missing inventory or configuration evidence means the device's status is unknown, not safe.
4. Map which hosts share the device's adjacent network and which can reach its DCP functionality. The advisory describes an unauthenticated adjacent-network path; an internet-facing management interface is not required for the stated attack condition.

## Remediation

1. Do not look for an update that SSA-778413 does not provide. Siemens distinguishes the dispositions: for **LPE9403**, it says **currently no fix is planned**; for **LPE9423**, it says **currently no fix is available**. Both apply to all versions and both CVEs.
2. Configure DCP in read-only mode with the exact Siemens mitigation: `sudo ipconfig –dcp=ro`, as documented in the [official product manual][manual]. Siemens says this prevents exploitation via the affected DCP functionality. It is a mitigation, not a firmware fix.
3. Siemens says DCP automatically switches to read-only mode after the first device login, consistent with its switch devices. Treat that automatic transition as a condition to verify, not as a substitute for checking the device's current DCP mode.
4. Limit network access to the device and its adjacent management/industrial network to authorized systems. This follows Siemens's general security recommendation and reduces who can reach the vulnerable functionality; it does not change the all-version affected status.

## Verification

- Confirm the exact device model and order number, then confirm its DCP configuration is **read-only** through the supported device administration path. Do not send malformed DCP input to test either vulnerability.
- Preserve the command/configuration record for `sudo ipconfig –dcp=ro` when that is the chosen mitigation, and recheck the effective DCP mode after a configuration change or maintenance event.
- Confirm hosts outside the authorized adjacent management/industrial network cannot reach the device's DCP functionality. Network restrictions reduce exposure but do not establish that the device is fixed.

## Compromise response

SSA-778413 provides no indicators of compromise or incident-response procedure. Treat unexplained device restarts, service loss, or memory-corruption reports on an affected device as an investigation trigger, but not proof of either CVE. Preserve device, management, and adjacent-network logs plus the DCP configuration before changing it; isolate the device from untrusted adjacent hosts while the event is assessed. Restore service from a known-good configuration after reviewing unauthorized configuration changes. Applying the DCP mitigation does not establish whether a denial-of-service attempt already occurred.

## Sources

- [Siemens SSA-778413][ssa] — V1.0, published 2026-12-08. Affected products, all-version scope, distinct no-fix dispositions, CVSS scores/vectors, and DCP read-only mitigation.
- [Siemens product manual][manual] — Siemens's cited documentation for configuring DCP in read-only mode.
- [CVE-2026-101197][cve-101197] and [CVE-2026-101198][cve-101198] — Siemens CNA records, published 2026-12-08; both identify the two products as affected on all versions.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.09, checked 2026-12-16. Neither CVE is listed.

[ssa]: https://cert-portal.siemens.com/productcert/html/ssa-778413.html
[manual]: https://support.industry.siemens.com/cs/document/110004385/simatic-net-network-components-scalance-lpe9403-scalance-lpe9423-v5-0?dti=0&lc=en-WW
[cve-101197]: https://www.cve.org/CVERecord?id=CVE-2026-101197
[cve-101198]: https://www.cve.org/CVERecord?id=CVE-2026-101198
