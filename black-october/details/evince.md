# Evince: a malicious link injects arguments

**Last updated:** 2026-12-17 (America/New_York)

[Main Evince summary](../black-october-2026.md#evince-a-malicious-link-injects-arguments) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Red Hat, the CNA, rates [CVE-2026-151237](https://www.cve.org/CVERecord?id=CVE-2026-151237) **CVSS 3.1 7.8 High** (`CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H`). This is an incomplete fix for [CVE-2026-46529](https://www.cve.org/CVERecord?id=CVE-2026-46529): although Evince quoted document-controlled values passed to `ev_spawn()`, `g_app_info_create_from_commandline()` expands desktop-entry field codes such as `%f` before splitting arguments, including inside quotes.

A crafted document can make a document path containing spaces split into additional arguments when the user clicks a malicious link. Red Hat says this can inject arguments into a spawned Evince process and lead to code execution as the user; its example is `--gtk-module` on GTK3. Exploitation requires a user to open the crafted document, click the link, and typically use a document path with spaces. The affected component is the Evince shell path that constructs arguments for `ev_spawn()`, not merely any application that displays a PDF.

GNOME's upstream **Evince 48.5** release notes identify the fix: escaping field codes in arguments passed to `ev_spawn()`. The corresponding upstream commit escapes `%` after shell quoting, so GLib does not expand it before argument splitting. Treat upstream versions before 48.5 as affected unless the distribution documents a backport of that change; a distribution's older-looking version string alone is not sufficient to determine status.

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private report | Unknown | The reviewed Red Hat advisory and GNOME sources do not establish a private-report date. |
| Upstream fix committed | 2026-11-15 14:02:35 UTC−03:00 | GNOME commit `cf6dfa30d54b90af03a8fa52481efe792ea0bfd1`, “Escape field codes in the arguments passed to ev_spawn.” [Fix][fix] |
| Evince 48.5 published | 2026-11-16 04:09; timezone unknown | GNOME's source index timestamps the 48.5 archive and release notes; the notes list the field-code escaping fix. [Release index][release-index] [Release notes][release] |
| CVE record published | 2026-12-14; time/TZ unknown | Red Hat is the CNA and assigns CVSS 3.1 7.8 High. [CVE record][cve] [Red Hat advisory][redhat] |
| RHEL 8 erratum published | 2026-12-16; time/TZ unknown | RHSA-2026:116919 fixes RHEL 8 with `evince-3.28.4-19.el8_10`; Red Hat still lists RHEL 7 and RHEL 9 as Affected. [RHSA-2026:116919][rhsa] [Red Hat advisory][redhat] |

## Detection

1. Inventory Evince wherever untrusted documents can be opened, including desktop images, managed workstations, Flatpaks, containers that provide a desktop session, and copies bundled outside the operating-system package manager. `evince --version` can identify the invoked upstream build; record the packaging source as well.
2. Treat an upstream version below **48.5** as affected unless the distributor's package changelog or advisory explicitly identifies the upstream field-code escaping fix. Conversely, an older upstream version displayed by a distribution package does not prove exposure when the distributor has backported the fix.
3. Establish reachability separately: identify users who opened documents from untrusted sources and clicked document links while using an affected build. Red Hat says the path commonly also requires the document path to contain spaces. Component presence or a vulnerable version does not prove that a malicious link was opened.
4. The reviewed Red Hat advisory and GNOME release material provide no IOCs, log query, or supported detection tool. Preserve relevant documents, desktop-session records, and application-launch telemetry if available; missing telemetry or no matching event cannot prove no argument injection occurred.

## Remediation

1. Upgrade to **Evince 48.5 or later**, or install a distribution package whose vendor documents the backport of GNOME commit `cf6dfa30d54b90af03a8fa52481efe792ea0bfd1`. Close and relaunch running Evince instances after the update. Do not substitute the prior quoting-only fix for this field-code escaping change.
2. If an update cannot yet be deployed, follow Red Hat's published mitigation: do not click links inside PDF documents from untrusted or unverified sources. This reduces one required user action; it does not patch an affected installation.
3. On RHEL 8, install `evince-3.28.4-19.el8_10` or a later Red Hat-supplied build through RHSA-2026:116919. Red Hat continues to list RHEL 7 and RHEL 9 as Affected; do not treat the RHEL 8 erratum as remediation for those releases. [RHSA-2026:116919][rhsa] [Red Hat advisory][redhat]
4. Preserve rollback capability according to the operating system's package-management process. Rolling back to a build before 48.5 restores the vulnerable argument construction.

## Verification

- Confirm the executed Evince build is **48.5 or later**, or retain the distribution advisory/changelog proving its installed package includes the field-code escaping fix.
- On RHEL 8, verify `rpm -q evince` reports `3.28.4-19.el8_10` or a later Red Hat-supplied build. RHEL 7 and RHEL 9 remain affected in Red Hat's tracking and require the mitigation until Red Hat publishes remediation for those releases.
- Close all existing Evince windows and relaunch the application so a running process does not retain the older code.
- Use ordinary trusted-document navigation to confirm normal operation after the update. Do not use a crafted document or malicious link to test this flaw in production.
- Record the package/build, repository or Flatpak source, and restart/relaunch result. A version check validates the deployed artifact, not whether an earlier malicious link was clicked.

## Compromise response

If a user opened an untrusted document and clicked its link while running an affected build, preserve the original document, its acquisition details, and relevant session/application-launch telemetry before deleting evidence. Red Hat's impact statement allows code execution as that user, so investigate that user's startup items, recently created files, active sessions, and credentials reachable from the account under the organization's incident-response process.

Update or replace the affected Evince build, but do not treat the update as evidence that no command already ran. Reset or revoke credentials only when the investigation identifies exposure or the organization's response policy requires precautionary rotation; recovery should be proportionate to the account and data the affected user could access.

## Sources

- [Red Hat CVE-2026-151237 advisory][redhat] — Red Hat CNA description, Important rating, CVSS 3.1 7.8 vector, attack conditions, code-execution impact, and mitigation.
- [RHSA-2026:116919][rhsa] — Red Hat's RHEL 8 erratum, issued 2026-12-16, with `evince-3.28.4-19.el8_10` packages.
- [CVE record][cve] — Red Hat CNA record, published 2026-12-14, and references to the upstream release and fix.
- [Evince 48.5 release notes][release] — GNOME's primary release note: “Escape field codes in the arguments passed to ev_spawn.”
- [Evince 48 source index][release-index] — 48.5 release-archive and release-note timestamp.
- [GNOME fix `cf6dfa30d`][fix] — upstream explanation and implementation: quote then escape `%` as `%%` before GLib command-line parsing.
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.15, checked 2026-12-16; CVE-2026-151237 not listed.

[redhat]: https://access.redhat.com/security/cve/CVE-2026-151237
[rhsa]: https://access.redhat.com/errata/RHSA-2026:116919
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-151237
[release]: https://download.gnome.org/sources/evince/48/evince-48.5.news
[release-index]: https://download.gnome.org/sources/evince/48/
[fix]: https://gitlab.gnome.org/GNOME/evince/-/commit/cf6dfa30d54b90af03a8fa52481efe792ea0bfd1
