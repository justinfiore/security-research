# Citrix NetScaler: December ADC, Gateway, and SVM vulnerabilities

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Citrix bulletin **CTX697390** rates this twelve-CVE release **Critical**. The four Critical CVEs are [CVE-2026-141110](https://www.cve.org/CVERecord?id=CVE-2026-141110) (CVSS 4.0 9.4) and [CVE-2026-141111](https://www.cve.org/CVERecord?id=CVE-2026-141111), [CVE-2026-141112](https://www.cve.org/CVERecord?id=CVE-2026-141112), and [CVE-2026-141113](https://www.cve.org/CVERecord?id=CVE-2026-141113) (each 9.3). The remaining eight CVEs are [CVE-2026-141114](https://www.cve.org/CVERecord?id=CVE-2026-141114) (7.7), [CVE-2026-141115](https://www.cve.org/CVERecord?id=CVE-2026-141115) (8.7), [CVE-2026-141116](https://www.cve.org/CVERecord?id=CVE-2026-141116) (8.7), [CVE-2026-141117](https://www.cve.org/CVERecord?id=CVE-2026-141117) (8.7), [CVE-2026-141118](https://www.cve.org/CVERecord?id=CVE-2026-141118) (8.7), [CVE-2026-141119](https://www.cve.org/CVERecord?id=CVE-2026-141119) (8.3), [CVE-2026-141120](https://www.cve.org/CVERecord?id=CVE-2026-141120) (8.8), and [CVE-2026-141121](https://www.cve.org/CVERecord?id=CVE-2026-141121) (8.7), all High. The issues can bypass SVM authentication, cause denial of service, disclose information, escalate management-plane privilege, or potentially execute code, but each has the vendor-stated configuration or access precondition below. [Citrix bulletin][ctx]

Separately, GTIG and Mandiant report that PLUME CASTLE installed the FLASHHILL bootkit after compromising perimeter NetScaler appliances through a **suspected, unspecified NetScaler vulnerability**. FLASHHILL persists through reboots, configuration resets, and firmware upgrades; GTIG says SMOKEHILL restores the altered bootloader during an upgrade. This is not evidence that any CVE in CTX697390 was the initial-access vector. Citrix's updated compromise guidance specifically directs customers whose IoC v7 scan reports FLASHHILL/SMOKEHILL to open a support case. [GTIG/Mandiant][gtig] [Citrix compromise response][citrix-response]

On 2026-12-15, Defused Cyber reported that it observed one actor, which it assessed as a possible AI penetration-testing agent, use a public proof of concept for **CVE-2026-141110** from three rotating IP addresses. It reported subsequent reconnaissance, configuration collection, egress tests, shell setup, and other changes over about six hours. The researcher did not name a victim; this is not a Citrix confirmation or evidence that every CTX697390 CVE is exploited. [Defused Cyber][defused]

**CISA KEV:** Not listed (catalog 2026.12.16, checked 2026-12-17): CVE-2026-141110 through CVE-2026-141121. Citrix does not report exploitation in CTX697390; Defused Cyber has separately reported the limited activity above. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory and affected versions](#inventory-and-affected-versions)
  - [Applicability by CVE](#applicability-by-cve)
  - [Suspected compromise: FLASHHILL](#suspected-compromise-flashhill)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Citrix CTX697390 published with fixed builds | 2026-12-10; time/TZ not established | Initial publication of the Critical bulletin covering twelve NetScaler ADC, Gateway, and SVM CVEs. [Citrix bulletin][ctx] |
| CVE records published | 2026-12-10; time/TZ not established | NetScaler CNA records describe individual vulnerabilities and reference CTX697390. [CVE records][cve] |
| GTIG/Mandiant FLASHHILL report and Citrix response update | 2026-12-10; time/TZ not established | GTIG/Mandiant published campaign findings; Citrix's compromise guidance now names IoC v7 results for FLASHHILL/SMOKEHILL. Neither source identifies an initial-access CVE. [GTIG/Mandiant][gtig] [Citrix compromise response][citrix-response] |
| Defused Cyber observation | 2026-12-15 10:20 EST | The researcher reported public-CVE-2026-141110 proof-of-concept activity but did not name a victim; Citrix has not confirmed exploitation. [Defused Cyber][defused] |
| KEV check | 2026-12-11 | No CVE in this bulletin is in CISA's catalog version 2026.12.10. [KEV][kev] |

## Detection

### Inventory and affected versions

1. Inventory every **customer-managed** NetScaler ADC, NetScaler Gateway, and NetScaler SVM, including both members of HA pairs, cluster members, FIPS/NDcPP appliances, and NetScaler instances in Secure Private Access Hybrid deployments. Citrix-managed cloud services and Citrix-managed Adaptive Authentication are updated by Cloud Software Group; confirm the service boundary rather than assuming a cloud-connected appliance is managed. [Citrix bulletin][ctx]
2. Record the running build with the read-only CLI command `show ns version` or through approved NetScaler Console inventory. The following supported versions are affected; unsupported branches are not cleared by this bulletin and need a supported migration path.

   | Product / branch | Affected | Fixed |
   |---|---|---|
   | ADC and Gateway 14.1 | Before 14.1-73.64 | 14.1-73.64 or later 14.1 |
   | ADC and Gateway 13.1 | Before 13.1-64.43 | 13.1-64.43 or later 13.1 |
   | ADC 14.1-FIPS | Before 14.1-73.64 FIPS | 14.1-73.64 FIPS or later 14.1-FIPS |
   | ADC 13.1-FIPS and 13.1-NDcPP | Before 13.1-37.296 | 13.1-37.296 or later 13.1-FIPS/NDcPP |
   | SVM 14.1 | Before 14.1-73.64 | 14.1-73.64 or later 14.1 |
   | SVM 13.1 | Before 13.1-64.43 | 13.1-64.43 or later 13.1 |

### Applicability by CVE

Citrix provides configuration searches to prioritize systems. Inspect a current saved configuration with approved read-only procedures; a missing precondition lowers applicability for that CVE but does not clear the appliance from the bulletin, especially because CVE-2026-141120 requires no special configuration.

| CVE(s) | CVSS 4.0 | Vendor precondition / safe inventory focus |
|---|---:|---|
| CVE-2026-141110 | 9.4 | Reachability of the NetScaler SVM management IP. |
| CVE-2026-141111 | 9.3 | Gateway (`add vpn vserver`) or AAA virtual server (`add authentication vserver`). |
| CVE-2026-141112 | 9.3 | LB/CS vserver, ADNS service, or LSN with RTSP/SIP ALG. |
| CVE-2026-141113 | 9.3 | LSN, stateful NAT64, IP-in-IP/GRE/VXLAN/Geneve tunnel, DHCP client, LLDP, SASP/WLM, HA, or a qualifying cluster netprofile. |
| CVE-2026-141114 | 7.7 | Dynamic-routing neighbor using OSPFv3, IS-IS clear-text authentication, or RIP MD5 authentication; review `ns.conf` and `/nsconfig/ZebOS.conf`. |
| CVE-2026-141115 | 8.7 | SSL/DTLS vserver or service, DTLS, SSL interception, encryption-key expression, or ICA_REQ policy binding. |
| CVE-2026-141116 | 8.7 | A configured GSLB site (`add gslb site`). |
| CVE-2026-141117 | 8.7 | HTTP/SSL/TCP/HTTP_QUIC LB, CS, or VPN vserver. |
| CVE-2026-141118 | 8.7 | Advanced policy expression or WASM module bound globally or to a traffic-carrying vserver. |
| CVE-2026-141119 | 8.3 | AppFW/API Security profile with an affected inspection/protection bound to a vserver. |
| CVE-2026-141120 | 8.8 | None: IPv6/ICMP/L3 paths are processed by default on all ADC and Gateway deployments. |
| CVE-2026-141121 | 8.7 | Access to a management-enabled NSIP, CLIP, or SNIP. |

Use the complete Citrix configuration expressions, rather than approximated searches, when making an applicability determination. They include the exact features and bindings for each CVE. [Citrix bulletin][ctx]

### Suspected compromise: FLASHHILL

For a suspected NetScaler compromise, use NetScaler Console's IoC feature as a lead, not a clean bill of health: GTIG reports that Citrix notes a `No Compromise Detected` result does not guarantee the appliance is clean. Review preserved evidence for campaign-specific tampering, including `/flash/boot/loader`, `/flash/nsconfig/.sigchk.disabled`, `/netscaler/nsstart.sh`, `/netscaler/nsstartpe.sh`, `/etc/httpd.conf`, and unexpected `mod_auth_main.so` or `authnx_module` Apache modules. These are GTIG/Mandiant campaign indicators, not a test for the twelve CTX697390 CVEs; absence does not exclude compromise. [GTIG/Mandiant][gtig]

## Remediation

1. Upgrade all affected customer-managed appliances to the fixed build for their branch in the inventory table, including HA peers and cluster members. Citrix identifies no workaround in CTX697390; configuration-precondition checks are prioritization information, not a substitute for the update. [Citrix bulletin][ctx]
2. Prioritize externally reachable Gateway, AAA, LB/CS/VPN virtual servers, SVM management IPs, and management interfaces. Restrict management access to trusted administrative networks while scheduling the upgrade, but do not treat access restriction as a fix.
3. Follow Citrix's supported backup, upgrade, failover, and rollback procedures. For an HA pair, plan the vendor-supported sequence and validate each node's running build after failover; do not assume a staged package updates the active node. Preserve a known-good configuration backup before maintenance.
4. Secure Private Access Hybrid customers must upgrade their associated NetScaler instances. Do not attempt to update Citrix-managed cloud services yourself; Cloud Software Group states it applies those updates. [Citrix bulletin][ctx]

## Verification

- Run `show ns version` on every active and standby node and compare the **running** build with the appropriate fixed build. Confirm HA partners, cluster members, FIPS, and NDcPP appliances individually.
- Validate normal authorized VPN, AAA, load-balancing, routing, GSLB, and management workflows applicable to the appliance after the vendor-supported upgrade. Do not submit malformed traffic or authentication-bypass attempts to production as a test.
- Reinspect the relevant configuration preconditions and monitor appliance, authentication, and traffic logs for unexpected errors after maintenance. A fixed build prevents these disclosed flaws but neither proves that earlier exploitation did not occur nor removes any pre-existing persistence.

## Compromise response

If there are signs of unauthorized management access, unexpected appliance behavior, suspicious configuration changes, or anomalous authentication and traffic activity, preserve relevant configuration snapshots and logs before rebooting or upgrading when operationally safe. Citrix says to preserve VPX snapshots, system time/NTP configuration, local and remote logs, a technical support bundle, and Packet Engine core dumps; preserve physical-appliance disks through the incident process. Isolate the device, rotate stored service-account secrets and credentials used through Gateway or AAA, revoke certificates and private keys, and investigate connected systems. [Citrix compromise response][citrix-response]

For a potential FLASHHILL/SMOKEHILL incident, do not rely on a firmware upgrade or `clear ns config full`: GTIG/Mandiant reports that the bootkit survives both. Rebuild rather than clean in place—Citrix recommends replacing and restoring VPX instances, and factory-resetting SDX before restoring only a verified pre-compromise backup; contact Citrix Support for a FLASHHILL/SMOKEHILL IoC v7 finding or MPX recovery. Upgrade the rebuilt appliance before restoring the configuration, then rotate local passwords, KEKs, and replaced certificates. CTX697390 provides no public exploitation indicators for its twelve CVEs, and a negative campaign-indicator or IoC scan is not proof of clean state. [GTIG/Mandiant][gtig] [Citrix compromise response][citrix-response]

## Sources

- [Citrix security bulletin CTX697390][ctx] — bulletin severity, all CVSS 4.0 scores, CVE preconditions and configuration checks, affected versions, fixed builds, and managed-service scope.
- [NetScaler CNA CVE records][cve] — individual CVE descriptions and vendor attribution.
- [CISA KEV JSON feed][kev] — explicit KEV check; catalog 2026.12.10 checked 2026-12-11.
- [Defused Cyber's 2026-12-15 observation][defused] — reported CVE-2026-141110 proof-of-concept activity; no victim was named and it is not a vendor confirmation.
- [GTIG/Mandiant PLUME CASTLE report][gtig] — FLASHHILL/SMOKEHILL persistence, campaign indicators, and the qualification that the initial NetScaler vulnerability is unspecified; published 2026-12-10.
- [Citrix compromise response CTX694799][citrix-response] — evidence preservation, isolation, recovery, secret rotation, and support direction for a FLASHHILL/SMOKEHILL IoC v7 finding; updated 2026-12-10.

[ctx]: https://support.citrix.com/external/article/CTX697390
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-141110
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[defused]: https://x.com/DefusedCyber/status/2132782908788060634
[gtig]: https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework
[citrix-response]: https://support.citrix.com/external/article/CTX694799/steps-to-take-if-netscaler-adc-is-suspected-to-be-compromised.html
