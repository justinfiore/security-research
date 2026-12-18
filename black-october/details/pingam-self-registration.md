# PingAM: self-service registration can collide with a reserved identity

**Last updated:** 2026-12-18 (America/New_York)

[Main PingAM summary](../black-october-2026.md#pingam-self-service-registration-can-collide-with-a-reserved-identity) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-133146](https://www.cve.org/CVERecord?id=CVE-2026-133146) is an improper-validation flaw in default, unhardened, self-hosted PingAM when a self-service registration journey is exposed in the top-level realm. Ping Identity says an attacker can register a username that collides with a reserved identity and obtain temporary, unintended elevated access. The stated scope includes standalone PingAM with PingIDM and ForgeOps deployments.

**Ping Identity, the CNA, rates it CVSS 4.0 9.5 Critical.** Its vector is `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:L/E:A`: network reachable, low complexity, no privileges or user interaction, but with the deployment conditions above present. Ping's `E:A` metric is Attacked. The CNA record identifies CWE-184 (incomplete list of disallowed inputs).

| PingAM line | Affected builds in the Ping CNA record |
|---|---|
| 8.1 | 8.1.0 through 8.1.1 |
| 8.0 | 8.0.0 through 8.0.2 |
| 7.5 | 7.5.0 through 7.5.3 |
| 7.4 | 7.4.0 through 7.4.2 |
| 7.3 | 7.3.0 through 7.3.3 |
| 7.2 | 7.2.0 through 7.2.2 |
| 7.1 | 7.1.0 through 7.1.4 |
| 7.0 | 7.0.0 through 7.0.2 |

The record's default status is `unaffected` for versions not enumerated above, but it names **no fixed release**. Ping's referenced advisory, SECADV202609, requires a Support and Partner Portal sign-in, so its remediation and any branch-specific fixed builds could not be verified publicly on 2026-12-18. Do not infer a fix from a release merely being outside an affected range; obtain the supported update path from Ping Identity.

**CISA KEV:** Listed — [CVE-2026-133146](https://www.cve.org/CVERecord?id=CVE-2026-133146) added 2026-12-17, federal due date 2026-12-20. The live feed marks ransomware use Unknown and forensic triage required. CISA's CVE ADP assessment records exploitation as active, not automatable, with total technical impact; neither that assessment nor the KEV entry names an actor, victim, indicator, or exploitation start date. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Private discovery | Unknown | The public CNA record does not provide a discovery or report date. |
| **CVE record published** | **2026-12-17 16:05:59 UTC** | Ping Identity published the CNA record and its CVSS 4.0 9.5 Critical assessment. [CVE record][cve] |
| **CISA KEV addition** | **2026-12-17; time/TZ unknown** | CISA listed the CVE, set the federal due date to 2026-12-20, and requires forensic triage. [KEV][kev] |
| Ping advisory access checked | 2026-12-18; time/TZ unknown | SECADV202609 directs readers to sign in to Ping's Support and Partner Portal. Its fixed-version and mitigation details were not publicly verifiable. [Ping advisory][advisory] |
| **Last updated** | **2026-12-18 (America/New_York)** | Initial guide from the Ping CNA record, CISA ADP data, KEV feed, and login-gated vendor advisory. |

## Detection

1. Inventory self-hosted PingAM, PingAM-with-PingIDM, and ForgeOps deployments. Record the deployed artifact version for every node and compare it to the branch-specific ranges above; image tags, installer names, and a downloaded update do not establish the running build. A version outside the listed ranges is not a substitute for Ping's confirmation of a fixed build.
2. Identify whether the deployment uses the default, unhardened configuration and whether any self-service registration journey is exposed in the **top-level realm**. This is a configuration and reachability check, not a safe/unsafe determination for unrelated PingAM features. Record external exposure, reverse proxies, and the administrators responsible before making a registration-flow change.
3. Preserve and review account-registration, identity-lifecycle, access, and administrative-audit records for unexpected registrations, usernames that collide with reserved identities, elevated-role assignments, and configuration changes to top-level-realm journeys. Correlate with legitimate onboarding and administrator activity. The primary sources do not supply CVE-specific log fields, indicators, or a public proof of concept.
4. CISA requires forensic triage for its federal audience. Missing logs, an absent collision, or no observed elevated session cannot rule out exploitation; retain relevant authentication and audit evidence before changing configuration or accounts.

## Remediation

1. Treat the KEV listing as urgent. Obtain [SECADV202609][advisory] through Ping support and use Ping's supported, branch-specific update instructions. The public CNA record identifies affected builds but **does not name a fixed release**, so do not present 8.1.2, 8.0.3, or any other newer-looking build as a verified fix without Ping's advisory or support confirmation.
2. Until Ping confirms and the organization deploys a fixed build, remove the stated attack precondition where business requirements permit: suspend public self-service registration journeys in the top-level realm and review the default deployment hardening. This follows the CNA's stated scope; it is not a publicly documented Ping workaround and may interrupt onboarding. Use change control, preserve the prior configuration, and test an approved registration flow in staging first.
3. Restrict PingAM administrative and registration endpoints to the networks and identities that need them, and remove unnecessary Internet exposure. This defense in depth does not remediate exposure from an allowed or compromised path.
4. U.S. federal civilian agencies must meet CISA's 2026-12-20 due date or follow the applicable BOD 26-04 guidance for cloud services or unavailable mitigations. Other operators should use that date as an urgency signal, not as a claim that it binds them.
5. Plan a supported update and rollback with Ping before maintenance. Back up configuration and confirm compatibility of PingAM, PingIDM, ForgeOps, custom journeys, and integrations. Rolling back to an affected build restores the known exposure; an update alone does not resolve a prior compromise.

## Verification

- Confirm the running artifact on every PingAM node is the exact build Ping identifies as fixed for that supported branch, then restart or redeploy as Ping's procedure requires. Do not substitute a release date or an unverified version comparison for that confirmation.
- Verify the top-level realm does not expose an unnecessary public self-service registration journey, or that the approved hardened replacement behaves as intended. Use benign staging registrations with non-reserved test identities; do not test a reserved-identity collision.
- Confirm normal authentication, approved registration, PingIDM/ForgeOps integrations, and audit logging after the change. Functional success and a fixed build do not establish that prior exploitation did not occur.

## Compromise response

Preserve PingAM, PingIDM, ForgeOps, identity-store, reverse-proxy, authentication, and audit records before cleanup. Investigate the affected time window for registrations that duplicate or resemble reserved identities, unexpected elevated access or role changes, changes to top-level-realm journeys, administrator sessions, API activity, and downstream application access granted by affected identities. Compare with approved provisioning records.

Disable or contain suspicious accounts through supported identity-management procedures, terminate sessions and tokens where the investigation warrants, and rotate credentials or secrets those accounts could reach. Review federation, OAuth/OIDC, directory, and administrative integrations for persistence, then rebuild or restore compromised components from trusted sources. Patching and disabling registration do not revoke access already granted or remove attacker-created identities.

## Sources

- [Ping Identity CNA CVE record][cve] — primary description, attack conditions, affected version ranges, CWE, CVSS 4.0 9.5 Critical vector, `E:A` exploit maturity, publication time, and vendor references.
- [Ping Identity advisory SECADV202609][advisory] — primary vendor advisory linked from the CNA record and KEV entry; access was sign-in gated when checked 2026-12-18, leaving public fixed-version and vendor-mitigation details unverified.
- [CISA KEV JSON feed][kev] — catalog 2026.12.17, listing and due dates, required action, ransomware status, and forensic-triage flag.
- [CISA ADP container in the CVE record][cve-json] — SSVC assessment: Exploitation active, Automatable no, Technical Impact total.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-133146
[advisory]: https://support.pingidentity.com/s/article/SECADV202609-Privilege-Escalation-through-Self-Service-Registration-in-PingAM-and-ForgeOps-Platform-deployments
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
[cve-json]: https://cveawg.mitre.org/api/cve/CVE-2026-133146
