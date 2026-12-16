# Red Hat Advanced Cluster Security: a Sensor certificate crosses cluster authority

**Last updated:** 2026-12-16 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-101124](https://www.cve.org/CVERecord?id=CVE-2026-101124) is an incorrect-authorization flaw in StackRox, Red Hat Advanced Cluster Security (RHACS). Red Hat, the CNA, rates it **CVSS 3.1 7.8 High** (`CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`) and **Important**. Central's Clusters and Collection gRPC services accept a valid Sensor service certificate for sensitive operations without binding that request to the certificate's cluster identity. An attacker who obtains a Sensor certificate or init/registration bundle from one secured cluster can enumerate, modify, or delete other clusters managed by that Central, or change collections used to scope policy and vulnerability reports. [Red Hat CNA record][cve]

Red Hat marks RHACS **4** and **5** affected. The CNA record specifically lists RHACS 4 packages for RHEL 8 and RHEL 9, and RHACS 5 for RHEL 9; it supplies no unaffected version or fixed package. Its current workaround says that fixed packages are not yet available and that no complete mitigation preserves normal Sensor-to-Central operation without a code fix. [Red Hat CNA record][cve]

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
| Reported to Red Hat | 2026-08-10; time/TZ unknown | The CNA timeline does not provide a time. [Red Hat CNA record][cve] |
| Public disclosure | 2026-12-14 10:54 UTC | Red Hat made the flaw public. [Red Hat CNA record][cve] |
| CVE record published | 2026-12-14 11:03:12 UTC | Red Hat published CVE-2026-101124. [Red Hat CNA record][cve] |
| **Fixed-package status** | **2026-12-16; checked** | **No fixed package or unaffected version is listed.** The CNA says fixed packages are not yet available. [Red Hat CNA record][cve] |
| **Last updated** | **2026-12-16 (America/New_York)** | New item; Red Hat CNA record and live KEV feed checked. |

## Detection

1. Inventory every Central instance and the RHACS 4 or 5 Sensors registered to it. The CNA record marks RHACS 4 (RHEL 8 and RHEL 9 packages) and RHACS 5 (RHEL 9 package) affected, without a version exception; a deployment whose product or package cannot be identified is unknown, not unaffected. [Red Hat CNA record][cve]
2. Identify which people, workloads, and automation can read Sensor TLS secrets in the `stackrox` namespace or create, download, retain, or distribute init/registration bundles. A valid certificate or bundle from **one** secured cluster is the stated condition for affecting other clusters managed by the same Central. [Red Hat CNA record][cve]
3. Review Central audit and operational records, Kubernetes audit logs, secret-access records, and init-bundle creation/download records for unexplained access; also review unexpected cluster enumeration, update, deletion, or changes to collections that affect policy or vulnerability-report scope. The CNA supplies no CVE-specific indicator or log query. These records are investigation leads, not proof of exploitation, and missing records cannot clear a deployment.

## Remediation

1. **Do not treat an RHACS package update as a fix until Red Hat publishes a package or version that fixes this CVE.** The CNA currently lists no fixed package or unaffected version for RHACS 4 or 5. Track the [Red Hat CVE entry][redhat] for the supported package appropriate to the deployment. [Red Hat CNA record][cve]
2. Until a code fix is available, treat Sensor TLS secrets and init/registration bundles as highly sensitive. Limit access to the `stackrox` namespace and to identities that can create or download init bundles. [Red Hat CNA record][cve]
3. Restrict Central API network access to trusted Sensor and administrator endpoints. This reduces who can present a certificate to Central; it does not bind a valid Sensor certificate to its own cluster and is not a complete remedy. [Red Hat CNA record][cve]
4. If certificate or bundle compromise is suspected, rotate the affected Sensor certificates and init bundles through Red Hat's supported RHACS procedures. Rotation revokes material believed exposed but does not repair the authorization condition or establish that other clusters were unchanged. [Red Hat CNA record][cve]

## Verification

- After Red Hat publishes a fixed package, verify the running Central and every Sensor use the vendor-fixed RHACS package or version for their supported line; do not infer coverage from a different RHEL package or RHACS major release.
- Confirm the intended least-privilege access to `stackrox` namespace secrets and init-bundle creation/download, and confirm Central API network restrictions admit only intended Sensor and administrator endpoints.
- Test normal authorized Sensor-to-Central reporting and approved administration after a change. Do not attempt cross-cluster modification, deletion, or collection changes to prove the flaw.

## Compromise response

If a Sensor certificate, TLS secret, or init/registration bundle may have been exposed, preserve Central, Kubernetes audit, secret-access, network, and bundle-management records before rotating material where practical. Review every cluster attached to the same Central for unexpected registration, update, deletion, and collection changes, including policy and vulnerability-report scoping. Rotate suspected credentials and bundles, revoke unnecessary access, and recover unauthorized configuration from trusted records using the organization's incident-response process.

Certificate rotation and network restrictions do not determine whether an attacker used the valid material before it was revoked. Treat unexplained Central administrative or cluster-management activity as an incident lead and assess the affected clusters and reports for the exposure period.

## Sources

- [Red Hat CNA CVE record][cve] — Red Hat's CVSS 3.1 7.8 High rating and vector; RHACS 4/5 affected packages; certificate-to-cluster authorization condition; public and report dates; no-fixed-package status; and interim safeguards.
- [Red Hat CVE entry][redhat] — vendor tracking entry for future RHACS package status.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, checked 2026-12-16; CVE-2026-101124 is not listed.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-101124
[redhat]: https://access.redhat.com/security/cve/CVE-2026-101124
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
