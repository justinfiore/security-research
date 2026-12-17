# GitLab and Ruby: detection and remediation

**Last updated:** 2026-12-17 (America/New_York)

[Main GitLab/Ruby summary](../black-october-2026.md#3-gitlab-and-ruby-regex-compilation-becomes-code-execution) · [Changelog](../../CHANGELOG.md)

The principal GitLab issues **[CVE-2026-97229](https://www.cve.org/CVERecord?id=CVE-2026-97229)** and **[CVE-2026-110264](https://www.cve.org/CVERecord?id=CVE-2026-110264)** are **Critical, CVSS 3.1 10.0**: attacker-controlled regex compilation can lead to unauthenticated server-side code execution under the vendor's described conditions. The same maintenance window should cover **[CVE-2026-15723](https://www.cve.org/CVERecord?id=CVE-2026-15723)** (account takeover, High 8.2), **[CVE-2026-112212](https://www.cve.org/CVERecord?id=CVE-2026-112212)** (OAuth/OIDC cache poisoning, High 7.5), and **[CVE-2026-151084](https://www.cve.org/CVERecord?id=CVE-2026-151084)** (ExifTool, **Critical according to GitLab**; neither GitLab nor the CVE record supplies a CVSS score). CVE-2026-151084 evaluates Perl from a specially crafted JSON object in image metadata when copying tags; GitLab says this could result in code execution under certain conditions. Ruby's underlying fixes also cover related GitLab-assigned CVEs; this is not a reason to count the same engine flaw twice.

**CISA KEV:** [CVE-2026-97229](https://www.cve.org/CVERecord?id=CVE-2026-97229) is listed — added 2026-10-29, federal due date 2026-11-01. [CVE-2026-110264](https://www.cve.org/CVERecord?id=CVE-2026-110264), [CVE-2026-15723](https://www.cve.org/CVERecord?id=CVE-2026-15723), [CVE-2026-112212](https://www.cve.org/CVERecord?id=CVE-2026-112212), and [CVE-2026-151084](https://www.cve.org/CVERecord?id=CVE-2026-151084) are not listed (catalog 2026.12.16, checked 2026-12-17). CISA listing establishes active exploitation of CVE-2026-97229. GitLab's notice and the CVE record do not report exploitation of CVE-2026-151084; its absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Establish deployment and affected ranges](#establish-deployment-and-affected-ranges)
  - [Use GitLab's threat detections](#use-gitlabs-threat-detections)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and evidence |
|---|---|
| Private discovery/reports | Exact dates not established by the release notices; GitLab credits its bug bounty reporters and internal research separately |
| CVE-2026-97229 announcement and patches | 2026-10-12: [GitLab 19.4.2 / 19.3.5 / 19.2.8](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-4-2-released/) |
| CVE-2026-110264 and identity-flaw announcement/patches | 2026-10-21: [GitLab 19.5.1 / 19.4.3 / 19.3.6](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-5-1-released/); additional RCE backports listed below |
| Partial upstream Ruby fix | 2026-10-22: Ruby 4.0.8; not sufficient for the complete set |
| Upstream Ruby complete fix set | 2026-10-23 (source date): [Ruby 4.0.9 / 3.4.12 / 3.3.13](https://www.ruby-lang.org/en/news/2026/10/23/regexp-fixes-for-gitlab-cves/) |
| CISA KEV addition for CVE-2026-97229 | 2026-10-29; time/TZ unknown | CISA reports reliable evidence of active exploitation; federal due date 2026-11-01. [KEV][kev] |
| Public exploit module | 2026-10-30 17:44:08 UTC | Metasploit pull 22017 merged a module for CVE-2026-97229. It needs a planted CI configuration (credentials, or self-registration plus project creation), then an unauthenticated CI lint compile, and runs as the GitLab `git` account on affected CE/EE Linux amd64 images. Each attempt allocates slightly more than 2 GiB and crashes a Puma worker. [Pull 22017][msf] |
| Alpine Linux incident | 2026-10-20 through 2026-10-28 | A new account sent crafted CI configurations at gitlab.alpinelinux.org, then on 19.3.4, on October 20 and 21. Workers crashed 8 times; 4 attempts got partway through and failed at the next step. Alpine found no evidence the attacker ran code, and no tampering of aports, packages, or the October 21 releases (3.21.9, 3.22.7, 3.23.7, 3.24.3). Signing keys are not stored on that server. It rebuilt the instance on October 28, reset every password, and replaced GitLab's secret keys. GitLab reopened October 29 on 19.3.7. [Alpine post][alpine] |
| CVE-2026-151084 publication | 2026-12-13 | CPAN Security Group published the Image::ExifTool CVE record. [CVE record](https://www.cve.org/CVERecord?id=CVE-2026-151084) |
| CVE-2026-151084 GitLab announcement and patches | 2026-12-15 | GitLab released the ad-hoc Critical patch versions 19.6.4, 19.5.11 and 19.4.13. [GitLab 19.6.4](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-4-released/) |

The Ruby notice explains that 4.0.9 completes the repeat-ID overflow fix; 4.0.8 addressed a different compiled-pattern overflow. GitLab can ship a patched bundled Ruby before a corresponding upstream Ruby release. Do not infer its fix state solely from the base interpreter version.

## Detection

### Establish deployment and affected ranges

Use the instance Help page, or the [inventory script](../stack-inventory.sh) on a trusted Linux-package installation, with an absolute script path:

```sh
sudo sh /path/to/black-october/stack-inventory.sh gitlab
```

Record GitLab edition/version, packaging method, node roles and exposed interfaces. For source/Helm installations inspect deployed artifacts rather than assuming the host package manager represents every component.

- **97229:** GitLab 19.2 before 19.2.8; 19.3 before 19.3.5; 19.4 before 19.4.2. CI configuration containing attacker-controlled regex is relevant.
- **110264:** broader range beginning at GitLab 7.0, with fixed boundaries **18.11.13 / 19.0.10 / 19.1.9 / 19.2.9 / 19.3.6 / 19.4.3 / 19.5.1**. A successful October 12 update does not settle it.
- **15723:** versions from 10.1 before supported fixes 19.3.6 / 19.4.3 / 19.5.1, with **both OmniAuth SAML and LDAP auto-linking enabled**. Audit identity linking and email lookup configuration without exporting secrets.
- **112212:** versions from 18.3 before the same supported fixes. Review GitLab's OAuth/OIDC discovery endpoints, the reverse proxy/shared cache, and the endpoint URLs consumers receive. Do not assume this only affects GitLab configured as an external OIDC client.
- **151084 (GitLab: Critical):** GitLab CE/EE versions from 18.7.0 before 19.4.13; 19.5 before 19.5.11; and 19.6 before 19.6.4. The fixed self-managed release floors are therefore **19.4.13 / 19.5.11 / 19.6.4**. The affected ExifTool range is 13.20 before 13.68. The vulnerable operation copies tags from image metadata containing a specially crafted JSON object, which can evaluate Perl; GitLab states that this could result in code execution under certain conditions. For a self-compiled GitLab installation, establish the system ExifTool version as well as the GitLab version: it must use **ExifTool 13.68 or later**.

For separately deployed Ruby apps, run `sh stack-inventory.sh ruby` from `black-october/` using the application's runtime. Trace attacker-controlled strings into `Regexp.new`, `Regexp.compile`, `Regexp.union`, or interpolation into regex literals. Matching untrusted text against fixed developer-written patterns is not the prerequisite for these compilation bugs.

### Use GitLab's threat detections

The [October 12 notice](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-4-2-released/) links six detections: Onigmo native worker crash, GraphQL CI lint hostile regex, oversized non-ASCII CI regex paths, regex guard rejection, CI lint Workhorse worker crash, and scripted-client error bursts. The [October 21 notice](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-5-1-released/) links Onigmo native worker crash and Org-mode render error burst detections. For CVE-2026-151084, GitLab provides the [Workhorse ExifTool strip Perl error](https://gitlab.com/gitlab-security-oss/tldr/-/blob/main/Detections/platforms/GitLab/Vulnerability%20Detections/workhorse_exiftool_strip_perl_error.md) detection for self-managed instances. It looks for Workhorse `exiftool command failed` or `preStripExif command failed` events whose `stderr` holds a Perl error from ExifTool; correlate hits by `correlation_id` with the related Workhorse and Rails authorization logs. The vendor notes that a no-error attempt can look like an ordinary upload, so no alert is not clearance.

Import the vendor's current queries/rules into the relevant log platform after checking prerequisites and field mappings. Correlate Puma/Sidekiq/native crash evidence with Rails/Workhorse requests, CI configuration changes, request IDs and actor/source context. Keep the raw evidence; do not turn a native crash alone into a confirmed RCE verdict. Investigate repeated rejections even on a patched system as possible attempts, not proof of successful compromise.

Review authentication/audit logs for unexpected LDAP account linking, session activity, changed OAuth applications and unauthorized access. Compare cached discovery issuer/endpoint URLs with the intended GitLab origin and proxy configuration. No alerts is inconclusive when logging is disabled, rotated or incomplete.

## Remediation

1. Back up GitLab data, configuration and secrets securely and verify the restore procedure. Preserve evidence first if compromise is suspected. Follow [required upgrade stops](https://docs.gitlab.com/update/upgrade_paths/) for the actual starting version; do not jump blindly from an old release.
2. Prefer **19.4.13 / 19.5.11 / 19.6.4 or a later supported patch**. GitLab released these ad-hoc Critical patches on December 15, 2026, and strongly recommends that all affected self-managed installations upgrade immediately. They update bundled ExifTool to 13.68 and harden GitLab's ExifTool arguments. Official GitLab Linux packages and container images include the patched ExifTool; self-compiled installations must upgrade GitLab and use system ExifTool 13.68 or later. The December 9 release backports the bundled Git fix for [CVE-2026-105437](https://www.cve.org/CVERecord?id=CVE-2026-105437) to 19.2.11, 19.1.11, 19.0.12, and 18.11.15, and the Ruby fixes to 19.3.10, 19.2.11, 19.1.11, 19.0.12, and 18.11.15. Those older lines still do not get the new NGINX update. **19.4.10 / 19.5.8 / 19.6.1**, released November 20, remain the floor for [CVE-2026-132825](https://www.cve.org/CVERecord?id=CVE-2026-132825), a heap overflow in string case conversion. The Ruby security team rates [GHSA-34m4-m9fh-gqp5](https://github.com/ruby/ruby/security/advisories/GHSA-34m4-m9fh-gqp5) Critical, and MITRE rates the same CVE CVSS 3.1 7.4 High. GitLab says the two scores disagree and takes the upstream Critical. Affected is everything before 19.4.10, 19.5 before 19.5.8, and 19.6 before 19.6.1, so the November 16 builds, **19.3.9 / 19.4.8 / 19.5.6**, do not contain it. Those November 16 builds remain the floor for the issues they fixed: [CVE-2026-105739](https://www.cve.org/CVERecord?id=CVE-2026-105739) and [CVE-2026-108153](https://www.cve.org/CVERecord?id=CVE-2026-108153), both CVSS 3.1 8.7, [CVE-2026-18241](https://www.cve.org/CVERecord?id=CVE-2026-18241) at 8.2, and [CVE-2026-97187](https://www.cve.org/CVERecord?id=CVE-2026-97187) at 7.6. The November 10 builds, 19.3.8 / 19.4.6 / 19.5.4, remain the regex floors plus GitLab's update of the bundled Git for CVE-2026-105437, which GitLab rates Critical: a heap overflow in `git` can run a command in the Gitaly environment. The regex floors themselves are still 19.3.6 / 19.4.3 / 19.5.1. A self-compiled install has to rebuild Ruby at **3.3.14 or 3.4.13** (or later in that minor line) and rebuild the Git that `git.bin_path` points at. Official packages already include the patched Ruby. GitLab.com and GitLab Dedicated are already patched. [GitLab 19.6.3](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-3-released/).
3. Follow package/source/Helm-specific upgrade instructions for every node. The December 15 releases add no new migrations and should not require downtime for multi-node deployments, but Omnibus packages stop, run migrations, and start by default; follow GitLab's documented zero-downtime procedure where required. Do not revert binaries over an upgraded database without a supported restore plan.
4. For non-GitLab Ruby apps, install **3.3.14 / 3.4.13 / 4.0.10** or later supported releases, rebuild images and restart app/worker processes. Those builds also fix the [November 19 set](ruby-november.md). 3.3.13, 3.4.12, and 4.0.9 fix the October set and leave the November one. The October Ruby advisory recommends avoiding compilation of untrusted patterns if an update cannot be applied. `Regexp.timeout` and pattern-length limits are not reliable mitigations.
5. **A GitLab version number is not enough when you supply the Ruby.** Alpine's move from 19.3.4 to 19.3.6 on October 22 left CVE-2026-97229 in place: the fix is a patch GitLab applies only inside its own packages, and Alpine's image used stock Ruby. The `alpinelinux/gitlab:19.3.6` image published on October 27 contains Ruby 3.3.13; any 19.3.6 image pulled before that date, and every older tag, does not. If you build GitLab from source or in your own container, install Ruby 3.3.14, 3.4.13, or 4.0.10 or later and rebuild the image. 3.3.13, 3.4.12, and 4.0.9 fix the October set and leave the November 19 set. [Alpine's account][alpine].
6. If GitLab cannot be patched promptly, restrict untrusted access while arranging the vendor-supported update. Disabling a single CI screen is not proof that every vulnerable compilation path is blocked. Treat SAML/LDAP configuration changes as an availability-sensitive temporary control, not a blanket RCE fix.

## Verification

- Verify each deployed GitLab node's version and bundled fix evidence, migrations/health checks, background jobs and representative normal repository/CI activity. For self-compiled installations, also verify the system ExifTool is 13.68 or later.
- Confirm SAML/LDAP sign-in and existing account mappings with approved test accounts; check that discovery documents advertise only expected endpoints after the supported upgrade/cache refresh procedure.
- Verify separately deployed Ruby processes actually restarted with the new runtime. Use benign regex compilation and job smoke tests, not hostile patterns on production.
- Re-run vendor threat queries against retained historical logs. A patched process and healthy test pipeline do not establish that older CI secrets were never accessed.

## Compromise response

Restrict access, preserve logs/configuration and snapshots, then investigate repository/CI configuration changes, users and administrator permissions, access/deploy/runner tokens, OAuth applications, webhooks and outbound integrations. Rebuild compromised hosts and revoke reachable credentials from a clean system. Review downstream deployments built during the exposure window: a stolen pipeline credential or altered artifact can outlive the GitLab patch. Coordinate session invalidation and identity-provider investigation for takeover evidence.

## Sources

- [GitLab October 12 advisory and six detections](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-4-2-released/)
- [GitLab October 21 advisory, affected ranges, detections and migration notes](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-5-1-released/)
- [GitLab December 9 patch release: 19.6.3 / 19.5.10 / 19.4.12](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-3-released/)
- [GitLab December 15 Critical patch release: 19.6.4 / 19.5.11 / 19.4.13](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-4-released/): CVE-2026-151084 severity, affected and fixed versions, detection, remediation, and upgrade notes
- [CVE-2026-151084 record](https://www.cve.org/CVERecord?id=CVE-2026-151084): affected Image::ExifTool range and code-evaluation conditions
- [Ruby fix matrix and exposure conditions](https://www.ruby-lang.org/en/news/2026/10/23/regexp-fixes-for-gitlab-cves/)
- [GitLab upgrade paths](https://docs.gitlab.com/update/upgrade_paths/)
- [Metasploit pull 22017][msf], merged 2026-10-30: public module for CVE-2026-97229. Fixed versions are unchanged.
- [Alpine Linux, GitLab security incident][alpine], posted 2026-10-28 and updated 2026-10-30: attempted exploitation of CVE-2026-97229, a custom image that stayed vulnerable on 19.3.6, and the rebuild. Alpine says it found no tampering of packages or releases and cannot rule code execution out.

[msf]: https://github.com/rapid7/metasploit-framework/pull/22017
[alpine]: https://alpinelinux.org/posts/GitLab-security-incident-CVE-2026-97229.html
