# MSI: suspected unauthorized access to membership service

**Last updated:** 2026-12-11 (America/New_York)

[Main MSI incident summary](../black-october-2026.md#msi-suspected-unauthorized-access-to-membership-service) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-07, MSI said it had detected **suspected** unauthorized access to its membership-service system that may involve certain member data. MSI says it disabled the access channel suspected to be associated with the incident and is reviewing relevant systems and data to determine the cause and scope.

MSI does not identify the access method, data categories, number of members, affected countries, period of access, or any required member action. The suspected access is an incident under investigation, not confirmation that a particular member's data was accessed.

No CVE is assigned and no vendor or CNA score has been published. This is an incident involving MSI's membership service, not a disclosed product vulnerability.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. MSI reports suspected unauthorized access and an ongoing scope investigation. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public statement** | **2026-12-07; time/TZ unknown** | MSI reports suspected unauthorized access, disabled the suspected access channel, and began a review of systems and data. [MSI statement][statement] |

## Detection

1. MSI's statement supplies no member lookup, indicator, data category, or account list. A membership account's existence does not establish that it was involved.
2. Treat unsolicited messages that cite this incident as untrusted. Verify any MSI notice by opening an official MSI site or support channel yourself, rather than following the message's links or phone number.
3. Review an MSI membership account's sign-in and profile information for unrecognized changes if the service exposes that history. The public statement does not say whether such history is available or whether it detects this incident.

## Remediation

1. MSI has not instructed members to reset passwords, rotate product keys, or install software. Do not present any of those as a confirmed MSI requirement.
2. Use a unique password for the membership account and enable any MSI account protections that MSI makes available. If a password was reused elsewhere, changing it there is prudent account hygiene, not evidence that MSI confirms it was exposed.
3. Await MSI's promised further information and notifications based on its investigation and applicable regulatory requirements. Use only instructions that MSI sends or publishes through an official channel.

## Verification

- Verify any requested action against MSI's published statement or a notice delivered through an established account channel.
- A successful sign-in, unchanged profile, or absence of a notification does not establish that no data was involved; MSI has not published the scope.

## Compromise response

Preserve suspicious messages, account-change notices, and relevant login history. Report suspected account takeover through MSI's official support path and reset credentials if MSI directs it or if unauthorized use is observed. The public statement does not identify credentials or other data as accessed, so do not claim that a particular data type was exposed.

## Sources

- [MSI Statement Regarding Member Data Security][statement] — MSI, 2026-12-07. Suspected unauthorized access, disabled suspected access channel, and investigation of cause and scope.

[statement]: https://www.msi.com/news/detail/MSI-Statement-Regarding-Member-Data-Security-150392
