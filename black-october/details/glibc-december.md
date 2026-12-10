# glibc: December security flaws

**Last updated:** 2026-12-10 (America/New_York)

[Back to glibc summary](../black-october-2026.md#glibc-december-security-flaws) · [Changelog](../../CHANGELOG.md)

The glibc maintainer's 2026-12-08 disclosure describes three High issues with different attack conditions and fix states. [CVE-2026-136270](https://www.cve.org/CVERecord?id=CVE-2026-136270) can permit local privilege escalation through `OUTPUT_CHARSET`; [CVE-2026-146837](https://www.cve.org/CVERecord?id=CVE-2026-146837) affects message catalog loading; and [CVE-2026-146838](https://www.cve.org/CVERecord?id=CVE-2026-146838) concerns character-conversion buffer sizing. Installing a fix for one does not establish protection against the others.

**Severity:** The glibc CNA rates these CVSS 3.1 High: 136270 **7.8** (`AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`), 146837 **7.0** (`AV:L/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H`), and 146838 **7.4** (`AV:L/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`). For 146838, the [maintainer announcement][upstream] instead gives 7.4 with `AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:H/A:H` and credits Pádraig Brady; the [CNA record][cna838] credits JangJeongwon. The vector and finder conflict is unresolved; neither network reachability nor attribution should be assumed from one score. Ubuntu assigns its own **Medium priority** to 146837 and 146838, distinct from CNA CVSS.

**CISA KEV:** [CVE-2026-136270](https://www.cve.org/CVERecord?id=CVE-2026-136270), [CVE-2026-146837](https://www.cve.org/CVERecord?id=CVE-2026-146837), and [CVE-2026-146838](https://www.cve.org/CVERecord?id=CVE-2026-146838): Not listed (catalog 2026.12.09, checked 2026-12-10). Exploitation outside KEV was not independently established in this review. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Applicability](#applicability)
- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Applicability

Upstream ranges are not package patch levels: distributions backport fixes without changing the upstream version. Check each CVE against the vendor and release.

| Issue | Upstream range and conditions | Impact |
|---|---|---|
| 136270 / GLIBC-SA-2026-0033 | glibc 2.2–2.44 passes unsanitized `OUTPUT_CHARSET` to AT_SECURE programs. An attacker must influence the target environment and be able to execute standard setuid programs. | Local privilege escalation; this is not an unauthenticated remote flaw. |
| 146837 / GLIBC-SA-2026-0035 | glibc 2.0 onward: a caller of `catopen` accepts `LANG` containing `/` or equal to `..`. The attacker must control that program's `LANG` and provide a crafted catalog at an accessible location. The upstream advisory excludes setuid/setgid AT_SECURE programs from this path. | Catalog traversal can crash the program or potentially execute code with that program's privileges. |
| 146838 / GLIBC-SA-2026-0036 | glibc 2.0–2.44 incorrectly sets `MB_CUR_MAX` for CP1255. A program must use `wcrtomb` or `wcsrtombs` and size its output buffer using that value. CP1255 is used only by `yi_US`; CP1258 also has the defect but no locale supports it. | Potential buffer overflow and memory corruption; real exposure depends on application inputs and locale. |

The same disclosure includes [CVE-2026-145112](https://www.cve.org/CVERecord?id=CVE-2026-145112), a separate allocation-failure regex double-free rated 3.7 Low by glibc, below this guide's High threshold. The announcement gives no fix commit for it; it is distinct from [CVE-2026-100290](https://www.cve.org/CVERecord?id=CVE-2026-100290) in Ubuntu's USN.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Private discovery/report | Unknown | The reviewed disclosure does not establish dates. |
| Public disclosure | 2026-12-08 12:29:27 EST (UTC−05:00) | [Maintainer announcement][upstream] covers all three. |
| Upstream fixes identified | By 2026-12-08; time/TZ unknown | Announcement identifies commits [360590d3b233][fix270] for 136270 and [622b721b2376][fix838] for 146838, each labeled 2.45. It lists no fix commit or fixed release for 146837. The label alone does not establish that 2.45 has been released. |
| Ubuntu security notice | 2026-12-08; time/TZ unknown | [USN-9730-1][usn] lists fixed packages for 136270, not 146837 or 146838. |
| Distribution status checked | 2026-12-10; time/TZ unknown | Debian reports the 136270 fixes and affected versions below; Ubuntu lists the other two as needing evaluation. |

## Detection

1. Inventory hosts, containers, base images, embedded copies and statically linked applications separately. For Debian/Ubuntu, read `/etc/os-release` and run `dpkg-query -W -f='${Package} ${Version}\n' libc6` in each relevant environment. On RPM systems, `rpm -q glibc` gives the installed package revision. These are read-only inventory checks, not vulnerability tests; missing tools or inaccessible images mean unknown. Match the exact release, architecture and package revision to its vendor's CVE tracker rather than relying on `ldd --version` alone.
2. For 136270, identify where untrusted local users can run setuid programs and influence their environment. Review privilege boundaries and service launch configurations; mere presence of glibc does not prove reachable escalation.
3. For 146837, inspect application code and service launch configuration for `catopen` and attacker-controlled `LANG`, plus catalog directory permissions. Static inspection or package presence alone cannot prove runtime reachability. Avoid printing full process environments, which may contain secrets.
4. For 146838, inspect installed and configured locales (for example, `locale -a` and service configuration) and application use of the conversion functions and `MB_CUR_MAX`. A locale listing is not proof of runtime usage, and missing locale information does not establish safety. Inspect other locale selection mechanisms and bundled libc copies as well.
5. Review existing authentication, privileged execution, service and file-integrity logs for anomalous local program execution, unexpected locale/environment changes, untrusted message catalogs, crashes or changes to privileged files. These are investigative leads, not CVE-specific signatures; absence of logs or indicators cannot rule out compromise. Do not execute exploit payloads to check production systems.

## Remediation

Prioritize 136270 on systems where untrusted users can execute setuid programs. Apply vendor security updates using the supported package manager and repository, and check the other two CVEs independently. Restart affected services and processes or reboot under an operational change plan; running processes can retain the old library. Rebuild and redeploy images and replace embedded or statically linked copies where applicable. Test compatibility and retain a known-good recovery path; rolling back to a vulnerable package restores risk.

| Distribution and release | 136270 fixed revision / status | 146837 and 146838 status |
|---|---|---|
| Ubuntu 26.10 / 26.04 / 24.04 / 22.04 | `libc6` respectively `2.44-1ubuntu2.2`, `2.43-2ubuntu2.8`, `2.39-0ubuntu8.13`, `2.35-0ubuntu3.19` ([USN-9730-1][usn]). | Needs evaluation in Ubuntu's [146837][u837] and [146838][u838] trackers; the USN does not list them. |
| Ubuntu 20.04 / 18.04 / 16.04 | Needs evaluation in [136270 tracker][u270]. | Needs evaluation in both trackers. Evaluation is not a determination of affectedness or an available fix. |
| Debian bookworm security / trixie security / sid | Source revisions `2.36-9+deb12u15` / `2.41-12+deb13u6` / `2.43-9` marked fixed; bookworm [DLA-4975-1](https://security-tracker.debian.org/tracker/DLA-4975-1), trixie [DSA-6693-1](https://security-tracker.debian.org/tracker/DSA-6693-1) ([tracker][d270]). | Those exact revisions are marked vulnerable for both [146837][d837] and [146838][d838]; unstable is unfixed and trixie has a no-DSA/minor note. |
| Debian forky | `2.43-8` marked vulnerable. | `2.43-8` marked vulnerable for both. |

For other distributions and branches, including Red Hat and SUSE, a fixed package was not established in this review: consult the relevant vendor's per-CVE status. Upstream provides the two commits above for 136270 and 146838; the disclosure does not identify an upstream fix for 146837. Do not infer a 146837 fix from the 2.45 label or a 136270 package update.

Until fixes are available, reduce exposure through defense in depth: restrict untrusted local access and unnecessary setuid execution; do not pass untrusted locale variables or catalogs to services; use trusted, read-only catalog locations and a controlled `LANG`; and avoid the affected `yi_US`/CP1255 locale in susceptible applications where operationally feasible. These are operational mitigations, not demonstrated complete fixes. Test changes and do not remove system-wide locales or privileges blindly.

## Verification

Re-query the installed package revision and vendor tracker for **each** CVE after updating; verify the selected security repository and architecture. Confirm service restarts or reboot and that deployed container/image digests and running instances correspond to rebuilt images. For critical long-running processes, authorized operators can inspect `/proc/<pid>/maps` for libc mappings and deleted old files; restricted access or absence of a deleted mapping is not proof of a fixed library, especially for static or bundled copies. Confirm the package or image provenance and restart state as well.

Run ordinary application health checks, expected local authentication and benign locale/message rendering tests, without attacker-controlled catalogs or exploit inputs. Verify that intended access restrictions and locale settings are in effect. Document CVEs still awaiting vendor evaluation or a fix; a functional test does not prove the memory flaws are absent.

## Compromise response

If suspicious activity is found, isolate affected systems proportionately while preserving volatile evidence and logs. Investigate the relevant process, execution identity, environment-handling configuration, catalog locations, privilege changes, files and persistence mechanisms, and assess potentially exposed credentials and data. Preserve evidence securely and follow the organization's incident response process. Patch or rebuild from trusted images, rotate credentials when exposure is suspected, and monitor for recurrence; installing a package alone does not remove an existing attacker foothold.

## Sources

- [glibc maintainer disclosure: GLIBC-SA-2026-0033–0036][upstream]; [fix for 136270][fix270]; [fix for 146838][fix838].
- GNU C Library CNA records: [136270](https://www.cve.org/CVERecord?id=CVE-2026-136270), [146837](https://www.cve.org/CVERecord?id=CVE-2026-146837), [146838][cna838].
- Ubuntu: [USN-9730-1][usn], [136270][u270], [146837][u837], [146838][u838].
- Debian security trackers: [136270][d270], [146837][d837], [146838][d838].
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).

[upstream]: https://www.openwall.com/lists/oss-security/2026/12/08/8
[fix270]: https://sourceware.org/git/?p=glibc.git;a=commitdiff;h=360590d3b2339f1418e82806c334a3dffc7313e7
[fix838]: https://sourceware.org/git/?p=glibc.git;a=commitdiff;h=622b721b2376ca512bcc4e671c26f1de9555d9a8
[cna838]: https://www.cve.org/CVERecord?id=CVE-2026-146838
[usn]: https://ubuntu.com/security/notices/USN-9730-1
[u270]: https://ubuntu.com/security/CVE-2026-136270
[u837]: https://ubuntu.com/security/CVE-2026-146837
[u838]: https://ubuntu.com/security/CVE-2026-146838
[d270]: https://security-tracker.debian.org/tracker/CVE-2026-136270
[d837]: https://security-tracker.debian.org/tracker/CVE-2026-146837
[d838]: https://security-tracker.debian.org/tracker/CVE-2026-146838
