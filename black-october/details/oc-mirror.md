# OpenShift oc-mirror: v1 archive import can write outside its destination

**Last updated:** 2026-12-16 (America/New_York)

[Main OpenShift oc-mirror summary](../black-october-2026.md#openshift-oc-mirror-a-v1-archive-import-writes-outside-its-destination) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Red Hat, the CNA, rates [CVE-2026-140019](https://www.cve.org/CVERecord?id=CVE-2026-140019) **CVSS 3.1 7.1 High** (`CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:H`), while its Red Hat product-severity label is **Moderate**. The CVSS score is marked draft/preliminary in Red Hat's advisory. This is a path-traversal flaw (CWE-73) in the **v1** engine of `oc-mirror`: during `oc-mirror --v1 --from` mirror-archive import on a disconnected or air-gapped host, its unarchive function computes an output path without confirming that it remains under the destination. A crafted archive can therefore write attacker-chosen content and permissions elsewhere on the importing host, potentially leading to code execution with the privileges of the `oc-mirror` process.

The path requires an operator to import a malicious archive, or an archive tampered with between creation in the connected environment and import in the disconnected environment. It is not a network-reachable cluster-service issue. Red Hat says the **v2 engine is not affected by this specific code path**. This does not make every `oc-mirror` operation or every archive safe; it distinguishes the version and import path covered by this CVE.

Red Hat lists the RHEL 9 `oc-mirror` plugin packages for OpenShift Container Platform 4 and 5 as affected. It lists the OpenShift 4 RHEL 8 plugin and the RHEL 9 Assisted Installer preinstall-image builder as not affected. The advisory provides no fixed build or erratum for the affected packages.

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). No source reviewed reports exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Affected scope](#affected-scope)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Private report | 2026-11-22; time/TZ unknown | Red Hat's CNA record says the issue was reported to Red Hat. [CVE record][cve-api] |
| Public announcement | 2026-11-30 17:30 UTC | Red Hat made the issue public. [CVE record][cve-api] |
| CVE record published | 2026-12-14 11:06:16 UTC | The published record carries Red Hat's CVSS 3.1 7.1 metric and Moderate severity label. [CVE record][cve-api] |
| Red Hat advisory checked | 2026-12-16; time/TZ unknown | The affected RHEL 9 plugin packages have no listed erratum; no fixed build is provided. [Red Hat advisory][redhat] |

## Affected scope

The affected operation is specifically importing a mirror archive with `oc-mirror --v1 --from` on the disconnected or air-gapped host. The archive is the tar file transported from the connected environment. Red Hat says a `catalogs/../../...` entry can escape the intended destination because v1 joins the archive entry name to the destination without ensuring the resulting path stays there. The attacker must control that archive's contents or modify it in transit, and an operator must import it.

| Product/package Red Hat lists | Status | Meaning for this CVE |
|---|---|---|
| OpenShift Container Platform 4: `openshift4/oc-mirror-plugin-rhel9` | Affected | The RHEL 9 v1 import path is in scope. |
| OpenShift Container Platform 5: `openshift5/oc-mirror-plugin-rhel9` | Affected | The RHEL 9 v1 import path is in scope. |
| OpenShift Container Platform 4: `openshift4/oc-mirror-plugin-rhel8` | Not affected | Red Hat says vulnerable code is not present. |
| Assisted Installer for OpenShift Container Platform 2: `assisted/agent-preinstall-image-builder-rhel9` | Not affected | Red Hat says vulnerable code is not in the execute path. |

The **v2** engine is not affected by this specific path. Do not use the product/package table as a claim about unlisted downstream builds, custom `oc-mirror` binaries, or unrelated archive-extraction code; obtain their supplier's status.

## Detection

1. Inventory hosts used to transfer and import disconnected mirror archives. Record the installed `oc-mirror` package or plugin, its RPM NVR, the engine selected, and whether the import command includes both `--v1` and `--from`. Reading package metadata and command history must be done under local retention and privacy rules.
2. Treat a RHEL 9 OpenShift 4 or 5 plugin that imports an archive through `oc-mirror --v1 --from` as in scope until Red Hat supplies a remediation status for the exact build. Do not infer safety from an OpenShift cluster release number alone. The RHEL 8 OpenShift 4 plugin is specifically listed not affected.
3. Establish provenance for each archive before it reaches the disconnected host: identify its source, expected digest or signature, custody records, and any transfer-system integrity result. A missing digest, untrusted source, or unexplained custody break is an exposure condition, not proof that the archive was malicious.
4. For suspected imports, preserve the archive and a cryptographic hash before handling it further. Review endpoint, file-integrity, audit, and privileged-process evidence around the import for files created or changed outside the chosen destination by the importing account. The advisory does not provide a unique filename, hash, or log signature. Missing logs or no matching file event cannot prove that an archive was safe or that no write occurred.

Do not extract a suspect archive or run the vulnerable import merely to determine applicability.

## Remediation

1. **Do not import untrusted or integrity-unverified mirror archives with `oc-mirror --v1 --from`.** Regenerate the archive in a controlled connected environment when provenance or integrity is in doubt, then transfer it through a controlled channel with verified hashes or signatures and documented custody. This reduces the attacker-controlled input condition; it is not a vendor fix.
2. Where operationally supported, move the affected workflow to the `oc-mirror` **v2** engine after reviewing Red Hat's migration and operational requirements. Red Hat says v2 is not affected by this specific code path. Confirm the actual import command does not select `--v1`; do not treat a v2 migration as a blanket finding about other archive-processing risks.
3. Run the import under the least privilege practical for the task and use an isolated import host or filesystem boundary where feasible. Restricting writable locations can limit damage, but it does not correct v1's path validation.
4. **No fixed build is currently provided by the Red Hat CNA advisory.** Monitor the [Red Hat advisory][redhat] for an erratum or package status change and install only the vendor build it explicitly identifies when one is published. Do not invent a version floor or treat a newer-looking package as fixed without that evidence.

## Verification

- There is no Red Hat-provided fixed build to verify as of the advisory check in the timeline. Keep the installed package NVR and the Red Hat erratum/CVE status together when a future fix is evaluated; version ordering alone may not establish that a backport includes the correction.
- For an interim workflow change, verify from the approved job definition or invocation record that the importer uses v2 and does not include `--v1`. Verify the archive's expected digest or signature before transfer and again on the importing host.
- Perform a benign, authorized mirror workflow validation with a known-good archive if operational testing is needed. Do not use traversal archive entries or a proof of concept on a production or shared host.

## Compromise response

If a potentially malicious archive was imported through the affected v1 path, treat the importing host as potentially altered with the privileges used for `oc-mirror`. Preserve the archive, digest, transfer records, command and audit logs, and file-integrity evidence. Identify files written outside the intended destination and compare them against a known-good baseline; investigate process launches, privileged configuration changes, scheduled tasks, service units, SSH keys, container runtime configuration, and credentials reachable to that account. Isolate and rebuild the importing host when integrity cannot be established, and rotate credentials that host could read. Replacing the archive or moving to v2 does not undo files already written.

## Sources

- [Red Hat CNA advisory][redhat] — description, v1 `--from` archive-import scope, v2 exclusion, Moderate product-severity label, CVSS 3.1 7.1 draft metric, product package states, and no listed erratum.
- [Red Hat CNA record API][cve-api] — CVE publication and public-report timeline, CVSS vector, affected/not-affected packages, and references.
- [Red Hat CVE API][redhat-api] — current package state response; affected RHEL 9 OpenShift 4 and 5 plugins have no fixed-build field or erratum.
- [Red Hat Bugzilla 2587508][bugzilla] — technical report describing the v1 `filepath.Join` path escape. The bug's fixed-in field is empty; it is not a fixed-version statement.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, checked 2026-12-16; CVE-2026-140019 is not listed.

[redhat]: https://access.redhat.com/security/cve/CVE-2026-140019
[cve-api]: https://cveawg.mitre.org/api/cve/CVE-2026-140019
[redhat-api]: https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-140019.json
[bugzilla]: https://bugzilla.redhat.com/show_bug.cgi?id=2587508
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
