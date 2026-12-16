# Oracle Database: Oracle24Shell - pre-authentication XML DB takeover

**Last updated:** 2026-12-16 (America/New_York)

[Main Oracle24Shell summary](../black-october-2026.md#oracle-database-oracle24shell---pre-authentication-xml-db-takeover) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Oracle's December 2026 Critical Security Patch Update (CSPU) fixes [CVE-2026-127507](https://www.cve.org/CVERecord?id=CVE-2026-127507), which Xint calls **Oracle24Shell**. Oracle rates it CVSS 3.1 **9.8 Critical** (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). An unauthenticated attacker with network access via HTTPS can compromise the XML Database (XDB) component and take it over. [Oracle's risk matrix][oracle-cspu] [CVE record][cve]

Oracle lists supported Database Server versions **19.3–19.32**, **21.3–21.24**, and **23.4.0–23.26.3** as affected. Xint demonstrated operating-system command execution as the `oracle` account on Database Free 23.26.3.0.0 on Linux x86-64, using the XDB path reached through the ordinary TCP/1521 listener. That demonstration and exact attack path are researcher evidence, not an Oracle statement about every supported configuration. [Xint][xint]

**Worst case:** unauthenticated takeover of XML Database. ZDI says its proof of concept can execute arbitrary code in the Database service account's context; Xint's tested build ran commands as the `oracle` operating-system account. Treat an exposed, unpatched XDB deployment as a potential database-host compromise. [ZDI][zdi] [Xint][xint]

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). CISA's ADP assessment records `Exploitation: none` as of 2026-12-15; no source reviewed reports in-the-wild exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory and exposure](#inventory-and-exposure)
  - [Log and host review](#log-and-host-review)
- [Remediation](#remediation)
  - [Interim mitigations](#interim-mitigations)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private report to Oracle | 2026-10-28; time/TZ unknown | ZDI's disclosure timeline. [ZDI][zdi] |
| Oracle CSPU and vendor fix | 2026-12-15 13:00 UTC−07:00 | Oracle CSAF Revision 1, initial and current release. The public CSPU directs Database customers to MOS document CPU465 for the vendor fix. [Oracle CSPU][oracle-cspu] [Oracle CSAF][csaf] |
| CVE record published | 2026-12-15 20:25:27 UTC | Oracle CNA record. [CVE JSON][cve-json] |
| Coordinated ZDI advisory | 2026-12-15; time/TZ unknown | ZDI-26-1268 describes the authorization-parser integer underflow and says Oracle issued an update. [ZDI][zdi] |
| CISA ADP assessment | 2026-12-15; time/TZ unknown | CISA ADP records exploitation `none`, automatable `yes`, and technical impact `total`. This is not a KEV listing. [CVE JSON][cve-json] |
| Xint technical analysis | 2026-12-16; time/TZ unknown | Xint calls the issue Oracle24Shell and documents its 23.26.3.0.0 Linux x86-64 demonstration. [Xint][xint] |
| KEV status checked | 2026-12-16 | CVE-2026-127507 is absent from catalog 2026.12.15. [CISA KEV JSON][kev] |

## Detection

### Inventory and exposure

1. **Identify Database Server homes and versions.** The Oracle CNA record and risk matrix apply to Database Server XDB in supported versions 19.3–19.32, 21.3–21.24, and 23.4.0–23.26.3. Oracle says it does not test unsupported releases and that earlier releases are likely affected; treat an unsupported installation as needing an upgrade rather than as cleared. [Oracle CSPU][oracle-cspu] [CVE record][cve]
2. **Check installed patches, not only the release banner.** As the software owner, run `"$ORACLE_HOME/OPatch/opatch" lspatches` and compare the installed patch identifiers and prerequisites with the platform-specific entry in [MOS CPU465][cpu465]. A database administrator can also query the SQL patch registry:

   ```sql
   SELECT patch_id, action, status, description, action_time
   FROM dba_registry_sqlpatch
   ORDER BY action_time;
   ```

   `SELECT banner_full FROM v$version;` is useful for inventory, but Oracle's public material does not name CVE-2026-127507's exact fixed patch builds, so a version banner alone is not conclusive.
3. **Find reachable XDB paths.** Inventory Oracle Net listeners, their access-control rules, and XDB services. Xint reached its tested Free 23.26.3.0.0 system through TCP/1521 with an XDB service name and `(PRESENTATION=HTTP)`; it says `FREEXDB` is the default service name for Database Free. This is a configuration-specific researcher observation, not proof that every listener is exploitable. Identify listeners reachable from untrusted networks and confirm whether XDB is required there. [Xint][xint]
4. **Do not use exploit-shaped requests to decide applicability.** A failed request can be blocked by routing, authentication handling, a network control, or a changed build; it does not establish patch status.

### Log and host review

Oracle and ZDI publish no indicators of compromise for this CVE. On hosts that had an affected release with reachable XDB, preserve and review listener, XDB/HTTP, database alert, audit, operating-system and EDR logs for the unpatched exposure period. Prioritize unexpected connections to XDB services, unusual listener connection patterns, database-server crashes, and child processes or outbound connections from the Database service account. Xint's demonstrated outcome was command execution as `oracle` on one Linux build, so unexpected processes under that account deserve investigation. [ZDI][zdi] [Xint][xint]

Missing logs or no matching events do **not** prove a host is clean: the vulnerability is reached before successful database authentication, relevant request content may not be logged, and a successful attacker could alter local evidence.

## Remediation

1. **Apply Oracle's December 2026 CSPU Database fix.** The authoritative vendor path is [MOS document CPU465][cpu465], which Oracle links as the Database patch-availability document. It covers the affected 19c, 21c, and 23ai ranges in the CSPU's CSAF remediation. Obtain the platform-specific patch, prerequisites and installation instructions through My Oracle Support, then apply it to every affected database home and follow Oracle's supported patching procedure. The public advisory and CSAF establish that a vendor fix exists but do **not** publish exact patch build numbers. [Oracle CSPU][oracle-cspu] [Oracle CSAF][csaf]
2. **Do not treat researcher version floors as Oracle-confirmed patch identifiers.** Xint says **19.33 or later** and **23.26.4 or later** are fixed, and that 21.x needs the December CSPU/CPU465. Oracle's public CVE-specific matrix instead names the affected ceilings and sends customers to CPU465; it does not explicitly name those release floors. Verify the correct patch in CPU465 for the installed platform and release line. [Xint][xint] [Oracle CSPU][oracle-cspu]
3. **Upgrade unsupported releases.** Oracle provides CSPU fixes only for supported Premier or Extended Support versions, says unsupported earlier releases are likely affected, and recommends upgrading them to supported versions. [Oracle CSPU][oracle-cspu]
4. **Restart the database services after patching** according to Oracle's instructions. Installing a patch into a home does not replace code already loaded by a running instance.

### Interim mitigations

Oracle's general CSPU guidance says blocking required network protocols may reduce risk but can break functionality and is not a long-term fix. Until the CPU465 patch is installed, restrict Oracle listener and XDB access to explicit trusted application and administration networks; remove public access. If XDB HTTP presentation is not required, disable or block that path after testing its business impact. Xint specifically recommends restricting TCP/1521 and disabling or blocking unused `(PRESENTATION=HTTP)` XDB access. These measures do not repair the vulnerable parser, and network rules that break application traffic need a tested rollback plan. [Oracle CSPU][oracle-cspu] [Xint][xint]

## Verification

- Re-run `opatch lspatches` and the `dba_registry_sqlpatch` query on every primary, standby and separately patched Database home. Confirm the exact CPU465 patch entry for the platform is installed successfully; do not rely only on `v$version` or a release banner.
- Confirm that each patched database instance and listener restarted after the patch was applied, and that the running executable comes from the patched Oracle home.
- Confirm listener controls permit the required application connections only, and carry out normal application and XML DB functional checks through authorized paths.
- Do **not** send malformed authorization headers or any other exploit probe to production. Patch and running-artifact evidence are the safe verification method.

## Compromise response

1. Before restarting or changing a suspect system, preserve listener, XDB/HTTP, database alert and audit logs, host/EDR telemetry, and relevant configuration and patch-inventory evidence. Escalate to Oracle Support and incident response as appropriate.
2. Scope every database host and Database home that ran an affected release while XDB was reachable from an untrusted network. Review the log and host evidence described above, including the `oracle` service account's process tree, cron/systemd changes, new binaries or scripts, outbound connections, database users, grants, scheduler jobs and changed configuration.
3. Treat demonstrated service-account execution as potential exposure of database data, application credentials and OS-accessible secrets. Rotate affected database administrative and application credentials, Oracle wallets/keystores and secrets readable by the Database service account, using each product's supported procedure. Revoke sessions and access tokens where the environment supports doing so.
4. Patching stops the vulnerable path but does not remove persistence or recover stolen data. If the host's integrity cannot be established, rebuild it from trusted media and restore data and configuration from reviewed backups.

## Sources

- [Oracle Critical Security Patch Update Advisory — December 2026][oracle-cspu] — Revision 1, released 2026-12-15. The Database Server risk matrix defines CVE-2026-127507 as XML Database, HTTPS, remotely exploitable without authentication, CVSS 3.1 9.8, and names supported affected ranges; it links Database patch availability to CPU465.
- [Oracle text risk matrix][verbose] — CVE-specific description, impact, score/vector and affected versions.
- [Oracle CSAF advisory][csaf] — final Revision 1; identifies the CPU465 vendor-fix path for the affected XDB product ranges, without public exact patch builds.
- [Oracle CNA CVE record][cve] and [CVE JSON][cve-json] — Oracle's 9.8 Critical score, affected ranges and publication time. The CISA ADP data in the JSON records exploitation `none`, automatable `yes` and technical impact `total` on 2026-12-15.
- [MOS CPU465][cpu465] — Oracle's customer patch-availability path for Database; it requires Oracle Support access and was not used to infer or publish a patch number.
- [ZDI-26-1268][zdi] — ZDI-CAN-36322, report and coordinated disclosure dates, authorization-header integer underflow, pre-authentication arbitrary code execution in the service-account context, and confirmation that Oracle issued an update.
- [Xint Oracle24Shell analysis][xint] — researcher naming, tested Free 23.26.3.0.0 Linux x86-64 demonstration, historical analysis, reported 19.33+/23.26.4+ floors and interim network mitigations. These version-floor claims are not independently named in Oracle's public patch material.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, released 2026-12-15T17:48:53.3599Z; CVE-2026-127507 was not listed when checked 2026-12-16.

[oracle-cspu]: https://www.oracle.com/security-alerts/cspudec2026.html
[verbose]: https://www.oracle.com/security-alerts/cspudec2026verbose.html
[csaf]: https://www.oracle.com/docs/tech/security-alerts/cspudec2026csaf.json
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-127507
[cve-json]: https://cveawg.mitre.org/api/cve/CVE-2026-127507
[cpu465]: https://support.oracle.com/support/?documentId=CPU465
[zdi]: https://www.zerodayinitiative.com/advisories/ZDI-26-1268/
[xint]: https://xint.io/blog/oracle24shell-remote-code-execution
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
