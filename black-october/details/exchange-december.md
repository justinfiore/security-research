# Microsoft Exchange Server: OWA cross-site scripting

**Last updated:** 2026-12-10 (America/New_York)

[Main summary](../black-october-2026.md#microsoft-exchange-server-owa-cross-site-scripting) · [Main TOC](../black-october-2026.md#table-of-contents)

Microsoft rates [CVE-2026-145693](https://www.cve.org/CVERecord?id=CVE-2026-145693) **Critical**, CVSS 3.1 **9.3** (temporal 8.6), vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:N`. An unauthenticated attacker can send a specially crafted email; when a recipient views it in Outlook on the web (OWA), with the required user interaction, script can run in that user's session and read or send mail as the user. Microsoft reports exploitation detected, not public disclosure before its advisory. [Microsoft advisory][msrc]

All update levels of on-premises **Exchange Server Subscription Edition (SE)** are affected. Exchange Online is not affected. Exchange Server 2016 and 2019 are unsupported and Microsoft says to consider them permanently vulnerable. The mitigation is not a permanent fix; Microsoft says a security update for SE is forthcoming. [Exchange Team][blog]

**CISA KEV:** Listed — [CVE-2026-145693](https://www.cve.org/CVERecord?id=CVE-2026-145693) added 2026-12-07, federal due date 2026-12-10. Ransomware campaign use is unknown; CISA specifies forensic triage. The federal due date applies to U.S. federal civilian agencies. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | No date established in the reviewed Microsoft sources. |
| Disclosure and exploitation | 2026-12-06; time/TZ unknown | Microsoft published the advisory and reported exploitation detected; exploitation start is unknown. [Advisory][msrc] |
| Automatic mitigation propagated | 2026-12-07; time/TZ unknown | Microsoft said the updated EM Service definition had propagated and the EOMT script was updated. [Exchange Team][blog] |
| CISA KEV listing | 2026-12-07; time/TZ unknown | Federal due date 2026-12-10; forensic triage specified. [KEV][kev] |
| Permanent security update | Not yet available as of 2026-12-10 | Microsoft says it will release an SE update; no fixed build or release date is specified. [Exchange Team][blog] |

## Detection

1. Inventory every on-premises Exchange server, its role and exact build using Microsoft's [build-number guidance](https://learn.microsoft.com/exchange/new-features/build-numbers-and-release-dates). All SE update levels are affected; identify unsupported 2016/2019 separately. Identify where OWA is reachable and who can access it, including through proxies.
2. Check EM Service status and applied mitigations on each SE server using [Microsoft's viewing guidance](https://learn.microsoft.com/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-emergency-mitigation-service) and the [Exchange Health Checker](https://aka.ms/ExchangeHealthChecker) HTML report's EEMS section. Older-than-June-2026 builds cannot check for new EM mitigations. An enabled service alone does not prove the mitigation was applied.
3. Preserve and review available Exchange, OWA/IIS, mail-flow and mailbox audit logs for suspicious messages, anomalous OWA sessions, unexpected message reads or sends, and related account activity. Correlate timestamps, users, clients and source addresses with normal activity. Microsoft does not provide a definitive indicator in the reviewed advisory; neither a suspicious event alone nor an absence of logs establishes exploitation or safety.

## Remediation

1. **Immediately apply and verify the emergency mitigation.** For SE servers updated to June 2026 or later, Microsoft recommends enabling the Exchange Emergency Mitigation (EM) Service; its published definition applies the mitigation automatically. The same mitigation was previously released for [CVE-2026-42897](https://www.cve.org/CVERecord?id=CVE-2026-42897); servers on which it remains applied are already mitigated. Confirm on each server rather than assuming propagation succeeded. [Exchange Team][blog]
2. If EM Service cannot be used, including disconnected environments, obtain the latest [Exchange on-premises Mitigation Tool (EOMT)](https://aka.ms/UnifiedEOMT) through an approved transfer process and run it from an elevated Exchange Management Shell. The updated Exchange Team instructions specify:

   ```powershell
   # Single server
   .\EOMT.ps1 -CVE "CVE-2026-145693"

   # All non-Edge servers
   Get-ExchangeServer | Where-Object { $_.ServerRole -ne "Edge" } | .\EOMT.ps1 -CVE "CVE-2026-145693"
   ```

   The MSRC advisory instead specifies `CVE-2026-42897` as the manual EOMT argument for the same mitigation. The Exchange Team says EOMT was fully updated on December 7 and its current examples use `CVE-2026-145693`; use its current instructions and verify the result rather than assuming either invocation succeeded. [Advisory][msrc] · [Exchange Team][blog]
3. **The CSP mitigation does not protect Internet Explorer or Microsoft Edge in Internet Explorer mode.** Prevent OWA access through those clients and use a supported modern browser; verify the restriction in your environment. Treat the mitigation as interim, not a patch. If it cannot be applied or verified, restrict OWA exposure or discontinue affected access while arranging a supported path.
4. Watch Microsoft's advisory for the permanent SE security update and apply it when available, following its prerequisites and deployment instructions on every affected server. Migrate unsupported Exchange 2016/2019 to a supported platform; do not assume they will receive a fix. Reassess mitigation removal only according to Microsoft instructions after the permanent update is verified. Microsoft identifies possible impacts to calendar printing, inline images, published calendars and OWACalendar.Proxy health monitoring; plan and test around these limitations. [Exchange Team][blog]

## Verification

- Confirm each server's actual installed build and applied mitigation via the EM Service records and Health Checker; investigate errors and missing or stale results. Check all servers, including those reached through load balancers. For manually mitigated servers, review EOMT output and the applied-mitigation state; a successful script launch alone is not proof.
- Test normal OWA sign-in, mail and calendar functionality with a benign test message in an approved modern browser, and confirm the IE/IE-mode restriction. Check for the documented mitigation side effects. Do not use a live exploit or send a malicious test message to production.
- When a permanent update ships, verify the installed running build and any vendor-required restart on every server against Microsoft's published fixed build; retest normal functionality. Mitigation or patch verification does not establish that earlier compromise did not occur.

## Compromise response

Preserve relevant mailbox, mail-flow, OWA/IIS and identity logs and potentially suspicious messages before retention expires. Triage affected accounts and sessions, unexpected mail access or sending, mailbox rules and forwarding, and downstream access; scope and contain suspected activity under the incident response plan. Invalidate affected sessions and reset or rotate credentials as appropriate, restore trusted configurations, and notify affected parties according to policy. CISA's KEV entry calls for [forensic triage](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk); federal agencies should follow the applicable directive. Applying the mitigation does not evict an attacker or undo mailbox access.

## Sources

- [Microsoft Security Response Center advisory][msrc] — severity, affected product, exploitation, attack conditions and mitigation limitations; checked 2026-12-10.
- [Exchange Team mitigation and update guidance][blog] — affected versions, December 7 mitigation update, current EOMT commands, side effects and forthcoming permanent update; checked 2026-12-10.
- [CISA KEV JSON feed][kev] — listing, federal due date, required action, ransomware status and forensic triage; checked 2026-12-10.

[msrc]: https://msrc.microsoft.com/security-guidance/advisory/CVE-2026-145693
[blog]: https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
