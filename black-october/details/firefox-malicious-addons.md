# Firefox add-ons: Banco do Brasil corporate-banking credential-theft campaign

**Last updated:** 2026-12-15 (America/New_York)

[Main Firefox add-ons campaign summary](../black-october-2026.md#firefox-add-ons-banco-do-brasil-corporate-banking-credential-theft-campaign) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**No CVE is assigned, and this is a malicious-add-on campaign rather than a Firefox version vulnerability.** Socket's December 14 technical research says 19 Firefox add-ons, presented as Banco do Brasil support/diagnostic tools, targeted the bank's corporate (PJ) customers. Its code analysis describes credential and session-data collection, fake account-password dialogs, and later remote-controlled overlays that could collect one-time codes. Socket says it analyzed 89 versions published from 2026-02-11 through 2026-12-07 and did not observe collection in a live session. These campaign and capability statements are Socket research, not Mozilla findings.

Mozilla primary evidence is narrower. The AMO API record for `portalcliente@bb.com.br` returned `status: public` when read on 2026-12-15; it identifies the listing as **BBModulo Gerente**, gives current version 1.0.6, and shows permissions including `webRequest`, `webRequestBlocking`, `cookies`, `storage`, `tabs`, `management`, and `*://*/*`. Its Portuguese listing text says it captures authentication requests (`login/token`). That record does not say the extension is malicious or verify Socket's campaign attribution. Separately, Mozilla's block API and block page identify only `diagnostico-usuario@websessiondiagnostic.com` as restricted for deceptive, misleading, or fraudulent functionality. The page says an installed copy is disabled but a user may enable it again at their own risk. It is evidence of Mozilla action on that one add-on ID, not confirmation that Mozilla has verified the other 19 Socket-linked listings or the campaign as a whole.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Socket reports campaign capabilities from code analysis and says it did not observe collection in a live session. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Add-on IDs to investigate](#add-on-ids-to-investigate)
  - [Network and behavioral indicators](#network-and-behavioral-indicators)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| Earliest Socket-listed add-on | 2026-02-11; time/TZ unknown | Socket identifies `verificacao-chavej@chavejverificacao.com` 3.2.5 as the first of the analyzed listings. |
| Fake account-password dialog | 2026-03-03; time/TZ unknown | Socket says a build added a Banco do Brasil-lookalike dialog that hid the bank's real password box. |
| Manifest V2 collection build | 2026-08-17; time/TZ unknown | Socket says `diagnostico-usuarios@websessiondiagnostic.com` 4.1.0 introduced all-site input, cookie, and browser-storage collection. |
| Mozilla restriction of a related ID | 2026-08-28 19:11:07 UTC | Mozilla created the block record for `diagnostico-usuario@websessiondiagnostic.com`; its reason is deceptive, misleading, or fraudulent activity/functionality. The record is not an assertion about every Socket-listed ID. [Block API][mozilla-block-api] |
| Remote-overlay capability | 2026-09-29; time/TZ unknown | Socket says the analyzed code could render actor-supplied full-screen HTML and return entered values. |
| Faster command polling | 2026-10-06; time/TZ unknown | Socket reports command polling as often as every 1.5 seconds in later builds. |
| Encrypted C2 traffic | 2026-10-19; time/TZ unknown | Socket reports AES-256-GCM C2 traffic beginning in this generation. |
| Last analyzed public version | 2026-12-07; time/TZ unknown | Socket's reported analysis window ends here. |
| AMO record update for one Socket-listed ID | 2026-12-11 12:56:51 UTC | The AMO API says BBModulo Gerente 1.0.6 was reviewed and last updated at this time. It is a listing update, not a Mozilla malware finding. [AMO API][amo-api] |
| Public technical report | 2026-12-14; time/TZ unknown | Socket published its campaign analysis. [Socket][socket] |

## Detection

Treat an installation of any ID below as an incident lead. These are Socket's campaign associations, not a Mozilla-provided campaign blocklist. Inventory Firefox profiles and managed-extension inventories first; `about:support` shows installed add-on IDs, and Mozilla's Enterprise documentation identifies it as a way to obtain locally installed extension IDs. Do not visit the listed domains or download an XPI to test a production browser.

### Add-on IDs to investigate

Socket associates these 19 AMO IDs with the campaign:

- `verificacao-chavej@chavejverificacao.com`
- `chavej-verificacao-completa@chavejverificacao.com`
- `diagnostico-usuario@chavejverificacao.com`
- `diagnostico-usuarios@websessiondiagnostic.com`
- `cliente-usuario@chavejverificacao.com`
- `empresas@diagnosticoweb.com`
- `cliente@chronvera.com`
- `chronverasedan@unosedan.com`
- `corsasedan@corsasedan.com`
- `cliente@bb.com.br`
- `auditoria@bb.com.br`
- `portal@bb.com.br`
- `gestor@bb.com.br`
- `parte@bb.com.br`
- `juridica@bb.com.br`
- `aporte@bb.com.br`
- `grupo@bb.com.br`
- `seg@bb.com.br`
- `portalcliente@bb.com.br`

Also investigate the separately Mozilla-restricted `diagnostico-usuario@websessiondiagnostic.com`. Do not treat an arbitrary `@bb.com.br` extension ID as proof of compromise: Socket reports that ten of its listed IDs use that suffix, but the suffix alone is not a verified indicator.

For the current AMO record of `portalcliente@bb.com.br`, compare the installed version and extension ID with the record rather than trusting the display name. The record read on 2026-12-15 names the add-on BBModulo Gerente and reports version 1.0.6, file SHA-256 `f5d1bf19bc89c7a2da36e3c2654cde618fbad63cd5fc73d42aebca0ba3de694c`, and the broad permissions noted above. This confirms that particular AMO metadata, not Socket's behavioral conclusions.

### Network and behavioral indicators

Socket's IOC section supplies the complete 53-domain C2 list and version hashes. Prioritize a historical DNS, proxy, and endpoint-telemetry search for the Socket-listed C2 infrastructure—not a live network probe—especially `api.chavejverificacao.com`, `api.websessiondiagnostic.com`, and the campaign's `api.<domain>/api/` pattern. Defang indicators in tickets and blocklists where required by local tooling.

Socket reports that later builds used PHP routes including `remote-commands.php`, `dispatch.php`, `e06.php`, and `nx06.php`, and may send frequent command polls and heartbeats. Where authorized TLS inspection exists, Socket also identifies `X-Transport-Enc: v1`, `X-Cache-Tag: v1`, `X-Poll-Type`, and JSON envelopes containing `v`, `iv`, and `ct` as analysis leads. These are research-derived indicators, not Mozilla detection signatures; their absence, encrypted traffic, missing telemetry, or a removed add-on does not establish that no collection occurred.

For affected time windows, review account and browser telemetry for unexpected Banco do Brasil corporate-bank login activity, session changes, transfers, or authentication challenges, and review all sites whose credentials were entered in the same Firefox profile. Socket describes phase-two builds as collecting form input, cookies, localStorage, and sessionStorage across sites; this broad scope is code-analysis evidence, not confirmation that any particular value was exfiltrated.

## Remediation

1. **Remove and block the exact identified IDs.** On an affected endpoint, preserve the extension ID, version, installation time, and relevant browser/security telemetry according to incident procedures before removing the add-on. Then remove it in `about:addons`. For managed Firefox, set a per-ID `ExtensionSettings` policy with `"installation_mode": "blocked"`; Mozilla documents that this prevents installation and removes an already installed extension. Use the IDs above, not an unreviewed wildcard based only on an email-domain suffix. Consider an allowlist for browsers used for corporate banking.
2. **Do not follow unsolicited "support" instructions.** Socket describes a lure in which supposed Banco do Brasil support asks a victim to install a diagnostic extension and, in early builds, provide an activation code. Contact Banco do Brasil only through independently verified official channels; do not grant an extension access to a restricted banking site because a caller requests it.
3. **Contain and recover credentials from a clean device.** If an identified add-on was installed, change Banco do Brasil corporate credentials, notify the bank, request session invalidation, and review or reverse unauthorized activity using the bank's established process. If a one-time code was entered into an unexpected overlay, ask the bank what re-enrollment or transaction-authorization recovery is required.
4. **Rotate the broader browser-exposure set.** Socket's phase-two analysis includes all-site typed values, cookies, and browser storage. From a clean device, reset credentials used in that Firefox profile during the exposure period, revoke sessions where available, and rotate any credentials or API tokens stored in affected web applications. Removing the add-on does not revoke already copied cookies or credentials.
5. **Do not rely on a Firefox update as cleanup.** This is not an unpatched Firefox version flaw. Update Firefox under normal patch management, but removal, policy enforcement, credential/session recovery, and investigation are the campaign-specific actions.

## Verification

- Confirm `about:addons` and `about:support` show none of the 19 Socket-listed IDs or Mozilla-restricted related ID. Verify all Firefox profiles and managed/user contexts, not only the profile that first reported the alert.
- For managed endpoints, inspect `about:policies` and the deployed policy source to confirm the exact IDs are blocked. Mozilla's documented `ExtensionSettings` behavior removes already installed extensions when `installation_mode` is `blocked`; record the policy result on each endpoint.
- Confirm with Banco do Brasil, through an independently verified channel, that the relevant corporate accounts, sessions, and authentication devices have been recovered according to its instructions. Confirm resets were performed from a clean device.
- Review the relevant historical telemetry for the Socket IOCs and retain findings. A clean current extension inventory, successful policy application, or absence of an IOC does not prove earlier data collection or unauthorized banking activity did not occur.

## Compromise response

Treat a confirmed installation as potential browser and account compromise, not merely an unwanted extension. Preserve the extension metadata and relevant endpoint, DNS/proxy, Firefox, identity-provider, and bank-account evidence before normal retention periods erase it. Scope the investigation to the installed version and dates, every account used in the profile, possible browser-stored secrets and sessions, and Banco do Brasil corporate accounts.

Escalate possible unauthorized transfers or account changes to Banco do Brasil immediately through independently verified channels. Coordinate credential resets, session invalidation, transaction review, and any required authorization-device replacement with the bank and the organization’s fraud/incident-response processes. If evidence shows active misuse, isolate the endpoint as appropriate and rebuild or otherwise remediate it under the organization’s endpoint-response procedures. A browser extension can access sensitive data without leaving a traditional executable payload; conversely, Socket's code findings and a Mozilla restriction do not prove compromise of a specific user or account.

## Sources

- [Socket technical research][socket] — campaign scope, timeline, add-on IDs, analyzed code capabilities, hashes, C2 list, and its statement that researchers did not observe collection in a live session. This is the source for campaign-specific behavioral claims.
- [Mozilla AMO API record for `portalcliente@bb.com.br`][amo-api] — public listing status, name, version, timestamp, file hash, permissions, and listing text for that single add-on record. It does not label the listing malicious.
- [Mozilla block page for `diagnostico-usuario@websessiondiagnostic.com`][mozilla-block-page] — Mozilla's policy reason, restriction behavior, and re-enable warning for that one add-on.
- [Mozilla block API for `diagnostico-usuario@websessiondiagnostic.com`][mozilla-block-api] — record creation timestamp, add-on ID, policy reason, and soft-blocked versions.
- [Mozilla Firefox Enterprise `ExtensionSettings` reference][extension-settings] — exact-ID policy behavior and local extension-ID inventory guidance.
- [CISA KEV JSON feed][kev] — KEV is CVE-based; no CVE is assigned to this campaign.

[socket]: https://socket.dev/blog/malicious-firefox-add-ons-banco-do-brasil
[amo-api]: https://addons.mozilla.org/api/v5/addons/addon/portalcliente@bb.com.br/
[mozilla-block-page]: https://addons.mozilla.org/en-US/firefox/blocked-addon/diagnostico-usuario@websessiondiagnostic.com/
[mozilla-block-api]: https://addons.mozilla.org/api/v5/blocklist/block/diagnostico-usuario@websessiondiagnostic.com/
[extension-settings]: https://mozilla.github.io/enterprise-admin-reference/reference/policies/extensionsettings/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
