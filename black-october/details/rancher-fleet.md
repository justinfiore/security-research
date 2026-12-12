# Rancher: Fleet exposes tenant Secrets and ConfigMaps

**Last updated:** 2026-12-12 (America/New_York)

[Main Rancher summary](../black-october-2026.md#rancher-fleet-gives-an-ordinary-user-cluster-admin) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Fleet copied Secrets and ConfigMaps named by a Bundle's `downstreamResources` from the management cluster to every targeted downstream cluster without checking whether the tenant who created the Bundle could use them. A tenant who can create a Bundle, GitRepo, or HelmOp, but cannot read Secrets in its Fleet namespace, can have a named object copied into a downstream namespace where its workload can read it. Operators commonly store that tenant's Git, Helm, or OCI registry credentials in the source namespace, so exposure can extend to the systems those credentials protect. [GHSA-v78r-6474-h7fm][ghsa]

GitHub rates **[CVE-2026-104616][cve] CVSS 4.0 8.3 High**. SUSE, the CNA, rates it **CVSS 3.1 7.7 High** (`AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N`). This is a multi-tenant boundary failure: an operator-only Fleet installation, where everyone who can create Fleet resources is trusted with the Fleet agent's privileges, has no such boundary to cross. Fleet 0.16 is affected in a default multi-tenant installation. Fleet 0.14 and 0.15 are affected only when `EXPERIMENTAL_COPY_RESOURCES_DOWNSTREAM` is enabled. [GHSA-v78r-6474-h7fm][ghsa]

**CISA KEV:** Not listed (catalog 2026.12.11, checked 2026-12-12). The advisory does not report in-the-wild exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Advisory published | 2026-11-25 22:06 UTC | GitHub advisory GHSA-v78r-6474-h7fm. [Advisory][ghsa] |
| CVE published | 2026-12-01 08:31 UTC | SUSE CNA published CVE-2026-104616. [CVE record][cve] |

## Detection

1. Identify the running Fleet version, including the chart and controller image. The confirmed affected ranges are **0.16.0–0.16.3**, **0.15.0–0.15.8** only with `EXPERIMENTAL_COPY_RESOURCES_DOWNSTREAM` enabled, and **0.14.0–0.14.12** under the same condition. Pre-releases through **0.17.0-rc.1** are affected; the final 0.17.0 release is patched.
2. For Rancher-managed Fleet, the patched Rancher releases are **2.16.0, 2.15.4, 2.14.8, and 2.13.12**. Rancher 2.12 and earlier ship Fleet 0.13 or earlier and are unaffected by this issue. Standalone Fleet is affected on the same Fleet ranges.
3. Determine whether tenant namespaces use a Fleet `Policy` with `requireServiceAccount: true`, whether tenants can create Bundles, GitRepos, or HelmOps, and whether their downstream workloads can read their target namespaces. Restricting tenants to GitRepos or HelmOps does not remove exposure: Fleet creates Bundles for those resources.
4. On affected multi-tenant installations, inventory prior copies without printing Secret contents: `kubectl get secrets,configmaps -A -l fleet.cattle.io/bundledeployment`. The label identifies the BundleDeployment that made the copy. Compare every result with the source object's intended audience.

## Remediation

1. Upgrade to Fleet **0.17.0, 0.16.4, 0.15.9, or 0.14.13**, or upgrade Rancher to the matching patched release: **2.16.0, 2.15.4, 2.14.8, or 2.13.12**. In standalone Fleet, upgrade `fleet-crd`, add the policy allow-list, then upgrade `fleet`. Rancher upgrades both charts together.
2. Immediately add a narrow `allowedDownstreamResources` allow-list to each tenant namespace `Policy`. Each entry specifies `Secret` or `ConfigMap` and a name or anchored `namePattern`. List an object only when its content may be visible to everyone who can deploy from that namespace. With `requireServiceAccount: true`, no entries means nothing can be copied.
3. Expect affected Bundles to be refused as not ready after the upgrade until every referenced object is allow-listed. Existing deployments and copies are not removed, but they stop receiving updates. This is intentional; do not broadly allow-list credentials merely to restore a deployment.
4. If an immediate upgrade is impossible, leave `EXPERIMENTAL_COPY_RESOURCES_DOWNSTREAM` unset or false on Fleet 0.14 and 0.15 (Rancher 2.13 and 2.14); that fully prevents copying on those lines. On every affected line, remove Secrets and ConfigMaps from tenant Fleet namespaces unless the tenant may read them, or enforce an admission policy that rejects Bundles using `spec.downstreamResources` or `spec.targets[].downstreamResources` in those namespaces. The latter also covers Bundles Fleet creates for GitRepos and HelmOps.

## Verification

- Confirm the running Fleet chart and controller, or Rancher, is at a patched version.
- Confirm the `fleet-crd` upgrade recognizes `allowedDownstreamResources`, and every tenant `Policy` with `requireServiceAccount: true` has a reviewed allow-list.
- Confirm expected Bundles become ready only after their legitimate downstream resources are listed. Do not use a sensitive Secret or ConfigMap as a test object.
- Re-run the labeled-object inventory on each downstream cluster and confirm that every remaining copy is authorized.

## Compromise response

Upgrading does not remove copies made before the upgrade. Treat a copied Secret or ConfigMap as disclosed to the tenant that could deploy the Bundle.

- Preserve the labeled-object inventory, BundleDeployment status, audit logs, and relevant management and downstream-cluster events before cleanup.
- Delete unauthorized downstream copies after confirming their owner and workload impact. Rotate every exposed credential, especially Git, Helm, and OCI registry credentials, and investigate systems those credentials could access.
- Review tenant Bundles, GitRepo `fleet.yaml` files, and HelmOps for `downstreamResources`; remove unauthorized references and determine the affected downstream clusters and namespaces.

## Sources

- [GHSA-v78r-6474-h7fm][ghsa] — Rancher Fleet advisory, published 2026-11-25; High, CVSS 4.0 8.3; affected ranges, fixes, mitigation, and recovery guidance.
- [CVE-2026-104616][cve] — SUSE CNA, published 2026-12-01; CVSS 3.1 7.7 High.
- [CISA KEV JSON feed][kev] — catalog 2026.12.11, checked 2026-12-12; CVE-2026-104616 not listed.

[ghsa]: https://github.com/rancher/fleet/security/advisories/GHSA-v78r-6474-h7fm
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-104616
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
