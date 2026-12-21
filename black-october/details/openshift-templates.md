# OpenShift: a template request names its own administrator group

**Last updated:** 2026-12-21 (America/New_York)

[Main OpenShift summary](../black-october-2026.md#openshift-a-template-request-names-its-own-administrator-group) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 Red Hat published [CVE-2026-140094](https://www.cve.org/CVERecord?id=CVE-2026-140094). Red Hat, the CNA, rates it **CVSS 3.1 9.9 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`. Red Hat classifies the flaw Important. NVD is awaiting enrichment.

`openshift-apiserver` did not check all of the identity fields a TemplateInstance request supplies. An authenticated user with TemplateInstance creation permission, which Red Hat says can include the default `self-provisioner` role, can name `system:cluster-admins` in `spec.requester.groups`. `openshift-controller-manager` then trusts that identity while creating the template's objects. The result can be full administrative control of the cluster.

Red Hat has published a mitigation in [KB 7150651][kb] and errata for the specifically mapped `openshift-apiserver` component builds below. The CNA record still carries affected, unmapped generic OCP 4 and OCP 5 operator-component rows; those rows remain **awaiting a fix**. Do not treat a fixed numbered `openshift-apiserver` row as confirmation that every generic OCP 4 or 5 component row is fixed.

The flaw needs a credential that can already reach the cluster API. It is not the [libslirp](libslirp.md) flaw, which also names OpenShift and is a guest reading host memory.

**CISA KEV:** Not listed (catalog 2026.12.09, checked 2026-12-21). Red Hat does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Made public** | **2026-11-30; time unknown** | The CNA record says the issue was made public. [Record][cve] |
| **Public announcement** | **2026-12-01; time unknown** | CVE record published. Red Hat is the CNA. CVSS 3.1 9.9. [Record][cve] |
| **Fixes for 4.19–4.22 and 5.0** | **2026-12-14; time unknown** | RHSAs 113701, 113687, 113696, 113671, and 113676 respectively include the CVE. [Errata][rhsas] |
| **Mitigation article updated** | **2026-12-15 14:26; timezone not stated** | Red Hat's verified KB 7150651 mitigation article was updated. [KB][kb] |
| **Fixes for 4.12, 4.14, and 4.18** | **2026-12-17; time unknown** | RHSAs 113735, 113727, and 115817 respectively include the CVE. [Errata][rhsas] |
| CNA record updated | 2026-12-19 02:05 UTC | The CNA added the mapped fixed component thresholds and references. Generic OCP 4 and 5 operator rows remain affected without a threshold. [CNA JSON][cna-json] |

## Detection

Identify the release and then compare the installed `openshift-apiserver` component with the mapped build in the next section. The CNA maps only the following release lines. It retains generic OCP 4 and OCP 5 operator-component rows as affected without a version constraint; preserve an **awaiting-fix** status for those rows rather than inferring a fixed mapping.

A cluster where untrusted users cannot create TemplateInstance objects is outside the request path Red Hat describes, but that is not evidence that the component is fixed. Use the Red Hat mitigation while an affected unmapped row applies.

## Remediation

1. Apply the vendor mitigation in [Red Hat KB 7150651][kb]. The CNA identifies that article as its workaround. The article is subscriber content; use Red Hat's procedure rather than substituting an unverified admission policy or editing built-in roles.
2. Upgrade each specifically mapped release line to the RHSA release in the table. The CNA's component threshold is for the named `openshift-apiserver` image package; the RHSA release is the supported way to deliver it. A threshold marked `unaffected < *` means that exact build and later builds are unaffected.
3. Keep generic OCP 4 and OCP 5 operator-component rows in **awaiting-fix** status. The CNA still marks them affected and gives no exact version mapping.

| OCP release line | CNA component and unaffected build threshold | RHSA delivery release | Status |
|---|---|---|---|
| 4.12 | `openshift4/ose-openshift-apiserver-rhel8` `1796937797` | [RHSA-2026:113735][rhsa-113735]: OCP 4.12.106 | Fixed for this mapped component build |
| 4.14 | `openshift4/ose-openshift-apiserver-rhel8` `1796871845` | [RHSA-2026:113727][rhsa-113727]: OCP 4.14.81 | Fixed for this mapped component build |
| 4.18 | `openshift4/ose-openshift-apiserver-rhel9` `1797309757` | [RHSA-2026:115817][rhsa-115817]: OCP 4.18.64 | Fixed for this mapped component build |
| 4.19 | `openshift4/ose-openshift-apiserver-rhel9` `1796892269` | [RHSA-2026:113701][rhsa-113701]: OCP 4.19.59 | Fixed for this mapped component build |
| 4.20 | `openshift4/ose-openshift-apiserver-rhel9` `1796923901` | [RHSA-2026:113687][rhsa-113687]: OCP 4.20.50 | Fixed for this mapped component build |
| 4.21 | `openshift4/ose-openshift-apiserver-rhel9` `1796934238` | [RHSA-2026:113696][rhsa-113696]: OCP 4.21.46 | Fixed for this mapped component build |
| 4.22 | `openshift4/ose-openshift-apiserver-rhel9` `1796751028` | [RHSA-2026:113671][rhsa-113671]: OCP 4.22.26 | Fixed for this mapped component build |
| 5.0 | `openshift5/ose-openshift-apiserver-rhel9` `1796888715` | [RHSA-2026:113676][rhsa-113676]: OCP 5.0.5 | Fixed for this mapped component build |
| Generic OCP 4 | `openshift4/ose-cluster-openshift-apiserver-operator` and `openshift4/ose-cluster-openshift-apiserver-rhel9-operator` | No exact version mapping in the CNA record | **Awaiting fix** |
| Generic OCP 5 | `openshift5/ose-cluster-openshift-apiserver-rhel9-operator` | No exact version mapping in the CNA record | **Awaiting fix** |

## Verification

- Confirm that the cluster upgraded to the RHSA delivery release for its mapped line and that the Cluster Version Operator reports the upgrade complete. The erratum lists the `openshift-apiserver` image digest for each supported architecture.
- For generic OCP 4 or 5 operator-component rows, do not mark the cluster fixed solely because its API-server release is mapped above. Retain **awaiting fix** until Red Hat supplies an exact mapping.
- Confirm that the KB 7150651 mitigation remains present where it is needed, following Red Hat's verification procedure.
- Do not submit a forged TemplateInstance request to test the fix or mitigation.

## Compromise response

Red Hat does not report exploitation. Updating or mitigating does not show whether a request already created objects as an administrator. Review TemplateInstance objects and API audit records for a requester whose claimed groups include `system:cluster-admins` or another group the account does not belong to. Investigate privileged object creation and cluster-admin actions that followed such a request, and revoke unauthorized bindings, credentials, and workloads through the incident-response process.

## Sources

- [Red Hat CNA record JSON][cna-json] — read 2026-12-21. Defines the exact `openshift-apiserver` component build thresholds, retains affected generic OCP 4/5 operator rows without version mappings, identifies KB 7150651 as the workaround, and lists the RHSAs.
- [CVE-2026-140094][cve] — read 2026-12-21. Red Hat is the CNA; published 2026-12-01 and updated 2026-12-19; CVSS 3.1 9.9, vector `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`.
- [Red Hat KB 7150651][kb] — read 2026-12-21. Verified mitigation article; updated 2026-12-15 14:26. Its detailed procedure requires a Red Hat subscription.
- [RHSA-2026:113735][rhsa-113735], [RHSA-2026:113727][rhsa-113727], [RHSA-2026:115817][rhsa-115817], [RHSA-2026:113701][rhsa-113701], [RHSA-2026:113687][rhsa-113687], [RHSA-2026:113696][rhsa-113696], [RHSA-2026:113671][rhsa-113671], and [RHSA-2026:113676][rhsa-113676] — read 2026-12-21. The named OCP releases include CVE-2026-140094.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.09, released 2026-12-09T20:16:27.4496Z, checked 2026-12-21. Not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-140094
[cna-json]: https://cveawg.mitre.org/api/cve/CVE-2026-140094
[kb]: https://access.redhat.com/kb/7150651
[rhsas]: https://access.redhat.com/security/cve/CVE-2026-140094
[rhsa-113671]: https://access.redhat.com/errata/RHSA-2026:113671
[rhsa-113676]: https://access.redhat.com/errata/RHSA-2026:113676
[rhsa-113687]: https://access.redhat.com/errata/RHSA-2026:113687
[rhsa-113696]: https://access.redhat.com/errata/RHSA-2026:113696
[rhsa-113701]: https://access.redhat.com/errata/RHSA-2026:113701
[rhsa-113727]: https://access.redhat.com/errata/RHSA-2026:113727
[rhsa-113735]: https://access.redhat.com/errata/RHSA-2026:113735
[rhsa-115817]: https://access.redhat.com/errata/RHSA-2026:115817
