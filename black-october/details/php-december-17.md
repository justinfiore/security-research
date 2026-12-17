# PHP: the December 17 security releases

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-17 at 14:00 UTC, PHP released **8.2.37, 8.3.38, 8.4.29, 8.5.14, and 8.6.1**. PHP's December 16 advance notice correctly said the release would affect every supported branch and that the highest severity would be Critical; the release fixes **15 disclosed CVEs**, five Critical. The November 19 builds (**8.2.36, 8.3.37, 8.4.28, 8.5.13, and 8.6.0**) do not contain these fixes. This is not a new [PHP2Shell](php2shell.md).

Every record below says the affected branches are **before 8.2.37**, **8.3.0 through 8.3.37**, **8.4.0 through 8.4.28**, **8.5.0 through 8.5.13**, and **8.6.0**. The fixed branches are therefore **8.2.37, 8.3.38, 8.4.29, 8.5.14, and 8.6.1**. PHP 8.1 and earlier are end of life and receive no upstream December 17 build.

| CVE | Component and risk |
| --- | --- |
| [CVE-2026-128988][cve128988] | **Standard shell escaping — Critical, 9.2.** `escapeshellcmd()`, `escapeshellarg()`, and `mail()`'s fifth argument can leave a shell metacharacter unescaped when PHP and the shell use a legacy multibyte locale/code page such as GBK, GB18030, Big5, or Shift_JIS. Request-controlled data can then execute commands as the PHP process. |
| [CVE-2026-151070][cve151070] | **mysqlnd — Critical, 9.3.** On a `gb18030` connection, a malformed lead byte can bypass `mysqli_real_escape_string()`, `PDO::quote()`, or the default PDO MySQL emulated prepare, permitting SQL injection. Server-side prepared statements and other connection character sets are outside the stated condition. |
| [CVE-2026-151113][cve151113] | **Apache module — Critical, 9.2.** An internal redirect while `apache2handler` still handles a request can free state the outer request uses. A PHP-backed local `ErrorDocument 400` makes a malformed chunked multipart request a remote trigger; it can crash a worker and may permit code execution. PHP-FPM and PHP-CGI are not affected. |
| [CVE-2026-150630][cve150630] | **Apache module — Critical, 9.2.** An include through `virtual()` or SSI that aborts can leave the VM state invalid while the including script continues. A caller able to abort it may crash the worker, disclose process memory, or execute code as the Apache worker. PHP-FPM and PHP-CGI are not affected. |
| [CVE-2026-150691][cve150691] | **OPcache JIT — Critical, 9.2.** If a process dies during JIT compilation, shared memory can retain stale pointers for other FPM or Apache workers, causing crashes or possible memory corruption/code execution. JIT is off by default and the record says an attacker cannot directly terminate the process. |
| [CVE-2024-8928][cve20248928] | **CGI, FPM, LiteSpeed request shutdown — High, 8.7.** A failed request startup can leave upload and buffered-request temporary files behind. Repeated requests can exhaust disk space or inodes; uploads need `file_uploads`, which is enabled by default. |
| [CVE-2026-150185][cve150185] | **Standard shell escaping — High, 8.7.** On ZTS builds, an incomplete multibyte argument to `escapeshellarg()` or `escapeshellcmd()` can leave conversion state for the next request and hang worker threads. Non-thread-safe glibc builds are not affected. |
| [CVE-2026-150739][cve150739] | **Date — High, 8.2.** A request-controlled end timestamp passed to `DateTimeZone::getTransitions()` or `timezone_transitions_get()` can make PHP iterate or allocate for hours. Calls with no arguments are not affected; the record says only availability is affected. |
| [CVE-2026-151083][cve151083] | **mysqlnd — Medium, 6.9.** A malicious or impersonated MySQL server can make mysqli/PDO_MySQL read past short greeting or column-definition packets, disclosing limited stale memory from the client; it does not write memory. |
| [CVE-2026-151112][cve151112] | **PDO Firebird — Medium, 6.9.** A malicious or impersonated Firebird server can cause a short/failed BLOB read to return stale heap data. Disclosure requires the application to send that returned value somewhere the attacker can read. |
| [CVE-2026-151055][cve151055] | **SOAP — Medium, 6.9.** A self-referential top-level WSDL `xsd:attribute` can recurse until the native stack is exhausted. It requires an application to load an attacker-controlled WSDL through `SoapClient` or `SoapServer`. |
| [CVE-2026-151056][cve151056] | **SOAP — Medium, 6.9.** Recursive or long WSDL `xsd:group`/`xsd:attributeGroup` references can exhaust the native stack when an application loads an attacker-controlled WSDL. |
| [CVE-2026-150690][cve150690] | **OPcache shared cache — Medium, 6.3.** Concurrent loads/changes can expose a partly initialized cache entry or mismatched data pointer and flag. Concurrent requests while uncached scripts load can crash workers, and a bad alias chain can make requests fail until the cache is cleared. |
| [CVE-2026-150728][cve150728] | **Session files handler — Medium, 6.3.** With non-default `session.use_strict_mode=1`, traversal in a supplied session ID can reveal whether a PHP-accessible path exists. It requires a known traversable `sess_` directory under session storage; it does not disclose file contents. |
| [CVE-2026-150387][cve150387] | **PHP-FPM sample status page — Medium, 5.3.** `status.html` inserts JSON status values as HTML. An attacker can put markup in a worker scoreboard entry that executes when an operator serves the sample page and loads status data; neither the page nor status endpoint is enabled by default. |

**CISA KEV:** Not listed (catalog 2026.12.16, checked 2026-12-17) for any CVE in this table. PHP has not reported exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Advance notice | 2026-12-16 18:30:14 UTC | PHP scheduled the releases for 2026-12-17, 14:00–14:30 UTC; every supported version was affected and the highest severity was Critical. It said the Critical conditions were non-default or uncommon. [PHP archive][advance-notice] |
| **Public release and fixes** | **2026-12-17 14:00 UTC** | PHP released 8.2.37, 8.3.38, 8.4.29, 8.5.14, and 8.6.1; its five changelog sections name the same 15 CVEs. [PHP release][release] · [PHP 8 changelog][changelog] |
| **Last updated** | **2026-12-17 (America/New_York)** | Replaced the advance notice with the released versions, changelog CVEs, CNA-record conditions, and KEV status. |

## Detection

1. Inventory the PHP runtime serving each application, not only an administrator's CLI binary. Record the SAPI, package source, version, FPM pool or web-server integration, and container/image digest where applicable.
2. A web runtime below **8.2.37**, **8.3.38**, **8.4.29**, **8.5.14**, or **8.6.1** on its respective branch is affected unless the package vendor documents a backport. PHP 8.1 and older need a supported-platform migration or an explicit vendor backport; they have no new upstream build.
3. Identify the specific exposure conditions while upgrading: `apache2handler` and PHP-backed Apache error documents/SSI or `virtual()` includes; JIT; ZTS plus multibyte locales; mysqlnd `gb18030`; PDO Firebird; SOAP clients/servers that load untrusted WSDLs; request-controlled timezone ranges; file-backed strict sessions; PHP-FPM's sample `status.html`; and deployments that can concurrently load previously uncached scripts.
4. Check the runtime configuration and application code without sending malformed multipart data, hostile WSDLs, traversal session IDs, or shell/SQL payloads. A condition not being present can reduce immediate exposure but does not make an old supported-branch build patched.

## Remediation

1. Upgrade to **8.2.37, 8.3.38, 8.4.29, 8.5.14, or 8.6.1** on the branch in use, or install the distribution's documented backport, then restart every PHP worker and redeploy immutable images. This is the complete remediation for all 15 rows.
2. Do not wait on configuration changes for an upgrade. Until it is complete, use a C or UTF-8 locale and do not pass request data to shell-escaping functions or `mail()`'s fifth argument; explicitly use `utf8mb4` for MySQL connections or server-side prepared statements instead of mysqlnd escaping on `gb18030`; and disable JIT (`opcache.jit=disable` or `opcache.jit_buffer_size=0`) where operationally acceptable.
3. For Apache module deployments, move to PHP-FPM where feasible and do not use PHP-backed `ErrorDocument` pages or `virtual()`/SSI PHP includes as a substitute for the patch. For SOAP, do not load WSDLs from untrusted locations. Keep FPM's sample `status.html` unserved, and limit the status endpoint to administrators.
4. After remediation, remove temporary mitigations only after a deliberate review. Updating closes the disclosed paths; it does not establish that earlier requests did not exploit an exposed application.

## Verification

- Confirm the **running web runtime** or its vendor package advisory reaches the fixed build/backport for the branch, rather than checking only the CLI binary.
- Restart or redeploy every PHP worker. For OPcache/JIT deployments, clear stale shared cache state as part of the restart, then confirm ordinary application health checks pass.
- Confirm that package-managed and containerized copies serving production traffic, including Apache modules and FPM pools, were updated. Do not probe the vulnerabilities to test the result.

## Compromise response

PHP has not reported exploitation of this release. If an exposed application used the relevant component and condition before remediation, preserve web, PHP, database, authentication, and deployment logs under the organization's retention policy. Investigate unexpected PHP/Apache worker crashes or restarts, FPM/CGI/LiteSpeed temporary-file growth, anomalous database queries, and unexpected processes as leads, not proof. The upgrade closes the disclosed path; it cannot establish that no command, SQL query, memory disclosure, or availability attack occurred earlier.

## Sources

- [PHP December 17 release announcement][release] — immediate availability of the five fixed versions and links to each branch's changelog.
- [PHP December 16 advance notice][advance-notice] — all supported branches, Critical highest severity, the non-default/uncommon Critical condition, and the published release window.
- [PHP 8 changelog][changelog] — fresh-read sections [8.2.37](https://www.php.net/ChangeLog-8.php#8.2.37), [8.3.38](https://www.php.net/ChangeLog-8.php#8.3.38), [8.4.29](https://www.php.net/ChangeLog-8.php#8.4.29), [8.5.14](https://www.php.net/ChangeLog-8.php#8.5.14), and [8.6.1](https://www.php.net/ChangeLog-8.php#8.6.1); each names the GHSA and CVE fixes.
- PHP Group CNA records: [CVE-2024-8928][cve20248928], [CVE-2026-128988][cve128988], [CVE-2026-150185][cve150185], [CVE-2026-150387][cve150387], [CVE-2026-150630][cve150630], [CVE-2026-150690][cve150690], [CVE-2026-150691][cve150691], [CVE-2026-150728][cve150728], [CVE-2026-150739][cve150739], [CVE-2026-151055][cve151055], [CVE-2026-151056][cve151056], [CVE-2026-151070][cve151070], [CVE-2026-151083][cve151083], [CVE-2026-151112][cve151112], and [CVE-2026-151113][cve151113] — component conditions, CVSS 4.0 ratings, and affected/fixed branch ranges.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, checked 2026-12-17; none of these CVEs is listed.

[release]: https://www.php.net/archive/2026.php#2026-12-17-1
[advance-notice]: https://www.php.net/archive/2026.php#2026-12-16-1
[changelog]: https://www.php.net/ChangeLog-8.php
[cve20248928]: https://www.cve.org/CVERecord?id=CVE-2024-8928
[cve128988]: https://www.cve.org/CVERecord?id=CVE-2026-128988
[cve150185]: https://www.cve.org/CVERecord?id=CVE-2026-150185
[cve150387]: https://www.cve.org/CVERecord?id=CVE-2026-150387
[cve150630]: https://www.cve.org/CVERecord?id=CVE-2026-150630
[cve150690]: https://www.cve.org/CVERecord?id=CVE-2026-150690
[cve150691]: https://www.cve.org/CVERecord?id=CVE-2026-150691
[cve150728]: https://www.cve.org/CVERecord?id=CVE-2026-150728
[cve150739]: https://www.cve.org/CVERecord?id=CVE-2026-150739
[cve151055]: https://www.cve.org/CVERecord?id=CVE-2026-151055
[cve151056]: https://www.cve.org/CVERecord?id=CVE-2026-151056
[cve151070]: https://www.cve.org/CVERecord?id=CVE-2026-151070
[cve151083]: https://www.cve.org/CVERecord?id=CVE-2026-151083
[cve151112]: https://www.cve.org/CVERecord?id=CVE-2026-151112
[cve151113]: https://www.cve.org/CVERecord?id=CVE-2026-151113
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
