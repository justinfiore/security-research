# HashiCorp HCP Terraform: unauthorized access and service suspension

**Last updated:** 2026-12-11 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

HashiCorp says it identified unauthorized access within HCP Terraform, previously Terraform Cloud and Terraform SaaS, and suspended HCP Terraform services to contain it. At publication, it had not said whether any client or client data was affected and said it would notify clients if it determined an impact. The related CI investigation found malicious activity on 2026-12-05; HashiCorp says its release checks found no evidence that published community or enterprise releases were compromised. Self-managed and on-premises products are out of scope for the HCP Terraform access.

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
| **Last updated** | **2026-12-11 (America/New_York)** | The status page remains investigating/full outage; HashiCorp has not established customer-data impact in the published material. |

## Detection

1. Determine whether the organization uses HCP Terraform or HCP Waypoint. HashiCorp's status incident identifies those components; self-managed and on-premises Vault, Terraform, Packer, Boundary, Consul, and Nomad are out of scope for this access incident.
2. Review the HCP Terraform organization for the secrets it holds and review cloud audit logs for unfamiliar use of credentials that may have been available to it. This is precautionary: HashiCorp has not said customer data was accessed.
3. For the related CI incident, review relevant logs for the five indicators HashiCorp publishes: `154.192.25[.]245`, `32.197.127[.]15`, `84.75.40[.]249`, `euploading[.]com`, and `app.lhr[.]life`.
4. An absent indicator or a lack of a customer notice cannot prove that a credential or client data was not accessed; the investigation remains ongoing.

## Remediation

1. Treat HCP Terraform as unavailable until HashiCorp restores the service. Do not disable controls or move state or secrets to an unverified replacement merely to resume runs.
2. Pin Terraform and provider dependencies with Terraform dependency lock files, use official distribution channels, and temporarily avoid automated upgrades while HashiCorp's CI investigation continues.
3. Prepare to rotate credentials stored in or reachable from HCP Terraform if HashiCorp identifies client impact. Do not rotate indiscriminately without a recovery plan; rotation can interrupt infrastructure automation.
4. HashiCorp says the integrity of releases on `releases.hashicorp.com` and IBM Passport Advantage, its maintained Terraform providers, and Vault plugins has been verified. This finding does not apply to third-party, community, or partner providers, which it says are outside its CI and signing processes.

## Verification

- Confirm that automation uses dependency lock files and official provider distribution channels before re-enabling unattended upgrades.
- Confirm that a documented owner and recovery procedure exists for each credential held by HCP Terraform, so a targeted rotation can be completed if HashiCorp contacts the organization.
- Check HashiCorp's status page and security bulletin for an explicit service-restoration and impact update. A successful local Terraform command does not demonstrate that HCP Terraform is restored or that its data was not accessed.

## Compromise response

If HashiCorp identifies impact to an organization or its client data, rotate the affected credentials at their issuing systems, revoke active sessions where supported, and review cloud and infrastructure audit records from the period HashiCorp identifies. Preserve HCP Terraform run, state-access, and cloud audit evidence before changing retention. The current public notices do not identify customer-data access, an attacker, an access method, or a restoration date; do not treat the service suspension itself as proof that every HCP Terraform secret was exposed.

## Sources

- [HashiCorp status: unauthorized access within HCP Terraform, 2026-12-09][status] — service suspension, in-scope HCP components, and current impact statement.
- [HashiCorp HCSEC-2026-64, updated 2026-12-09][bulletin] — CI investigation, release-integrity findings, precautionary guidance, and indicators.
- [Terraform dependency lock file documentation][lock] — HashiCorp's lock-file guidance referenced by the bulletin.

[status]: https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W
[bulletin]: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844
[lock]: https://developer.hashicorp.com/terraform/language/files/dependency-lock
