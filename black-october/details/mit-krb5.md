# MIT krb5: kadmind password-change invalid free

**Last updated:** 2026-12-21 (America/New_York)

[Main guide](../black-october-2026.md#mit-krb5-kadmind-password-change-invalid-free) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-155441](https://www.cve.org/CVERecord?id=CVE-2026-155441) affects **MIT krb5 1.22.4 only**. An authenticated attacker can submit a password-change request that causes `kadmind` to free an invalid pointer. The CVE record rates the issue **CVSS 3.1 9.9 Critical** (`CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`; CWE-590). The upstream fix separates the request KRB-PRIV encoding from the ciphertext response so the error handler frees the correct object. The record and upstream commit establish the invalid-free condition, but do not establish a precise operational result beyond it; do not infer remote code execution from the score or the memory-safety classification.

MIT released krb5 **1.22.5** on 2026-12-18 to fix the 1.22.4 `kadmind` regression. The reviewed primary sources make no claim of exploitation in the wild.

**CISA KEV:** Not listed (catalog 2026.12.18, checked 2026-12-21). No primary source reviewed here reports exploitation in the wild. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | The reviewed release materials and CVE record do not establish a private-report date. |
| Fix committed | 2026-12-18 17:11:40 UTC | Commit `7481bbaa80b6865b5af2bf6cae57bc06020826bd`, “Avoid invalid free in kpasswd server,” fixes ticket 9325. [Upstream commit][commit] |
| **Fix released** | **2026-12-18; time/TZ unknown** | MIT released krb5 1.22.5. Its release notes and README identify CVE-2026-155441 as the 1.22.4 `kadmind` regression. [Release notes][release] · [README][readme] |
| **Public CVE** | **2026-12-19 16:48:22 UTC** | The CVE List V5 record was published with CVSS 3.1 9.9 Critical and lists 1.22.4 as the affected version. [CVE record][cve-record] |
| **Last updated** | **2026-12-21 (America/New_York)** | New item; KEV catalog 2026.12.18 checked. |

## Detection

1. Inventory systems running the **MIT** Kerberos implementation and identify hosts that run `kadmind`; client-only installations and KDC hosts without that daemon do not establish that the affected component is running.
2. Read the version of the running package or built artifact and reconcile it with its package source. Only **1.22.4** is affected according to the CVE record; 1.22.5 is the upstream fixed release. A distribution package may backport the fix without changing its upstream-looking version, so use that distributor's advisory or changelog before declaring a backport fixed.
3. Identify whether authenticated principals can send password-change requests to the `kadmind` instance. The CVE requires authentication; do not treat unauthenticated network reachability alone as proof of exposure.
4. Preserve and review `kadmind` service logs, crash reports, core-dump metadata, and restart history for unexpected failures associated with password-change handling. These are investigation leads, not unique indicators of this CVE. Missing logs or no observed crash does not prove that no request was attempted.

Do not send malformed password-change requests to production to determine whether it is vulnerable.

## Remediation

1. Upgrade upstream MIT krb5 **1.22.4** deployments to **1.22.5 or later**. MIT identifies 1.22.5 as the bug-fix release for this regression.
2. For an operating-system or appliance package, install the supplier update explicitly documented to contain the 1.22.5 fix or commit `7481bbaa80b6865b5af2bf6cae57bc06020826bd`; do not assume a package version alone is fixed when the supplier backports patches.
3. Restart `kadmind` after updating so the running daemon loads the corrected code. Use the site's supported maintenance and rollback procedure; do not roll back to 1.22.4.
4. Until the update is deployed, restrict password-change service access to authenticated clients that require it. This reduces reachable attack surface but does not replace the fixed release for authorized attackers.

## Verification

- Confirm the installed **and running** `kadmind` is from MIT krb5 1.22.5 or later, or from a vendor package whose advisory states that it contains the fix.
- Confirm the daemon was restarted after the package or artifact update, and perform an approved ordinary password-change workflow without using malformed input.
- Record the package version, build/source provenance, restart time, and vendor backport reference, if applicable. A successful normal password change demonstrates service continuity, not that an exploit attempt never occurred.

## Compromise response

The reviewed primary sources do not report exploitation. If `kadmind` crashes or behaves unexpectedly around password-change requests, preserve relevant service logs, core-dump metadata, authentication/audit records, and network telemetry before routine rotation removes them. Identify principals and source systems involved in the requests, isolate or rate-limit exposed password-change access as operationally appropriate, and update/restart the daemon. Patching removes the known condition but does not establish whether earlier requests caused impact; investigate the affected KDC administration environment under the incident-response process.

## Sources

- [MIT Kerberos 1.22.5 release notes][release] — 2026-12-18. Names CVE-2026-155441 and says 1.22.5 fixes the 1.22.4 `kadmind` regression that lets a password-change request trigger a free of an invalid pointer.
- [MIT krb5 1.22.5 README][readme] — calls 1.22.5 a bug-fix release following closely after 1.22.4 because of a `kadmind` regression; lists ticket 9325, “Avoid invalid free in kpasswd server.”
- [CVE List V5 record][cve-record] — published 2026-12-19 16:48:22 UTC; lists MIT krb5 1.22.4 as affected and assigns CVSS 3.1 9.9 Critical, `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`, and CWE-590. The [CVE.org record][cve] is the canonical CVE URL.
- [Upstream fixing commit][commit] — 2026-12-18 17:11:40 UTC. Separates the client KRB-PRIV encoding and constructed ciphertext response so the bailout handler safely frees the latter; states that an authenticated attacker can cause `kadmind` to free an invalid pointer in 1.22.4.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, checked 2026-12-21. CVE-2026-155441 is not listed.

[release]: https://web.mit.edu/kerberos/krb5-1.22/krb5-1.22.5.html
[readme]: https://web.mit.edu/kerberos/krb5-1.22/README-1.22.5.txt
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-155441
[cve-record]: https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/155xxx/CVE-2026-155441.json
[commit]: https://github.com/krb5/krb5/commit/7481bbaa80b6865b5af2bf6cae57bc06020826bd
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
