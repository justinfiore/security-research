# LXD: nine Critical restricted-project and host-root flaws

**Last updated:** 2026-12-21 (America/New_York)

[Main LXD December summary](../black-october-2026.md#lxd-nine-critical-restricted-project-and-host-root-flaws) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Canonical's 2026-12-18 advisory groups nine **Critical, CVSS 3.1 9.9** LXD vulnerabilities. They are closely related failures at the boundary between a restricted project and the host, another project, or cluster-wide resources. Most require an authenticated restricted-project user or project operator; they are not unauthenticated network bugs. The possible outcomes include host-root execution, host-file or block-device access, unrestricted LXD/cluster access, cross-project storage access, and interception or disruption of tenant and uplink traffic.

**CISA KEV:** [CVE-2026-153054](https://www.cve.org/CVERecord?id=CVE-2026-153054), [CVE-2026-153033](https://www.cve.org/CVERecord?id=CVE-2026-153033), [CVE-2026-153056](https://www.cve.org/CVERecord?id=CVE-2026-153056), [CVE-2026-153051](https://www.cve.org/CVERecord?id=CVE-2026-153051), [CVE-2026-127164](https://www.cve.org/CVERecord?id=CVE-2026-127164), [CVE-2026-153053](https://www.cve.org/CVERecord?id=CVE-2026-153053), [CVE-2026-153050](https://www.cve.org/CVERecord?id=CVE-2026-153050), [CVE-2026-153047](https://www.cve.org/CVERecord?id=CVE-2026-153047), and [CVE-2026-153034](https://www.cve.org/CVERecord?id=CVE-2026-153034) are not listed (catalog 2026.12.18, checked 2026-12-21). Canonical's advisory does not report exploitation in the wild. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [What the nine CVEs cover](#what-the-nine-cves-cover)
- [Two distinct documented paths](#two-distinct-documented-paths)
- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## What the nine CVEs cover

Canonical's fixed-version floors are not a statement that every LXD deployment has every attack prerequisite. The CVE records identify **4.0.0 before 4.0.18**, **5.0.0 before 5.0.14**, **5.21.0 before 5.21.12**, and **6.10.0 before 6.10.4** as affected where a row says “all four tracks.” CVE-2026-127164 and CVE-2026-153047 start at 5.0.0, so the 4.0 track is not affected by those two CVEs.

| CVE | Canonical's documented boundary failure and result | Affected LTS tracks | Fixed floor |
|---|---|---|---|
| [CVE-2026-153054][cve153054] | Backup imports, migrations, and refreshes trust client names, paths, and file types. Traversal, symlinks, races, and nested Btrfs subvolumes let a restricted-project user read or write arbitrary host files as root, or read, overwrite, or delete another project's volumes. | All four tracks | 4.0.18, 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-153033][cve153033] | The root-run rsync receiver accepts device nodes during instance migration or conversion. A migration source, including a restricted user with `can_create_instances`, can place a device node in the new root filesystem and use host block devices from an unprivileged container. | All four tracks | 4.0.18, 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-153056][cve153056] | Project-restriction validation can be skipped or applied to data different from the data used. A restricted user can reach prohibited configuration, host devices, out-of-project storage, another instance's root filesystem, or removed devices. | All four tracks | 4.0.18, 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-153051][cve153051] | Disk-device, VM-disk, and ID-map handling can expose host files or block devices, or map a container to host UID 0. Some reported paths also begin with a local host user; isolated ID maps can overlap between projects. | All four tracks | 4.0.18, 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-127164][cve127164] | Updating a profile in an unrestricted project can propagate settings into a restricted project's instance without that target project's checks. A user with `can_edit` on, for example, `default` can apply `security.privileged=true` or `raw.lxc`, leading to host root. | 5.0, 5.21, 6.10 | 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-153053][cve153053] | TLS/PKI, OIDC, OpenFGA, and scriptlet-authorizer flaws can let a restricted TLS client escape restrictions, obtain cluster join tokens or operation secrets, or reach another project's volume through another cluster member. | All four tracks | 4.0.18, 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-153050][cve153050] | Insufficient NIC validation can attach restricted-project instances to disallowed host interfaces or networks, take over host or tenant IPs, hijack network forwards, signal host processes, or disrupt interfaces. Open vSwitch bridges can also miss MAC, IP, and ACL filtering. | All four tracks | 4.0.18, 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-153047][cve153047] | OVN address, route, NAT, and peering checks can permit use outside `restricted.networks.subnets`, traffic interception, arbitrary BGP prefixes, DNS/address claims, disallowed peerings, or removal and discovery of other projects' network objects. | 5.0, 5.21, 6.10 | 5.0.14, 5.21.12, 6.10.4 |
| [CVE-2026-153034][cve153034] | On an xtables-backend host, an unvalidated bridged-NIC `host_name` reaches a shell during IPv6 firewall-rule teardown. A project operator can obtain arbitrary host-root command execution when the affected rule is removed. | All four tracks | 4.0.18, 5.0.14, 5.21.12, 6.10.4 |

## Two distinct documented paths

Do not collapse the following two paths into a generic “restricted project escape.” Their preconditions and safe containment differ.

- **CVE-2026-153056 — restriction-validation paths.** The GHSA describes two categories: races among instance updates, renames, moves, and profile updates; and individual paths involving Unix, USB, and hotplug devices, VM state, storage buckets, and dependent volumes. The resulting unauthorized setting or resource can include `raw.lxc`, a forbidden host device, out-of-project storage, an overwritten root filesystem, or a device that remains accessible after removal. This is a project-validation failure; a restricted project is therefore not a mitigating boundary on an unpatched server.
- **CVE-2026-153034 — delayed xtables teardown path.** This is not the same validation family. It requires an LXD host using the **xtables** firewall backend, a bridged NIC whose operator-controlled `host_name` reaches the host veth name, and `security.ipv6_filtering=true`. The unsafe execution occurs later when an instance stops, its NIC is removed, or filtering is rebuilt and LXD tears down the listed IPv6 rule. The GHSA documents that the rule is reconstructed and passed to `sh -c` as the root-run daemon. A host using a different firewall backend is not established as exploitable by this particular path; do not treat that qualification as a fix for the other eight CVEs.

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Canonical advisory and Critical/High fix announcement | 2026-12-18 14:07 UTC | Canonical announced nine Critical and 14 High advisories, and directed 6.10 users to the candidate channel. [Canonical advisory][advisory] |
| LXD 6.10.4 | 2026-12-18; time/TZ unknown | Available as snap revision 41726 on amd64 and 41727 on arm64 in `6/candidate`. Canonical said promotion to `6/stable` would occur later. [Canonical advisory][advisory] |
| Older LTS backports announced | 2026-12-18; time/TZ unknown | **4.0.18**, **5.0.14**, and **5.21.12** were listed under their candidate channels with release date **TBA**. They were planned floors, not released snaps in the disclosed snapshot. [Canonical advisory][advisory] |
| Individual GHSAs published | 2026-12-18 14:20–14:27 UTC | The CVE-2026-153056 GHSA was published 14:20:46 UTC; the CVE-2026-153034 GHSA at 14:27:03 UTC. [153056 GHSA][ghsa153056] · [153034 GHSA][ghsa153034] |

## Detection

1. Inventory every **server** and cluster member, including MicroCloud's corresponding LXD snap. A workstation carrying only `lxc` is not the server under review. Record the snap channel, installed version, architecture, and the LXD daemon version:

   ```sh
   snap list lxd
   snap info lxd
   lxd --version
   lxc cluster list
   ```

   The `6/candidate` 6.10.4 release is a known fixed artifact. As disclosed, `6/stable` was still pending and the 4.0/5.0/5.21 candidate rows were TBA; do not infer that a similarly named channel already carries a released backport.
2. Inventory who can use each project and what they can change. In particular, identify restricted projects; principals able to create or edit instances, devices, profiles, backups, migrations, volumes, buckets, or networks; and `can_edit` rights to profiles in unrestricted projects. A restricted-project designation alone does not contain this batch.
3. Identify the relevant deployment surfaces without sending crafted requests: backup/image imports, migrations/conversions, custom volumes, disk and VM-disk devices, ID-map settings, managed networks, OVN, Open vSwitch, profiles shared across projects, TLS/OIDC/OpenFGA/scriptlet authorization, and clusters. Review LXD audit/API logs and change records for unexpected project moves, profile changes, device changes, volume operations, join tokens, trust/certificate changes, route/NAT/peering changes, and network forwards.
4. For CVE-2026-153034, establish from the deployed LXD/firewall configuration whether the host uses the xtables backend, and inventory bridged NICs with `security.ipv6_filtering=true`. Do not create a test NIC, set a hostile `host_name`, stop an instance, remove a NIC, or rebuild filtering to prove the condition.

Missing logs, an incomplete inventory, or a project that is merely marked restricted does not prove that the host is unaffected or uncompromised.

## Remediation

1. **For LXD 6.10, move to the released `6/candidate` fix.** Canonical's December 18 guidance is:

   ```sh
   sudo snap refresh lxd --channel=6/candidate
   ```

   Confirm that the running server is **6.10.4** (the disclosed amd64 and arm64 revisions were 41726 and 41727). Treat a successful command that leaves an earlier version in place as not fixed. MicroCloud users must update the corresponding LXD version; Canonical says its other components do not require an update for this advisory.
2. **Do not claim an older-LTS patch before Canonical ships it.** The fixed floors are **4.0.18**, **5.0.14**, and **5.21.12**, but their `4.0/candidate`, `5.0/candidate`, and `5.21/candidate` rows were **TBA** in the disclosed snapshot. Likewise, 6.10.4 was available in `6/candidate`, not yet asserted to be in `6/stable`. Monitor Canonical's advisory and use its released channel/package when it appears; do not represent a target version or an unreleased candidate row as deployed remediation.
3. **Use interim containment for unpatched hosts.** Stop granting untrusted tenants create/edit rights and do not accept untrusted imports, backups, migrations, conversions, profile updates, device changes, storage/bucket/volume operations, network/OVN changes, or authorization/trust changes on those hosts. Remove untrusted access through the supported administrative process or move those workloads to a patched host. Limit the LXD API and cluster/member endpoints to trusted management networks. These are exposure reductions, not fixes; a restricted project is itself part of the affected trust boundary.
4. **Handle the xtables path cautiously.** On a potentially affected xtables host, avoid unreviewed changes that stop an untrusted instance, remove its bridged NIC, or rebuild its filtering before the fixed release is running, because those are the documented CVE-2026-153034 trigger points. Preserve configuration and logs first, then follow the incident process if hostile configuration is suspected.
5. **Keep cluster versions consistent.** Plan a supported rolling upgrade, drain or otherwise protect tenant workloads as appropriate, and verify every voting/member daemon runs the fixed version before re-enabling restricted-project administration or cross-member operations. A patched member does not establish that an unpatched member will enforce the repaired checks, and moving a workload between mismatched members is not a containment control.

## Verification

- On each member, compare `snap list lxd` and `lxd --version` with the fixed floor for its actual track. For the currently available path, both should establish **6.10.4** after the channel refresh. Record the channel as well as the version.
- Run `lxc cluster list` from an already trusted administrator client and reconcile every member with the inventory. Do not mark the cluster remediated until every member is known fixed or safely removed from service.
- From an existing authorized administration workflow, perform benign lifecycle and connectivity checks after the rollout: list projects, connect a trusted client, and confirm the intended instances remain manageable. These checks prove deployment health, not absence of prior abuse.
- Re-review privileges and any temporary tenant freeze before restoring access. Do not use a crafted backup, migration, device, certificate, NIC name, firewall-rule trigger, cross-project request, or hostile route as a production test; those are exploit paths, not verification.

## Compromise response

Treat an untrusted restricted-project user or project operator on an affected host as a potential host and cross-tenant incident, not only an LXD configuration problem. Preserve LXD logs, cluster database backups, project/profile/device/network configuration, snap revision/channel evidence, host audit logs, and relevant storage and firewall state before cleanup.

Investigate unexpected trust entries and certificates, cluster join tokens and operations, instance and profile changes, imports/migrations, volume and bucket changes, device and ID-map settings, host-side files or block-device access, network forwards, OVN routes/NAT/peerings, BGP announcements, and unexplained interface or firewall changes. On an xtables host, prioritize suspicious bridged NIC `host_name` values and stop/removal events without replaying them. If host-root execution, host-file access, or credential exposure cannot be excluded, isolate the host, rotate cluster and host credentials reachable from it, review other members and tenants, and rebuild affected hosts from trusted media as the incident findings require. Updating LXD prevents these paths going forward; it cannot prove that a previous operation did not establish persistence or copy data.

## Sources

- [Canonical December 18 advisory][advisory] — release status, candidate-channel update, all nine vendor-Critical summaries, and MicroCloud guidance.
- Canonical CNA CVE records: [CVE-2026-153054][cve153054], [CVE-2026-153033][cve153033], [CVE-2026-153056][cve153056], [CVE-2026-153051][cve153051], [CVE-2026-127164][cve127164], [CVE-2026-153053][cve153053], [CVE-2026-153050][cve153050], [CVE-2026-153047][cve153047], and [CVE-2026-153034][cve153034] — Canonical CVSS and affected/fixed branch ranges.
- Canonical LXD GHSAs: [CVE-2026-153054][ghsa153054], [CVE-2026-153056][ghsa153056], and [CVE-2026-153034][ghsa153034] — vendor advisory detail, including the distinct restriction-validation and xtables-teardown pathways.
- [CISA KEV JSON feed][kev] — catalog 2026.12.18, checked 2026-12-21.

[advisory]: https://discourse.ubuntu.com/t/security-advisory-fixes-available-for-multiple-vulnerabilities-affecting-lxd/93377
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[cve153054]: https://www.cve.org/CVERecord?id=CVE-2026-153054
[cve153033]: https://www.cve.org/CVERecord?id=CVE-2026-153033
[cve153056]: https://www.cve.org/CVERecord?id=CVE-2026-153056
[cve153051]: https://www.cve.org/CVERecord?id=CVE-2026-153051
[cve127164]: https://www.cve.org/CVERecord?id=CVE-2026-127164
[cve153053]: https://www.cve.org/CVERecord?id=CVE-2026-153053
[cve153050]: https://www.cve.org/CVERecord?id=CVE-2026-153050
[cve153047]: https://www.cve.org/CVERecord?id=CVE-2026-153047
[cve153034]: https://www.cve.org/CVERecord?id=CVE-2026-153034
[ghsa153054]: https://github.com/canonical/lxd/security/advisories/GHSA-wg3h-2cvm-6756
[ghsa153056]: https://github.com/canonical/lxd/security/advisories/GHSA-6vv6-2xcf-pj85
[ghsa153034]: https://github.com/canonical/lxd/security/advisories/GHSA-9423-rjr5-j2vw
