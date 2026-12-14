# Cirrus Link MQTT Modules: an embedded database accepts no login

**Last updated:** 2026-12-14 (America/New_York)

[Main Cirrus Link MQTT Modules summary](../black-october-2026.md#cirrus-link-mqtt-modules-embedded-database-credentials-permit-gateway-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[Cirrus Link advisory CLS-SA-2026-002][vendor] covers MQTT Engine, MQTT Transmission, and the AWS, Azure, and Google Cloud Injector modules for Inductive Automation Ignition. In affected builds, their embedded H2 database server listens on network interfaces rather than only the gateway host. An attacker who can reach that TCP port can use its empty administrator password to run SQL and then arbitrary Java code in the Ignition Gateway process. A separate built-in management password can stop the server, silently ending alarm persistence or store-and-forward until the gateway restarts.

[CVE-2026-129747][cve-empty] is the empty administrator password (CWE-258). CISA ICS, the CNA, scores it **CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and **CVSS 4.0 9.3 Critical** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`). [CVE-2026-134908][cve-hardcoded] is the built-in database-management password (CWE-259); CISA scores it **CVSS 3.1 7.5 High** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`) and **CVSS 4.0 8.7 High** (`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N`). CISA's summary emphasizes denial of service, but the vendor's description of CVE-2026-129747 establishes the higher-impact code-execution path when an attacker can reach the database port.

The affected modules and per-CVE ranges from the vendor advisory are:

| Module and condition | CVE-2026-129747 | CVE-2026-134908 | Fixed build |
|---|---|---|---|
| MQTT Engine alarm store | 4.0.23–4.0.36; 5.0.0–5.0.4 | 4.0.23–4.0.36; 5.0.0–5.0.4 | 4.0.37 for Ignition 8.1; 5.0.5 for Ignition 8.3 |
| MQTT Transmission disk-backed history store | 4.0.0–4.0.36; 5.0.0–5.0.4 | 4.0.22–4.0.36; 5.0.0–5.0.4 | 4.0.37 for Ignition 8.1; 5.0.5 for Ignition 8.3 |
| AWS, Azure, or Google Cloud Injector disk-backed history store | 4.0.17–4.0.36; 5.0.0–5.0.4 | 4.0.22–4.0.36; 5.0.0–5.0.4 | 4.0.37 for Ignition 8.1; 5.0.5 for Ignition 8.3 |
| MQTT Transmission 3.4.x (Ignition 7.9) disk-backed history store | 3.4.6–3.4.12 | Not affected | End of life; no fix. Move to 4.0.37 or 5.0.5, or apply the vendor workaround. |

The CISA product listings and CNA records associate both CVEs with the broader listed Transmission and Injector ranges, including Transmission 3.4.6–3.4.12. CLS-SA-2026-002 is more specific: it says CVE-2026-134908 starts at 4.0.22 for Transmission and the Injectors and does not affect Transmission 3.4.x. This guide uses the vendor's per-CVE distinction for applicability, while retaining 3.4.x as affected and end of life because CVE-2026-129747 applies.

**CISA KEV:** Not listed (catalog 2026.12.11, checked 2026-12-14) for [CVE-2026-129747][cve-empty] or [CVE-2026-134908][cve-hardcoded]. Cirrus Link is not aware of exploitation, and CISA says no known public exploitation specifically targeting these vulnerabilities has been reported to it. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private report received | 2026-09-04; time/TZ unknown | Cirrus Link received the report; the vendor does not establish an earlier discovery date. [Vendor][vendor] |
| Fix validated internally | 2026-09-28; time/TZ unknown | Vendor timeline. [Vendor][vendor] |
| **Fixed releases** | **2026-10-07; time/TZ unknown** | MQTT Modules for Ignition 8.1 **4.0.37** and 8.3 **5.0.5** released. [Vendor][vendor] |
| Reporter confirmed fixes | 2026-10-26; time/TZ unknown | The reporter confirmed 4.0.37 and 5.0.5, according to Cirrus Link. [Vendor][vendor] |
| **Public announcement** | **2026-12-10; time/TZ unknown** | CLS-SA-2026-002 and CISA ICSA-26-344-01. [Vendor][vendor] · [CISA][cisa] |
| CVE records published | 2026-12-11; time/TZ unknown | CISA ICS CNA records for both CVEs. [CVE-2026-129747][cve-empty] · [CVE-2026-134908][cve-hardcoded] |
| **Last updated** | **2026-12-14 (America/New_York)** | New item. KEV catalog 2026.12.11 does not list either CVE. |

## Detection

1. Inventory MQTT Engine, MQTT Transmission, and AWS, Azure, and Google Cloud Injector modules on every Ignition Gateway. Record the module version and the Ignition branch. The version ranges above establish applicability; an unreadable version is unknown, not safe.
2. For MQTT Engine, determine whether alarm events are enabled. They are enabled by default, and that starts the alarm-store database on default TCP port **9098**. For MQTT Transmission and the injectors, inspect each history store's **type**, not its name: only a disk-backed history store starts the embedded database. A store whose name implies in-memory operation can still be disk-backed.
3. Review local listener and firewall information without authenticating to the database. Defaults are 9093 for MQTT Transmission, 9094 for AWS Injector, 9095 for Azure Injector, 9096 for Google Cloud Injector, and 9098 for MQTT Engine. Before 4.0.22, the default was 9092; MQTT Transmission 3.4.x uses non-configurable 9092. From 4.0.22 onward, the ports can be changed, so check the module configuration rather than assuming the defaults. Determine whether any listener is reachable from another host.
4. MQTT Distributor, MQTT Recorder, and IBM Cloud Injector do not start this embedded database in any version, according to the vendor. An affected module without the named alarm or disk-backed store has no server from this advisory's described path.
5. No vendor exploit-specific IOC is published. The vendor says a management-password shutdown leaves no gateway log entry. Preserve and review available gateway, host, firewall, VPN, and network-flow records for unexpected connections to these ports and unexplained loss of alarm persistence or store-and-forward. Missing logs or an absence of anomalies cannot establish that a reachable affected database was not used.

## Remediation

1. Upgrade to **4.0.37 or later** for Ignition 8.1, or **5.0.5 or later** for Ignition 8.3, using the [vendor-linked 8.1 download][download-81] or [8.3 download][download-83] and the supported Ignition update procedure. These releases bind each embedded database to the gateway host, generate a per-install database secret on first start, and generate a new management credential at each gateway start.
2. Treat MQTT Transmission **3.4.6–3.4.12** as end of life. Cirrus Link will release no fix. Move it to a supported 4.0.37 or 5.0.5 deployment. The vendor says no other 3.4.x module starts an embedded database server. If migration must wait, use the port-blocking workaround below; the bind-address workaround has not been tested on 3.4.x.
3. Until the fixed release is running, block inbound access to the embedded-database ports from every host except the gateway itself. Use a host or network firewall for default ports 9093–9098, and 9092 on 3.4.x and pre-4.0.22 builds, while checking configured alternatives. The modules use loopback to reach their own database, so the vendor does not expect this to interrupt normal operation; test the change outside production first.
4. As an additional temporary workaround on 4.0.x and 5.0.x only, add `-Dh2.bindAddress=localhost` as a new `wrapper.java.additional.N` entry in `data/ignition.conf`, using the next unused `N`, then restart the **gateway service**. Restarting modules alone is insufficient. This restricts the database listener to the gateway host but does not replace the empty or built-in credentials for local users or processes. Upgrade remains the fix. The vendor says the setting may remain after upgrade.
5. Read the vendor's upgrade notes before proceeding. The upgrade creates a `<database>.h2db.secret` companion next to each database under `data/modules/com.cirrus-link/<module>/h2/`; retain that file when copying, moving, or restoring the database. A missing or unreadable secret leaves the data untouched but prevents the database from starting. Do **not** roll back below 4.0.37 or 5.0.5 after the upgrade: older builds cannot open an upgraded database and delete it. Make a pre-upgrade Gateway backup or stop the modules and copy the `h2` folders aside first.
6. Keep Ignition Gateway network reach restricted to authorized management and operational hosts, run its service with least privilege rather than root, and remove unsupported external tools that depended on remote database access or the empty password. Those tools will stop working after the fix by design.

## Verification

- Confirm every installed and running affected module is **4.0.37 or later** on Ignition 8.1, or **5.0.5 or later** on Ignition 8.3. Confirm the gateway service restarted so the module and database changes are active.
- On a host check, confirm the database ports listen only on `127.0.0.1` after the upgrade or bind-address workaround. The vendor suggests `ss -ltn` on Linux, `lsof -nP -iTCP -sTCP:LISTEN` on macOS, or `netstat -ano` on Windows. Confirm firewall rules deny other hosts while normal alarms and intended store-and-forward continue to work.
- Confirm each database's `.h2db.secret` file is retained with its matching database and readable by the gateway service account. Preserve any gateway error that identifies a missing secret file rather than deleting database data to make it start.
- Do not connect with the empty or built-in credential, issue SQL, or stop the database as a test. Version, listener, firewall, and normal-function checks verify the remediation without exercising either vulnerability.

## Compromise response

Cirrus Link is not aware of exploitation, and CISA reports no known public exploitation specifically targeting these vulnerabilities. That does not establish that an exposed affected gateway is clean. A reachable CVE-2026-129747 database can permit code execution in the Ignition Gateway process; a CVE-2026-134908 shutdown can make alarm persistence or store-and-forward stop without a gateway log entry.

If unexpected database connections, unexplained persistence loss, or other suspicious gateway or host activity is found, coordinate response with OT safety and operations before isolating or restarting a gateway. Preserve gateway, host, authentication, firewall, VPN, and network-flow evidence where feasible. Investigate the gateway service account's process activity, configuration and project changes, scheduled tasks or services, and the affected alarm/history data against known-good records. Contain access, update or migrate to a supported release, and rebuild or restore the gateway from verified clean material when code execution cannot be ruled out. Rotate credentials and secrets accessible to the gateway service account under the incident-response plan. Patching or binding the database to loopback does not prove that a prior attacker did not run code or alter stored data.

## Sources

- [Cirrus Link Solutions CLS-SA-2026-002][vendor] — primary vendor advisory, published 2026-12-10. Affected modules, per-CVE ranges, default ports, exposure conditions, fixes, upgrade cautions, workarounds, timeline, and no-known-exploitation statement.
- [CISA ICSA-26-344-01][cisa] — released 2026-12-10. Independent ICS advisory, affected product ranges, remediation links, defensive practices, and CISA's no-known-public-exploitation statement.
- CISA ICS CNA records: [CVE-2026-129747][cve-empty] and [CVE-2026-134908][cve-hardcoded] — published 2026-12-11; per-CVE CWEs, CVSS scores and vectors, and fixed-version status.
- [CISA KEV JSON feed][kev] — catalog 2026.12.11, released 2026-12-11T20:18:40.5654Z, checked 2026-12-14. Neither CVE is listed.

[vendor]: https://docs.cirrus-link.com/security/CLS-SA-2026-002
[cisa]: https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-01
[cve-empty]: https://www.cve.org/CVERecord?id=CVE-2026-129747
[cve-hardcoded]: https://www.cve.org/CVERecord?id=CVE-2026-134908
[download-81]: https://inductiveautomation.com/downloads/third-party-modules/8.1.55
[download-83]: https://inductiveautomation.com/downloads/third-party-modules/8.3.10
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
