# HashiCorp HCP Terraform: unauthorized access and service suspension

**Last updated:** 2026-12-13 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

HashiCorp says it identified unauthorized access within HCP Terraform, previously Terraform Cloud and Terraform SaaS, and suspended HCP Terraform services to contain it. On 2026-12-11, it confirmed that a small subset of customers was impacted and that it notified those customers directly. HCP Terraform remains suspended while HashiCorp performs security hardening before restoring service. The related CI investigation found malicious activity on 2026-12-05; HashiCorp says its release checks found no evidence that published community or enterprise releases were compromised. Self-managed and on-premises products are out of scope for the HCP Terraform access.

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
| CI malicious activity identified | 2026-12-05; time unknown | HashiCorp says it contained activity involving CI systems and began investigating credentials used for build, signing, and distribution. [HCSEC-2026-64][bulletin] |
| CI bulletin published | 2026-12-07; time unknown | HashiCorp recommends log review, locked dependencies, official distribution channels, and temporarily avoiding automated upgrades while investigation continues. |
| HCP Terraform access identified and service suspended | 2026-12-09 16:13 UTC | HashiCorp says it identified unauthorized access in HCP Terraform and suspended services. [Status][status] [HCSEC-2026-64][bulletin] |
| HCP Terraform impact and hardening update | 2026-12-11 18:25 UTC | HashiCorp says a small subset of customers was impacted and directly notified. HCP Terraform remains suspended while it performs security hardening before restoration. [Status][status] [HCSEC-2026-64][bulletin] |
| **Last updated** | **2026-12-13 (America/New_York)** | Added HashiCorp's confirmed small-subset impact and ongoing suspension. |

## Detection

1. Determine whether the organization uses HCP Terraform or HCP Waypoint. HashiCorp's status incident identifies those components; self-managed and on-premises Vault, Terraform, Packer, Boundary, Consul, and Nomad are out of scope for this access incident.
2. Review the HCP Terraform organization for the secrets it holds and review cloud audit logs for unfamiliar use of credentials that may have been available to it. This is precautionary: HashiCorp confirms that a small subset of customers was impacted, but has not described the impact or said customer data was accessed.
3. For the related CI incident, review relevant logs for the five indicators HashiCorp publishes: `154.192.25[.]245`, `32.197.127[.]15`, `84.75.40[.]249`, `euploading[.]com`, and `app.lhr[.]life`.
4. An absent indicator or a lack of a customer notice cannot prove that a credential or client data was not accessed; the investigation remains ongoing.

## Remediation

1. Treat HCP Terraform as unavailable until HashiCorp restores the service. Do not disable controls or move state or secrets to an unverified replacement merely to resume runs.
2. Pin Terraform and provider dependencies with Terraform dependency lock files, use official distribution channels, and temporarily avoid automated upgrades while HashiCorp's CI investigation continues.
3. If HashiCorp directly notified the organization of impact, follow its instructions and rotate the affected credentials at their issuing systems. Other HCP Terraform customers should prepare a recovery plan for credentials stored in or reachable from the service; do not rotate indiscriminately, because rotation can interrupt infrastructure automation.
4. HashiCorp says the integrity of releases on `releases.hashicorp.com` and IBM Passport Advantage, its maintained Terraform providers, and Vault plugins has been verified. This finding does not apply to third-party, community, or partner providers, which it says are outside its CI and signing processes.

## Verification

- Confirm that automation uses dependency lock files and official provider distribution channels before re-enabling unattended upgrades.
- Confirm that a documented owner and recovery procedure exists for each credential held by HCP Terraform, so a targeted rotation can be completed if HashiCorp contacts the organization.
- Check HashiCorp's status page and security bulletin for an explicit service-restoration and impact update. A successful local Terraform command does not demonstrate that HCP Terraform is restored or that its data was not accessed.

## Compromise response

If HashiCorp directly notifies an organization of impact, rotate the affected credentials at their issuing systems, revoke active sessions where supported, and review cloud and infrastructure audit records from the period HashiCorp identifies. Preserve HCP Terraform run, state-access, and cloud audit evidence before changing retention. The current public notices do not describe the customer impact or identify customer data that was accessed, an attacker, an access method, or a restoration date; do not treat the service suspension itself as proof that every HCP Terraform secret was exposed.

## Sources

- [HashiCorp status: unauthorized access within HCP Terraform, updated 2026-12-11][status] — small-subset customer impact and direct notification; HCP Terraform remains investigating/full outage and suspended during hardening.
- [HashiCorp HCSEC-2026-64, updated 2026-12-11][bulletin] — small-subset customer impact and direct notification, service hardening and restoration status, CI investigation, release-integrity findings, precautionary guidance, and indicators.
- [Terraform dependency lock file documentation][lock] — HashiCorp's lock-file guidance referenced by the bulletin.

[status]: https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W
[bulletin]: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844
[lock]: https://developer.hashicorp.com/terraform/language/files/dependency-lock
