# FOG Project: a host token returns the domain-join password

**Last updated:** 2026-12-10 (America/New_York)

[Main guide](../black-october-2026.md#fog-project-a-host-token-returns-the-domain-join-password)

**The FOG Project rates [GHSA-666x-5fjv-v8j9](https://github.com/FOGProject/fogproject/security/advisories/GHSA-666x-5fjv-v8j9) High, CVSS 3.1 7.4.** The advisory was published 2026-11-27. The vector is `CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N`. The weakness is CWE-306. A request that knows a host's MAC address, and only while that host has an active task, gets a one-time token from `status/hostgetkey.php`. Presenting the token to `service/hostinfo.php` returns the host's Active Directory join password in plaintext and its Windows product key. The source-restriction setting `FOG_HOSTKEY_ALLOWED_SOURCES` defaults to empty, which the advisory says means unrestricted. Affected is **1.6.0.118 and earlier**. The advisory says the first fixed build is **1.6.0.119** and the first stable release that contains it is **1.6.0.158**.

**A second advisory, published the same day, is still open on 1.6.0.158.** The project rates [GHSA-q38j-qx5x-w25v](https://github.com/FOGProject/fogproject/security/advisories/GHSA-q38j-qx5x-w25v) High, CVSS 3.1 7.7, vector `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N`. A user with only the default Legacy Restricted role, which the advisory says can deploy and monitor, reads the Active Directory join password and the Windows product key. The role holds `host.view` and `report.view`, and those were enough. The advisory names five paths, including `GET /fog/host/{id}` and the Host Product Keys report. It says **1.6.0 through 1.6.0.271** are affected, which includes the stable releases 1.6.0, 1.6.0.14, and 1.6.0.158. The fix is stable **1.6.1**, released 2026-11-27, and **1.6.0.272** or later on the Patches channel. No CVE is assigned. fog-plugins **1.6.30 and earlier** return the Windows key when that plugin is installed, and **1.6.31** fixes it.

**Two further High advisories are fixed in stable 1.7.0.** [GHSA-vxpq-fhqw-cff2](https://github.com/FOGProject/fogproject/security/advisories/GHSA-vxpq-fhqw-cff2), published 2026-12-10, affects **1.6.0 through before 1.7.0**. Any logged-in user can add `sub=requestClientInfo` anywhere in the query string to bypass management-page permission checks, read settings including the storage-node MySQL password, or perform actions their role normally cannot. The advisory rates it High and proposes CVSS 3.1 8.8, `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`; no CVE is assigned. [GHSA-j6m5-cp46-2mrr](https://github.com/FOGProject/fogproject/security/advisories/GHSA-j6m5-cp46-2mrr), published 2026-12-08, affects FOG **1.6 releases**. Post-init and post-download scripts were on a writable NFS export, so any host that could reach a storage node's NFS service could alter a script that FOS subsequently runs as root. It is High, has no CVE, and needs both the FOG server fix and FOS **1.7.0**.

VulnCheck published [CVE-2026-137995](https://www.cve.org/CVERecord?id=CVE-2026-137995) the same day as the credential-read advisory and scores it **CVSS 4.0 7.0 High** and **CVSS 3.1 6.1 Medium**. The GitHub advisory still says "No known CVE." The 7.4 is the project's score. VulnCheck's lower 3.1 score is a different issuer's, not a rescore by the project. No source read for these advisories reports exploitation.

**CISA KEV:** Not listed. CVE-2026-137995 was absent from catalog 2026.12.09; the two new advisories have no CVE. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| First fixed build | version 1.6.0.119; date not stated on the advisory | The advisory names 1.6.0.158 as the first stable release that contains it. |
| **Public announcement** | **2026-11-27; time/TZ unknown** | GHSA-666x-5fjv-v8j9, CVSS 3.1 7.4. VulnCheck published CVE-2026-137995 the same day. |
| Second advisory | 2026-11-27 15:13:43 UTC | GHSA-q38j-qx5x-w25v, CVSS 3.1 7.7. A Legacy Restricted user reads the same password. Fixed in stable 1.6.1. |
| Stable 1.6.1 | 2026-11-27 18:44:52 UTC | Contains both fixes. 1.6.0.158 does not contain the second. |
| NFS-root-execution advisory | 2026-12-08 | GHSA-j6m5-cp46-2mrr. Writable NFS-host scripts can run as root in FOS. |
| Permission-bypass advisory | 2026-12-10 | GHSA-vxpq-fhqw-cff2. A logged-in user can bypass management-page permissions. |
| Stable 1.7.0 | 2026-12-10 11:55:03 UTC | First stable release with both new High-advisory fixes; use FOS 1.7.0 too. |
| **Last updated** | **2026-12-10 (America/New_York)** | 1.7.0 also preserves the prior credential fixes. |

## Detection

On the FOG server, read the installed server and FOS versions. A host that does not run FOG Project is outside these flaws. Every stable release before **1.7.0** lacks at least one of the new High-advisory fixes; the NFS finding also requires FOS 1.7.0. The token is issued only while the named host has an active task, so a server with no queued or running task is not issuing tokens at that moment. That is not a reason to skip the update: the next task opens the window, and the restriction setting defaults to empty. Reading the version changes no state. A version you cannot read is unknown, not safe.

## Remediation

1. Update the FOG server to stable **1.7.0 or later**, run the installer/schema update, and use the FOS **1.7.0** kernels and inits it pins. This is the first stable release with the two new High fixes and retains the credential fixes. An older FOS cannot post reports to a 1.7.0 server.
2. Until the upgrade, restrict NFS access to storage nodes to imaging hosts and review `<store>/dev/postinitscripts/` and `<store>/postdownloadscripts/`. After upgrading, review the scripts in the web editor: the installer imports each storage group's existing copies, including any prior tampering.
3. Treat the Active Directory join password and storage-node MySQL password as exposed where applicable. Rotate the domain-join account if an active deployment ran on 1.6.0.118 or earlier, and rotate the storage-node MySQL password if an untrusted or low-privileged FOG user could have used the permission bypass. Updates do not rotate credentials.
4. The token advisory names no configuration workaround. Setting `FOG_HOSTKEY_ALLOWED_SOURCES` is the project's own restriction, and the advisory says the default is empty.

## Verification

- The FOG server shows **1.7.0 or later** and the installed FOS release is **1.7.0**. Confirm the installer completed the schema update.
- Do not request a host token, bypass page permissions, or alter NFS-hosted scripts to test the flaws.

## Compromise response

No source read for this entry reports exploitation. If the web interface was reachable during a deployment window, rotate the domain-join account FOG used and review that account's sign-ins. If untrusted hosts could reach the storage-node NFS service, investigate post-init and post-download script history and any systems imaged from those nodes. If a low-privileged or untrusted FOG account could have used the permission bypass, rotate settings-page credentials, review privileged changes and storage-node configuration, and invalidate affected sessions. The Windows product key the original response returns is a license key, not a domain credential. Updating FOG does not rotate credentials or remove previously altered scripts.

## Sources

- [GHSA-666x-5fjv-v8j9](https://github.com/FOGProject/fogproject/security/advisories/GHSA-666x-5fjv-v8j9) — published 2026-11-27. High, CVSS 3.1 7.4, vector `CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N`. Through 1.6.0.118. First fixed build 1.6.0.119. First stable release 1.6.0.158. The page says no CVE is known. Credit leediay153.
- [CVE-2026-137995](https://www.cve.org/CVERecord?id=CVE-2026-137995) — VulnCheck, published 2026-11-27. CVSS 4.0 7.0 and CVSS 3.1 6.1. Before 1.6.0.119. CWE-306.
- [GHSA-vxpq-fhqw-cff2](https://github.com/FOGProject/fogproject/security/advisories/GHSA-vxpq-fhqw-cff2) — published 2026-12-10. High; affected >=1.6.0 and <1.7.0; fixed in 1.7.0. Any logged-in user can bypass management-page permission checks. No known CVE.
- [GHSA-j6m5-cp46-2mrr](https://github.com/FOGProject/fogproject/security/advisories/GHSA-j6m5-cp46-2mrr) — published 2026-12-08. High; FOG 1.6 releases are affected. A writable NFS share lets a host alter scripts FOS runs as root. 1.7.0 is the first stable release with the fix; it requires FOS 1.7.0. No known CVE.
- [FOG 1.7.0 release](https://github.com/FOGProject/fogproject/releases/tag/1.7.0) — published 2026-12-10. Lists both High advisories as fixed and documents the paired FOS 1.7.0 requirement.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.09. CVE-2026-137995 is not listed; the new advisories have no CVE.
