# Samba: December fixes close anonymous memory disclosure and AD DC LDAP overflow

**Last updated:** 2026-12-21 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-125632](https://www.cve.org/CVERecord?id=CVE-2026-125632) is an unauthenticated heap disclosure in Samba's `svcctl` RPC service. Samba rates it **CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). An anonymous SMB client can repeatedly read up to 8 KiB of process memory through `QueryServiceStatusEx`; the vendor says reporter demonstrations recovered password hashes, an AD DC machine password, and other users' SMB session keys. All Samba versions from **3.4.0** are affected. With the default `restrict anonymous = 0`, or with `restrict anonymous = 1`, an anonymous session can reach `svcctl` through `IPC$`.

[CVE-2026-135113](https://www.cve.org/CVERecord?id=CVE-2026-135113) is a pre-authentication heap overflow in the Samba AD DC LDAP server. Samba also rates it **CVSS 3.1 9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). A crafted LDAP PDU can write attacker-controlled data past a heap allocation in a root-running LDAP process, causing a crash and potentially code execution as root. All Samba versions from **4.0.0** are affected, but the server-side overflow applies only to **64-bit Active Directory domain controllers**; non-AD-DC Samba installations and 32-bit AD DCs are not affected by that server-side overflow.

Samba issued **4.25.4**, **4.24.11**, and **4.23.15** on 2026-12-17 to correct both issues. Install the appropriate vendor-supported package or these upstream releases promptly. The reviewed sources provide no evidence of in-the-wild exploitation; they describe reporter demonstrations or claims only.

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-21) for [CVE-2026-125632](https://www.cve.org/CVERecord?id=CVE-2026-125632) or [CVE-2026-135113](https://www.cve.org/CVERecord?id=CVE-2026-135113). The reviewed sources describe demonstrations or claims, not in-the-wild exploitation evidence. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory and applicability](#inventory-and-applicability)
  - [Investigation evidence](#investigation-evidence)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Private discovery/report | Unknown | Samba's public advisories identify reporters but do not establish a private-report date. [CVE-2026-125632 advisory][cve-125632] [CVE-2026-135113 advisory][cve-135113] |
| **Public announcement and fixed releases** | **2026-12-17; time/TZ unknown** | Samba published the advisories and released 4.25.4, 4.24.11, and 4.23.15 with fixes for both CVEs. [Samba release notes][release-notes] |
| KEV status checked | 2026-12-21 | Neither CVE is listed in CISA KEV catalog 2026.12.18. [KEV feed][kev] |
| **Last updated** | **2026-12-21 (America/New_York)** | New guide; Samba advisories and live KEV feed checked. |

## Detection

### Inventory and applicability

1. Inventory every Samba server and record the **running** version, server role, CPU architecture, and exposure of SMB and LDAP services. `samba --version` identifies the installed upstream version where available; use the operating system's package inventory as well, because distributions can backport a fix without changing that upstream version. Confirm with the distributor that a backported package includes both CVEs.
2. Treat every Samba deployment at **3.4.0 or later** that lacks a vendor-fixed package or Samba **4.25.4**, **4.24.11**, or **4.23.15** (or later on its supported branch) as affected by CVE-2026-125632. Review the effective `restrict anonymous` value with approved configuration tooling such as `testparm -s --parameter-name='restrict anonymous'`. Values **0** (the default) and **1** leave the anonymous `IPC$`/`svcctl` path available; a value of 2 blocks anonymous and guest `IPC$` access but does not protect against an authenticated attacker. [CVE-2026-125632 advisory][cve-125632]
3. Assess CVE-2026-135113 separately. It affects Samba **4.0.0 or later** only when the server is a **64-bit Samba AD DC**. Identify AD DCs from their documented `server role` and services, then identify LDAP, LDAPS, and Global Catalog listeners and every network that can reach them. Non-AD-DC file servers and 32-bit AD DCs are outside the server-side overflow described by the advisory, but still require assessment for CVE-2026-125632 where applicable. [CVE-2026-135113 advisory][cve-135113]
4. Record SMB listeners on TCP 139 and 445, and on AD DCs LDAP/LDAPS and Global Catalog listeners, including paths through firewalls, load balancers, VPNs, and trusted network segments. Reachability changes the exposure assessment; it does not establish that the process is patched or that it was attacked.

### Investigation evidence

1. Preserve Samba logs, system journals, SMB session records, firewall or load-balancer logs, LDAP access logs where enabled, and AD DC crash/core-dump evidence before changing retention or restarting services. Look for unexpected anonymous SMB/IPC$ sessions, unusual RPC activity, repeated LDAP connection failures or worker crashes, and unexpected access from untrusted networks.
2. CVE-2026-125632 can disclose memory without changing configuration. CVE-2026-135113 can crash and restart LDAP processes, but a crash is not unique to this CVE. Samba's advisories do not provide a production-safe request signature or a definitive compromise indicator for either issue.
3. Do not send oversized LDAP messages, `svcctl` queries designed to recover memory, or proof-of-concept traffic to test a live deployment. Missing logs, no observed crash, or no identified indicator does not prove the server was not reached or that secrets were not disclosed.

## Remediation

1. Upgrade to Samba **4.25.4**, **4.24.11**, or **4.23.15**, or later on the supported branch used by the deployment. For operating-system packages, install the distributor's security update that explicitly includes both CVE-2026-125632 and CVE-2026-135113; do not infer coverage from a superficially similar Samba version. Follow the supported backup, cluster/replication, and rollback procedures, then restart or redeploy all affected Samba services so the fixed binaries are running. [Samba release notes][release-notes]
2. Until CVE-2026-125632 is patched, set `restrict anonymous = 2` only after checking compatibility with older clients and applications that need anonymous `IPC$` access. This blocks the unauthenticated path but is not a fix: any authenticated account can still exploit the disclosure, and Samba says `svcctl` cannot be disabled in 4.16.0 or later. Restrict TCP 139 and 445 to trusted clients as an additional exposure reduction. [CVE-2026-125632 advisory][cve-125632]
3. Samba states that CVE-2026-135113 has **no workaround**. Restrict LDAP, LDAPS, and Global Catalog access on AD DCs to intended clients while the update is deployed, but treat that as temporary exposure reduction rather than remediation. Do not rely on LDAP request-size settings: the vulnerable code checked the limits after receiving the message. [CVE-2026-135113 advisory][cve-135113]
4. Do not rollback to a vulnerable package after maintenance. Preserve a known-good configuration and ensure every cluster node, standby server, and AD DC has received the fixed package before declaring the environment remediated.

## Verification

- Confirm the **running** Samba binary or distributor package on every server is the vendor-fixed build, upstream **4.25.4**, **4.24.11**, or **4.23.15**, or a later supported release. Confirm service restarts or redeployments completed successfully; an installed package alone does not prove an old process is gone.
- On systems using the interim CVE-2026-125632 control, verify the effective `restrict anonymous = 2` setting and intended network restrictions. Treat those controls as supplementary after the update, not as proof that authenticated exposure is fixed.
- On each AD DC, test ordinary authorized SMB, LDAP, LDAPS, and replication workflows appropriate to the deployment after the maintenance window. Do not use crafted LDAP PDUs, anonymous `svcctl` memory reads, or exploit code as a validation method.
- Recheck listener and firewall inventories after changes. Successful normal operation and a fixed version do not establish that pre-update memory disclosure or code execution did not occur.

## Compromise response

If an affected server was reachable by untrusted clients or investigation identifies suspicious activity, preserve available Samba, LDAP, operating-system, network, and AD audit evidence before cleanup. For CVE-2026-125632, investigate anonymous and authenticated IPC$/RPC activity and scope accounts whose password material, machine credentials, or SMB session keys could have been present in the affected process. Samba specifically warns that passwords stolen before patching remain valid; reset affected user and service passwords, rotate AD DC machine-account passwords, and, on an AD domain, reset the `krbtgt` password twice using the organization's documented domain-recovery process. End or re-establish SMB sessions whose signing keys may have been exposed. [CVE-2026-125632 advisory][cve-125632]

For suspected CVE-2026-135113 exploitation, treat unexplained AD DC LDAP crashes, root-process anomalies, or unauthorized directory changes as a potential domain-controller compromise. Isolate and investigate under the incident-response process, review directory replication and privileged-account activity, rotate exposed credentials and keys, and rebuild or restore affected systems from trusted media and backups where compromise is confirmed. Patching prevents the disclosed paths; it does not revoke previously disclosed secrets, remove persistence, or prove that no prior access occurred.

## Sources

- [Samba CVE-2026-125632 advisory][cve-125632] — affected range, CVSS 3.1 9.8 score and vector, anonymous `svcctl`/`IPC$` conditions, demonstrated impact, workaround limits, and credential-recovery guidance.
- [Samba CVE-2026-135113 advisory][cve-135113] — affected range, CVSS 3.1 9.8 score and vector, 64-bit AD DC-only server-side overflow scope, LDAP exposure, fixed releases, and lack of a workaround.
- [Samba 4.25.4 release notes][release-notes] — 2026-12-17 security release and both tracked CVEs; the 4.24.11 and 4.23.15 releases were issued concurrently.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, checked 2026-12-21; neither tracked CVE is listed.

[cve-125632]: https://www.samba.org/samba/security/CVE-2026-125632.html
[cve-135113]: https://www.samba.org/samba/security/CVE-2026-135113.html
[release-notes]: https://www.samba.org/samba/history/samba-4.25.4.html
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
