# OpenShift: a template request names its own administrator group

**Last updated:** 2026-12-01 (America/New_York)

[Main OpenShift summary](../black-october-2026.md#openshift-a-template-request-names-its-own-administrator-group) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 Red Hat published [CVE-2026-140094](https://www.cve.org/CVERecord?id=CVE-2026-140094). Red Hat, the CNA, rates it **CVSS 3.1 9.9 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`. Red Hat's page says the score is preliminary and subject to review, and classifies the flaw Important. NVD has not scored it.

`openshift-apiserver` does not check the groups a TemplateInstance request names. A user who can already create templates, which Red Hat says the default `self-provisioner` role can, submits a request that lists `system:cluster-admins`. `openshift-controller-manager` trusts that list and creates the objects with those rights. Red Hat says the result is administrative control of the cluster. The record's default status is that every version of OpenShift Container Platform 4 and 5 is affected. The page names no fixed release and no workaround.

The flaw needs a credential that can already reach the cluster API. It is not the [libslirp](libslirp.md) flaw, which also names OpenShift and is a guest reading host memory.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01). Red Hat does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-12-01; time unknown** | CVE record published. Red Hat is the CNA. CVSS 3.1 9.9, preliminary. [Record][cve] |
| Bug | 2026-12-01; time unknown | RHBZ#2587603, linked from the record. Not read. |

## Detection

The cluster is OpenShift Container Platform 4 or 5. The record says all versions are affected and names no floor. A cluster where ordinary users cannot create TemplateInstance objects is outside the path Red Hat describes, and that is a configuration check, not a fix. Reading the version changes no state.

## Remediation

1. No fixed release is named. Red Hat's page, read 2026-12-01, lists no erratum.
2. Until one ships, remove TemplateInstance creation from roles that do not need it, including the default self-provisioner role where the cluster does not use it. That narrows who can send the request. It is not the fix.

## Verification

- There is no version to check yet. When an erratum appears, confirm the cluster is running the build it names.
- Do not submit a TemplateInstance that names an administrator group to test it.

## Compromise response

Red Hat does not report exploitation. The update, when it exists, will not show whether a request already created objects as an administrator. Review TemplateInstance objects for a requester whose groups include `system:cluster-admins` or another group the account does not belong to, and review cluster-admin actions that began with one.

## Sources

- [CVE-2026-140094][cve] — published 2026-12-01. Red Hat is the CNA. CVSS 3.1 9.9, vector `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`. OpenShift Container Platform 4 and 5, all versions affected.
- [Red Hat CVE page](https://access.redhat.com/security/cve/CVE-2026-140094) — read 2026-12-01. Score preliminary. Classified Important. No erratum and no workaround named.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-140094
