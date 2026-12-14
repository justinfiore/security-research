# PLL LOT: external complaint-system supplier incident

**Last updated:** 2026-12-14 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Polska Grupa Lotnicza (PGL) says a cyberattack affected an external supplier that supports PLL LOT's complaint-handling systems. According to PGL's preliminary findings, the attackers used login credentials compromised at that supplier to gain unauthorized access to part of the carrier's data. PGL says its security systems detected the threat and access was immediately blocked, significantly limiting the incident's scale. PGL says its experts are helping PLL LOT determine the exact scope of information obtained and further secure infrastructure, in cooperation with state cybersecurity institutions.

The public notice does not identify the supplier, the compromised credential type, the attack or detection time, the affected system beyond complaint handling, data categories, the number of affected people or records, the access period, or whether any particular passenger's data was obtained. It gives no indicators, customer lookup, notification criteria or customer credential-reset instruction. It also does not say that the investigation is complete, that all access has ended, or that no information was copied. “Significantly limited” is PGL's description, not a published count or a guarantee that no data was obtained.

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Response steps](#response-steps)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Cyberattack and unauthorized access | Unknown | PGL does not publish the incident, detection, containment, or access timestamps. It describes the credential compromise and unauthorized access as preliminary findings. [PGL notice][notice] |
| Access blocked | Unknown | PGL says access was immediately blocked after its security systems detected the threat. The notice does not state a time or establish the full scope of access before blocking. [PGL notice][notice] |
| **Public notice** | **2026-12-12 14:55:25 UTC** | Publication timestamp in the page's structured metadata. The rendered notice itself states no date, time, or timezone. [PGL notice][notice] |
| **Last updated** | **2026-12-14 (America/New_York)** | The public notice says scope determination and infrastructure-security work continue. |

## Detection

1. PGL provides no public indicator, affected-passenger list, account lookup, or account-specific notification process. A passenger cannot use this notice to determine whether their data was obtained.
2. Treat unexpected messages about a LOT complaint, refund, booking, password, payment, or document as untrusted until confirmed through an independently obtained official LOT contact channel. Information from a complaint process could make an impersonation attempt more convincing, but the notice does not disclose what data was accessed.
3. A missing notice, normal account access, or no suspicious message is not evidence that a person's information was outside the accessed data. PGL has not published affected-person criteria or notification plans.

## Response steps

1. There is no customer-side software patch or credential-rotation instruction in PGL's notice. Do not reset a LOT password, cancel travel, or disclose payment information solely in response to an unsolicited message that cites this incident.
2. If a message requests a password, payment-card detail, one-time code, identity document, refund-bank detail, or remote access, do not use its link, attachment, reply address, or phone number. Reach LOT through contact information obtained independently from its official website or existing booking documentation.
3. Follow a direct, independently verified notice from LOT or the responsible organization if one arrives. The public notice does not identify a contact or remediation process for affected passengers.
4. Organizations that operate the affected carrier or supplier systems should preserve relevant authentication, application, access, and security-system records; revoke or rotate the supplier credentials implicated by their own investigation; and coordinate containment and notification through their incident-response, legal, privacy, and competent-authority processes. These are general incident-response actions, not public instructions PGL has issued.

## Verification

- Verify any purported incident notice or support request through a trusted official LOT channel obtained separately from the message.
- For organizations responsible for the systems, verify that access paths identified in their investigation are blocked, replacement credentials are active, and monitoring covers the relevant supplier integration. PGL's notice does not provide a technical test, affected-system inventory, or indicator set that independently proves containment.
- A working LOT account, completed complaint, or absence of a direct notice cannot show that a record was not accessed.

## Compromise response

If a person gave credentials, a one-time code, payment details, bank details, or identity documents to an impersonator, promptly change or revoke the affected credential with the organization that issued it and contact the financial institution or identity-document authority as appropriate. Preserve the message and related account activity for reporting. Do not attribute an unrelated account compromise to this incident: PGL has not published the accessed data types, affected people, indicators, or a completed scope assessment.

## Sources

- [Polska Grupa Lotnicza, “Informacja o incydencie bezpieczeństwa u zewnętrznego dostawcy PLL LOT,” published 2026-12-12][notice] — primary Polish-language notice. It reports the external complaint-system supplier cyberattack, preliminary credential-compromise finding, unauthorized access to part of carrier data, detection and blocking, ongoing scope work, and cooperation with state cybersecurity institutions. Its structured metadata supplies the publication timestamp; the notice text supplies no incident timestamp or technical detail beyond those statements.

[notice]: https://pgl.pl/centrum-prasowe/informacja-o-incydencie-bezpieczenstwa-u-zewnetrznego-dostawcy-pll-lot/
