# FortiManager and FortiAnalyzer: administrative-interface authentication bypass

**Last updated:** 2026-12-11 (America/New_York)

[Main FortiManager and FortiAnalyzer summary](../black-october-2026.md#fortimanager-and-fortianalyzer-administrative-interface-authentication-bypass-cve-2026-147577) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-147577](https://www.cve.org/CVERecord?id=CVE-2026-147577) is an improper-authentication flaw (CWE-287) in the GUI administrative interface of FortiManager and FortiAnalyzer, including their Cloud editions. Fortinet says crafted HTTP or HTTPS requests let an **unauthenticated** attacker execute unauthorized code or commands. It rates the flaw **CVSS 3.1 9.6 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H/E:F/RL:O/RC:C`), reports exploitation in the wild on **FortiManager**, and lists no virtual patch. [Fortinet advisory][fortinet] [CVE record][cve]

**CISA KEV: Listed.** CISA added CVE-2026-147577 on **2026-12-10** with a **2026-12-13** federal civilian-agency due date. The KEV entry says ransomware campaign use is **Unknown** and forensic triage is **required**. Its required action is to apply vendor mitigations under BOD 26-04 and the forensic-triage guidance, follow the applicable cloud-service guidance, or discontinue use if mitigations are unavailable; organizations must evaluate internet exposure. The due date binds U.S. federal civilian agencies and is an urgency signal for others. [CISA KEV JSON][kev]

Fortinet's affected table is specific: **8.0.1 through 8.0.2** must move to **8.0.3 or later**, and **7.6.8** must move to **7.6.9 or later**, for FortiManager, FortiAnalyzer, FortiManager Cloud, and FortiAnalyzer Cloud. The **7.4 and 7.2** branches are listed as not affected for all four products. [Fortinet advisory][fortinet]

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory and exposure](#inventory-and-exposure)
  - [Published IOCs](#published-iocs)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Fortinet advisory and fixes published | 2026-12-09; time/TZ unknown | FG-IR-26-290 initial publication. Fortinet rates it Critical, marks Known Exploited Yes, and says exploitation was observed on FortiManager. [Fortinet advisory][fortinet] |
| CVE record published | 2026-12-09; time/TZ unknown | Fortinet CNA record for CVE-2026-147577. [CVE record][cve] |
| CISA KEV addition | 2026-12-10; time/TZ unknown | Due 2026-12-13. `forensicTriage` is Yes; `knownRansomwareCampaignUse` is Unknown. [CISA KEV JSON][kev] |

## Detection

### Inventory and exposure

1. Identify every FortiManager and FortiAnalyzer appliance, VM, HA member, standby, lab unit, and Cloud edition. Record the exact installed release and every interface with HTTP or HTTPS administrative access enabled.
2. Compare each instance to Fortinet's advisory table:

   | Product | Affected | Fixed |
   |---|---|---|
   | FortiManager 8.0 | 8.0.1 through 8.0.2 | 8.0.3 or later |
   | FortiManager 7.6 | 7.6.8 | 7.6.9 or later |
   | FortiAnalyzer 8.0 | 8.0.1 through 8.0.2 | 8.0.3 or later |
   | FortiAnalyzer 7.6 | 7.6.8 | 7.6.9 or later |
   | FortiManager Cloud 8.0 | 8.0.1 through 8.0.2 | 8.0.3 or later |
   | FortiManager Cloud 7.6 | 7.6.8 | 7.6.9 or later |
   | FortiAnalyzer Cloud 8.0 | 8.0.1 through 8.0.2 | 8.0.3 or later |
   | FortiAnalyzer Cloud 7.6 | 7.6.8 | 7.6.9 or later |

   Fortinet lists the 7.4 and 7.2 branches as **not affected** for each of those four products. It does not state the status of unlisted release branches; do not treat them as cleared without vendor confirmation. [Fortinet advisory][fortinet]

3. Prioritize an affected FortiManager whose GUI is reachable from the internet or an untrusted network. Authentication is not required, and Fortinet's observed exploitation was on FortiManager. Fortinet does not say that FortiAnalyzer has been exploited, but the same vulnerable component and fixes apply.

### Published IOCs

Fortinet published these indicators from exploitation on FortiManager:

- Source IP addresses: `166.88.100.226`, `13.193.195.208`, `96.126.191.254`, and `107.149.105.246`.
- Added file: `/tmp/a_auth_keys.bak`.

On each unit, Fortinet says to check the temporary directory with the following command:

```
diagnose system filesystem list tmp
```

Search management-interface, firewall, proxy, and network-flow data for the four addresses and preserve matching records before changing the device. The published IPs and file are a limited indicator set, not a complete detection method: Fortinet does not publish request paths, payloads, account artifacts, process names, or log signatures. A missing IOC does not establish that an exposed affected device was not compromised. [Fortinet advisory][fortinet]

## Remediation

1. Upgrade all affected FortiManager, FortiAnalyzer, FortiManager Cloud, and FortiAnalyzer Cloud instances from **8.0.1 through 8.0.2** to **8.0.3 or later**, or from **7.6.8** to **7.6.9 or later**. Follow Fortinet's supported upgrade procedure and back up configuration and relevant logs first. Fortinet lists **no virtual patch**. [Fortinet advisory][fortinet]
2. For a vulnerable **FortiManager** that cannot be upgraded immediately, Fortinet says to use local-in policies to whitelist the administrator IP addresses allowed to connect. Its published example restricts HTTPS (port 443). The advisory leaves the value after `set src` blank; configure the authorized administrator source addresses and validate the policy order and lockout risk in the organization's change process:

   ```
   config system local-in-policy
       edit 1
           set action accept
           set dport 443
           set src
       next
       edit 2
           set dport 443
       next
   end
   ```

   This is an interim exposure reduction, not a fix. Fortinet provides this workaround for FortiManager; it does not provide an equivalent local-in-policy instruction for FortiAnalyzer in FG-IR-26-290. [Fortinet advisory][fortinet]
3. Alternatively, Fortinet says to configure **trusted hosts for every administrator** to the allowed source IPs, or disable the HTTP or HTTPS interface. A trusted-host restriction fails open if even one administrator is unrestricted: Fortinet says the unit then accepts administrative access attempts on any interface where administrative access is enabled. [Fortinet advisory][fortinet]
4. Keep management access off the internet where possible and restrict it to the required administrator networks. CISA requires covered agencies to apply the vendor mitigation and perform forensic triage; other organizations should treat those steps as urgent. [CISA KEV JSON][kev]

## Verification

- Confirm every affected unit and HA member reports **8.0.3 or later** on the 8.0 train, or **7.6.9 or later** on the 7.6 train. Confirm the Cloud edition's actual running release, not merely the update request.
- Confirm the administrative HTTP/HTTPS interface is reachable from each authorized management source and no longer reachable from an untrusted test segment. Do not send exploit requests as a test.
- Confirm FortiManager can still manage and push to its managed devices and FortiAnalyzer continues receiving and retaining logs after the upgrade or access-control change.
- Re-run Fortinet's temporary-directory check and preserve the result with the investigation record. A clean result verifies only that the named file is absent when checked; it does not verify that the device was never compromised. [Fortinet advisory][fortinet]

## Compromise response

- Treat an affected device with an internet- or untrusted-network-reachable administrative interface as a potential incident, especially if a published IOC, unexpected management access, new administrator, or unapproved configuration change is present. Isolate or restrict management access without destroying evidence.
- Before upgrading, preserve configuration backups, the temporary-directory listing, relevant system and administrative logs, and management-plane firewall, proxy, and flow records. Escalate under the incident-response plan and follow CISA's forensic-triage requirements where applicable. [CISA KEV JSON][kev]
- Review administrator accounts and trusted-host settings, configuration revisions, API keys, and changes pushed from FortiManager to managed devices during the exposure window. On FortiAnalyzer, review log forwarding, retention, and administrative configuration changes.
- Rotate local administrator credentials, API keys, and credentials or secrets stored for managed devices if compromise is suspected. Review managed-device configurations and credentials that the FortiManager could access. Patching does not remove persistence or reverse configuration and credential changes made before the upgrade.
- Engage Fortinet support for device-specific recovery guidance. If compromise is confirmed or cannot be ruled out, restore a trusted configuration and rebuild or reimage as directed rather than relying on an in-place upgrade alone.

## Sources

- [Fortinet PSIRT FG-IR-26-290][fortinet] — primary source for affected and fixed versions, CVSS 3.1 score/vector, unauthenticated HTTP/HTTPS attack, confirmed FortiManager exploitation, IOCs, no virtual patch, and workarounds. Published 2026-12-09.
- [CISA Known Exploited Vulnerabilities JSON][kev] — primary source for the KEV listing: added 2026-12-10, due 2026-12-13, ransomware use Unknown, and forensic triage Yes.
- [CVE record][cve] — Fortinet CNA record for CWE-287, the CVSS vector, and the affected-product description.

[fortinet]: https://fortiguard.fortinet.com/psirt/FG-IR-26-290
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-147577
