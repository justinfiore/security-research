# pCloud Pass: an encrypted copy of the vault

**Last updated:** 2026-12-01 (America/New_York)

[Main pCloud Pass summary](../black-october-2026.md#pcloud-pass-an-encrypted-copy-of-the-vault) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-27 pCloud said on Reddit that a cyberattack against pCloud Pass had been contained. Its words, quoted by The Hacker News: "a small number of pCloud Pass user email addresses were exposed and login attempts were made." Customers had received new-device alerts naming a device called "pd", from addresses in pCloud's own network in Luxembourg, including accounts with two-factor authentication on.

A follow-up notice, which users reported receiving and which The Hacker News quotes, says "the attackers could see your account's email address (readable) and a fully encrypted copy of your pCloud Pass data (unreadable)." pCloud says the Master Password was not affected and was not disclosed, that the copy can be read only with that password, and that pCloud never stores it. pCloud signed out every active session and notified authorities. It tells users to turn on two-factor authentication, to change the Master Password anywhere else it is reused, and to change the passwords of important accounts such as email and banking.

No CVE is assigned, and pCloud has not named the vulnerability it says it patched. This guide did not read the customer notice on a pCloud page. The quotes are from The Hacker News, which links the Reddit threads. pCloud says its cloud storage service was not affected. A support reply on November 29 says the only information the attackers could see was the registration email address, which is narrower than the notice that describes an encrypted copy.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. pCloud says it contained the attack and has not said how many accounts were reached. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Attack contained | 2026-11-27; time unknown | pCloud on Reddit, as quoted. Email addresses exposed, login attempts made. |
| **Follow-up notice** | **by 2026-12-01; time unknown** | Users reported a notice saying an encrypted copy of the vault was visible. The Hacker News quotes it. Not read on a pCloud page. [Article][thn] |
| Support reply | 2026-11-29; time unknown | The only information seen was the registration email address. Narrower than the notice. |

## Detection

Nothing to inventory on a server you run. A pCloud Pass user who received a new-device alert, or whose session was signed out, is the person the notice addresses. An alert that names a device you do not recognize is the indicator. Reading the account's device list changes no state.

## Remediation

1. Nothing to install. pCloud has not named a version or a CVE.
2. Open the app or the site yourself. Do not follow a link in the alert. Remove a device you do not recognize.
3. Turn on two-factor authentication. If the Master Password is also used anywhere else, change it there. Change the passwords of the important accounts the vault holds, starting with email and banking.
4. Do not send the Master Password or the recovery words to anyone. pCloud says it never asks for them by email, phone, or chat.

## Verification

- The account's device list shows only devices you recognize, and two-factor authentication is on.
- There is no software version to check.

## Compromise response

pCloud says the Master Password was not taken and that the copy is unreadable without it. A copy that was taken can still be guessed offline, away from the service's limits, which is why a weak or reused Master Password matters. The notice does not say how many accounts were reached. Watch for messages that cite this incident and ask for the Master Password.

## Sources

- [The Hacker News, November 28, updated][thn] — quotes pCloud's Reddit statement of November 27 and the follow-up notice: an encrypted copy of the vault was visible, the Master Password was not. Sessions revoked. This guide did not read the notice on a pCloud page.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30. No CVE is assigned, so KEV does not apply.

[thn]: https://thehackernews.com/2026/11/pcloud-password-manager-hit-by-cyber.html
