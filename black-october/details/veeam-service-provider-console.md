# Veeam Service Provider Console: credential theft and code execution

**Last updated:** 2026-12-06 (America/New_York)

[Main Veeam summary](../black-october-2026.md#veeam-service-provider-console-credential-theft-and-code-execution) · [Main TOC](../black-october-2026.md#table-of-contents)

Veeam's [KB4893][kb4893] describes four flaws affecting Service Provider Console (VSPC) **9.2.1.33875 and all earlier version 9 builds**, fixed in **9.3.0.35057**. The Canadian Cyber Centre's [AV26-777][canada] says open-source reporting indicates that CVE-2026-58072 and CVE-2026-58073 are being exploited in the wild; it does not specify actors, victims, a chain, or when exploitation began.

| CVE | Veeam severity and CVSS 4.0 vector | Impact and conditions |
|---|---|---|
| [CVE-2026-58073](https://www.cve.org/CVERecord?id=CVE-2026-58073) | Critical 9.5; `CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H` | An unauthenticated attacker can impersonate a managed agent and obtain that agent's credentials. |
| [CVE-2026-58072](https://www.cve.org/CVERecord?id=CVE-2026-58072) | Critical 9.0; `CVSS:4.0/AV:N/AC:L/AT:P/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H` | Arbitrary file write on the management server can lead to remote code execution; Veeam's vector specifies low privileges and an attack prerequisite. |
| [CVE-2026-58067](https://www.cve.org/CVERecord?id=CVE-2026-58067) | High 8.7; `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N` | An unauthenticated attacker can exhaust host memory and cause denial of service. |
| [CVE-2026-58071](https://www.cve.org/CVERecord?id=CVE-2026-58071) | High 8.2; `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N` | An unauthenticated attacker can access the proxied appliance API as Portal Administrator during a short window after an administrator session begins. |

**CISA KEV:** Not listed (catalog 2026.12.04, checked 2026-12-06) for [CVE-2026-58072](https://www.cve.org/CVERecord?id=CVE-2026-58072), [CVE-2026-58073](https://www.cve.org/CVERecord?id=CVE-2026-58073), [CVE-2026-58067](https://www.cve.org/CVERecord?id=CVE-2026-58067), or [CVE-2026-58071](https://www.cve.org/CVERecord?id=CVE-2026-58071). Canada's Cyber Centre reports exploitation of the first two based on open-source reporting. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery | Unknown | Veeam says 58072 and 58073 were reported through HackerOne; the other two were discovered during internal testing. No discovery dates are given. [KB4893][kb4893] |
| Fixed build released | 2026-07-29; time/TZ unknown | Veeam lists 9.3.0.35057 as released on this date. [KB4788][kb4788] |
| Public advisory | 2026-08-04; time/TZ unknown | Veeam published KB4893; modified 2026-08-05. [KB4893][kb4893] |
| Later 9.3 cumulative build | 2026-09-04; time/TZ unknown | Veeam lists build 9.3.0.35706. [KB4788][kb4788] |
| Exploitation report | 2026-12-02; time/TZ unknown | Canadian Cyber Centre updated AV26-777, citing open-source reporting of exploitation of 58072 and 58073; this is not an exploitation-start date. [AV26-777][canada] |

## Detection

1. Inventory VSPC application and Web UI servers, their installed and running builds, managed agents, and the tenants and backup infrastructure they administer. Compare trusted product version information with KB4893's version 9 range; other product versions or missing inventory require vendor confirmation, not an assumption of safety.
2. Map which networks and hosts can reach the management, agent and proxied appliance interfaces, including gateways and exposed services. Inventory access controls and administrative roles; reachability indicates exposure, not exploitation. Confirm legitimate agent connectivity before changing access rules.
3. Preserve and review available VSPC audit and agent-connection records, web/proxy and network logs, Windows event and endpoint telemetry. Investigate unexpected agent identities or sources, unusual administrator/API activity near session starts, unexplained file writes or process execution on management servers, and memory-exhaustion events. Correlate with authorized maintenance and tenant activity; these are investigation leads, not specific confirmed indicators of these CVEs.
4. KB4893 and AV26-777 do not provide CVE-specific indicators or a definitive log signature. Missing logs, normal-looking activity, or absence of indicators cannot rule out exploitation. Do not use production exploit probes.

## Remediation

1. Prioritize updating all affected VSPC deployments to **9.3.0.35057 or a later supported build**, given the reported exploitation. Follow [Veeam's upgrade guidance][upgrade] and [KB4788][kb4788]; Veeam lists 9.3.0.35706 as a later 9.3 build.
2. KB4788 directs existing 9.1/9.2 deployments to use the ISO for upgrade; review its linked upgrade notes for 8.1 and 9.0. Its cumulative patch is for systems **already on 9.3.0.35057** and requires updating both the application server and Web UI server. Back up the configuration database and log off active portal sessions as instructed; a reboot may be required. Check vendor compatibility and supported upgrade paths before proceeding.
3. Until upgraded, restrict management and agent-interface access to necessary, authorized networks and identities, and monitor access. Network restrictions reduce exposure but are not a vendor-specified fix and may disrupt managed agents; they do not eliminate risk from allowed or compromised sources.
4. Plan maintenance and recovery in advance. Preserve a tested configuration backup and consult Veeam before rollback; reverting to an affected build reintroduces the flaws and may not be a supported recovery path. Patching does not undo an existing compromise.

## Verification

- Check the running build on each application and Web UI server after the upgrade, and confirm both components were updated where deployed separately. Verify service health and any required restart; a downloaded installer alone is not evidence of a running fix.
- Confirm authorized administrator login, agent connectivity, a normal backup and a controlled recovery test, and verify intended network restrictions. Investigate failures without weakening access controls unnecessarily.
- Do not execute exploit payloads or impersonation tests against production; version and functional checks do not establish whether prior compromise occurred.

## Compromise response

Preserve logs, relevant system images and configuration before cleanup, and involve incident response and Veeam support. Investigate suspicious agent authentication, changes to accounts and permissions, server files and processes, backup jobs, repositories, and tenant activity. Scope possible exposure across connected tenants and notify affected parties as appropriate. Treat potentially exposed agent credentials and other reachable secrets as compromised when warranted by the investigation; rotate or revoke them using supported procedures, rebuild compromised hosts from trusted sources, and validate backup integrity and recovery. Updating alone does not invalidate stolen credentials or remove persistence.

## Sources

- [Veeam KB4893][kb4893] — four vulnerability descriptions, CVSS vectors, affected builds and first fixed build.
- [Veeam KB4788][kb4788] — release dates, deployment paths and cumulative patch prerequisites.
- [Veeam upgrade documentation][upgrade] — supported upgrade procedure.
- [Canadian Cyber Centre AV26-777][canada] — exploitation report and update recommendation.
- [CISA KEV JSON feed][kev] — catalog version and status of all four CVEs.

[kb4893]: https://www.veeam.com/kb4893
[kb4788]: https://www.veeam.com/kb4788
[upgrade]: https://helpcenter.veeam.com/docs/vac/deployment/upgrade.html
[canada]: https://www.cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
