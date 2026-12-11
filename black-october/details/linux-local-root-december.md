# Linux kernel: qualifying Copy Fail, Dirty Frag, Fragnesia, DirtyClone, and pedit COW

**Last updated:** 2026-12-11 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents)

This qualification guide groups confirmed Linux local-privilege-escalation families named by Ubuntu: **Copy Fail** ([CVE-2026-31431](https://www.cve.org/CVERecord?id=CVE-2026-31431)); **Dirty Frag** ([CVE-2026-43284](https://www.cve.org/CVERecord?id=CVE-2026-43284), [CVE-2026-43500](https://www.cve.org/CVERecord?id=CVE-2026-43500), [CVE-2026-45998](https://www.cve.org/CVERecord?id=CVE-2026-45998), and [CVE-2026-46000](https://www.cve.org/CVERecord?id=CVE-2026-46000)); **Fragnesia** ([CVE-2026-43503](https://www.cve.org/CVERecord?id=CVE-2026-43503) and [CVE-2026-46300](https://www.cve.org/CVERecord?id=CVE-2026-46300)); and pedit partial copy-on-write ([CVE-2026-46331](https://www.cve.org/CVERecord?id=CVE-2026-46331)). Ubuntu's DirtyClone publication calls CVE-2026-43503 **DirtyClone**; it is an alias/follow-on in the same shared-fragment handling area, not an additional CVE.

**CISA KEV:** [CVE-2026-31431](https://www.cve.org/CVERecord?id=CVE-2026-31431) is listed — added 2026-05-01, federal due date 2026-05-15. [CVE-2026-46300](https://www.cve.org/CVERecord?id=CVE-2026-46300) is listed — added 2026-10-28, federal due date 2026-10-31. The remaining CVEs named above are not listed (catalog 2026.12.10, checked 2026-12-11). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Qualification and affected components](#qualification-and-affected-components)
  - [Family mapping](#family-mapping)
- [Detection](#detection)
- [Remediation](#remediation)
  - [Ubuntu generic-kernel floors](#ubuntu-generic-kernel-floors)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date | Evidence |
|---|---|---|
| Copy Fail CVE published | 2026-04-22 | CVE-2026-31431; Ubuntu documents `algif_aead` in-place operation. [Ubuntu][copyfail] |
| Dirty Frag CVEs published | 2026-05-08 to 2026-05-23 | Ubuntu groups the four CVEs under Dirty Frag in its notices. [USN-8374-1][usn] |
| Fragnesia/DirtyClone CVE publications | 2026-05-23 | Ubuntu maps CVE-2026-43503 to Fragnesia and later identifies it as DirtyClone in its dedicated publication. [Ubuntu][fragclone] [DirtyClone][dirtyclone] |
| pedit COW CVE published | 2026-06-16 | CVE-2026-46331, `net/sched` partial COW/page-cache corruption. [Ubuntu][pedit] |
| KEV additions | 2026-05-01 and 2026-10-28 | CISA listed CVE-2026-31431 and CVE-2026-46300, respectively. Listing dates are not exploitation-start dates. [KEV][kev] |

## Qualification and affected components

These are local or container-workload attack paths, not evidence that exposing a TCP/UDP service alone makes a host vulnerable. Inventory the booted kernel flavor and vendor build first, then establish the relevant subsystem and attacker capability. Ubuntu says these families can permit local privilege escalation and potentially container escape; the prerequisite configuration differs by CVE.

### Family mapping

| Family | CVE(s) | Component and qualification question |
|---|---|---|
| Copy Fail | CVE-2026-31431 | `crypto/algif_aead`: establish whether AF_ALG AEAD is available to an untrusted local user/workload. |
| Dirty Frag | CVE-2026-43284, -43500, -45998, -46000 | Shared paged socket-buffer fragments in XFRM/ESP and RxRPC paths. Establish use/availability of IPsec ESP and/or RxRPC, plus untrusted local/container code; one fixed CVE does not clear the others. |
| Fragnesia | CVE-2026-43503, -46300 | Lost `SKBFL_SHARED_FRAG` state in fragment transfer/coalescing can let ESP process shared pages in place. Establish ESP/XFRM availability and the named networking paths. |
| DirtyClone | CVE-2026-43503 | Ubuntu's name for the CVE-2026-43503 variant; do not count it twice. Its publication says the same module-blocking mitigations used for Dirty Frag/Fragnesia protect it. |
| pedit COW | CVE-2026-46331 | `net/sched` pedit action: determine whether traffic-control pedit rules are configured and whether an attacker can influence the relevant networking path. |

## Detection

1. On each host and container node, record `uname -r`, architecture, kernel flavor, installed package version, booted package, and vendor advisory status. A container image does not provide its own kernel.
2. Review the active kernel configuration and loaded/built-in modules for AF_ALG/`algif_aead`, XFRM/ESP (`esp4`/`esp6`), RxRPC, and traffic control/pedit. Module presence alone does not prove reachability; a missing module listing does not rule out a built-in feature.
3. Inventory IPsec/ESP policies, RxRPC consumers, traffic-control configuration (`tc`), container workloads, CI runners, and users that can run untrusted local code. Confirm privileges and namespaces with the actual platform policy.
4. Preserve kernel, audit, orchestration and network-policy logs for unexpected privilege transitions, modified configuration or page-cache/file-integrity anomalies. Kernel panics, an ESP error, or a generic privilege change are not unique indicators; absence of logs or alerts does not establish safety.

Do not run published local-root proofs of concept, send crafted packets, or change production `tc`/IPsec rules merely to determine applicability.

## Remediation

Install the vendor-supported kernel package that explicitly covers every applicable CVE and **reboot into it**. A downloaded package, an updated container image, or a fixed mainline version string is not proof that the running distribution kernel includes all backports. Apply normal workload and cluster drain procedures, and retain a tested rollback plan that does not reintroduce a vulnerable kernel.

Until a vendor package is available, reduce exposure by restricting untrusted local accounts, CI jobs and third-party container workloads. Where supported and operationally safe, disable unused AF_ALG, ESP/XFRM (`esp4`/`esp6`), RxRPC, or pedit configuration; validate service impact first, because disabling ESP breaks IPsec and module blacklisting cannot disable built-in code. These are temporary, family-specific controls—not a substitute for a fixed kernel and not a claim that every variant is mitigated.

Treat the two KEV-listed CVEs as priority remediation. CISA's due dates bind U.S. federal civilian agencies, but are a useful urgency signal for other operators. CVE-2026-46300's KEV entry calls for forensic triage; do not conflate that with proof that the other family CVEs are exploited.

### Ubuntu generic-kernel floors

The table captures the published `linux` status for supported Ubuntu releases from the individual CVE pages. Flavors (HWE, cloud, OEM, real-time, FIPS and appliance builds) have independent tracker rows and must be checked separately. A row's version is the highest floor among the cited family CVEs, not a claim that one USN covers every flavor.

| Ubuntu release | Generic `linux` qualification/fix floor |
|---|---|
| 26.04 LTS | CVE-2026-31431 is not affected; Dirty Frag/Fragnesia are fixed at `7.0.0-22.22`; pedit COW at `7.0.0-29.29`. Use `7.0.0-29.29` or later where all apply. |
| 24.04 LTS | Copy Fail `6.8.0-117.117`; Dirty Frag/Fragnesia `6.8.0-124.124`; pedit COW `6.8.0-137.137`. Use `6.8.0-137.137` or later where all apply. |
| 22.04 LTS | Copy Fail `5.15.0-179.189`; Dirty Frag/Fragnesia `5.15.0-181.191`; pedit COW `5.15.0-187.197`. Use `5.15.0-187.197` or later where all apply. |
| 20.04 LTS | Copy Fail `5.4.0-230.250` (Ubuntu Pro); Dirty Frag components vary, including `5.4.0-231.251` and `5.4.0-233.253` (Ubuntu Pro); pedit COW `5.4.0-234.254` (Ubuntu Pro). Confirm each exact tracker/flavor row. |

## Verification

- After the maintenance reboot, confirm `uname -r` is the intended vendor-fixed build and compare the running package to each relevant CVE tracker entry for the exact flavor.
- Confirm normal IPsec, RxRPC, cryptographic and traffic-control workloads using approved benign controls. Do not use an exploit to validate the update.
- If a feature was temporarily disabled, confirm it is actually unavailable from an authorized test context and document its restoration after patching.
- Record each host as fixed for every applicable CVE, feature removed, or unknown pending vendor mapping. “Fixed for Dirty Frag” alone is not a clearance for Fragnesia/DirtyClone or pedit COW.

## Compromise response

For suspected local-root or container-escape activity, isolate the host, preserve volatile evidence and off-host logs, investigate users/workloads, process ancestry, kernel faults, file-integrity changes and credentials reachable from the node, then rotate exposed credentials. Rebuild from trusted media when kernel-root compromise cannot be excluded. CISA explicitly requires forensic triage for CVE-2026-46300; a patch and reboot neither remove persistence nor prove no prior compromise.

## Sources

- [Ubuntu USN-8374-1][usn] — Ubuntu's confirmed family grouping and local/container impact statement.
- Ubuntu CVE trackers: [Copy Fail][copyfail], [Dirty Frag CVE-2026-43284][dirtyfrag1], [Dirty Frag CVE-2026-43500][dirtyfrag2], [Fragnesia/DirtyClone CVE-2026-43503][fragclone], [Fragnesia CVE-2026-46300][fragnesia], and [pedit COW][pedit] — component descriptions and per-release package status.
- [Ubuntu DirtyClone publication][dirtyclone] — CVE-2026-43503 alias and mitigation relationship.
- [CISA KEV JSON feed][kev] — catalog 2026.12.10, checked 2026-12-11.

[usn]: https://ubuntu.com/security/notices/USN-8374-1
[copyfail]: https://ubuntu.com/security/CVE-2026-31431
[dirtyfrag1]: https://ubuntu.com/security/CVE-2026-43284
[dirtyfrag2]: https://ubuntu.com/security/CVE-2026-43500
[fragclone]: https://ubuntu.com/security/CVE-2026-43503
[fragnesia]: https://ubuntu.com/security/CVE-2026-46300
[pedit]: https://ubuntu.com/security/CVE-2026-46331
[dirtyclone]: https://ubuntu.com/blog/dirtyclone-linux-vulnerability-fixes-available
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
