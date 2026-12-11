# Bunnings: customer and supplier data breach

**Last updated:** 2026-12-11 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Bunnings says a cyber-criminal accessed personal information for about 70,000 customers and suppliers through a vulnerability related to account systems. The accessed fields were names, email addresses, and telephone numbers. Bunnings says passwords, dates of birth, credit-card details, and transaction information were not accessed; it remediated the vulnerability and is contacting affected people directly. Services remain available.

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
| Incident identified | 2026-12-09; time/TZ unknown | Bunnings says it identified the cyber-criminal's access on this date. [Bunnings][notice] |
| **Public notice** | **2026-12-10; time/TZ unknown** | About 70,000 customer and supplier records; vulnerability remediated. [Bunnings][notice] |
| **Last updated** | **2026-12-11 (America/New_York)** | The company has not published the affected-account list or the vulnerability details. |

## Detection

1. Bunnings says it is directly contacting affected customers and suppliers, and also contacting people it believes were not affected. Use the direct notice to identify the information Bunnings says was involved for that person.
2. Treat unexpected emails, texts, or calls that claim to be from Bunnings or request personal or financial information as suspicious. Names, email addresses, and phone numbers may make targeted impersonation more credible.
3. The notice does not provide indicators, log queries, or a self-service lookup. No notification does not prove a record was absent from the accessed database.

## Remediation

There is no customer-side software patch. Bunnings says it remediated the system vulnerability.

1. Do not share personal or financial information through a link, phone number, or reply in an unexpected message. Open Bunnings through a known address instead.
2. Follow the support instructions in a verified Bunnings notice. Bunnings directs questions to `privacy@bunnings.com.au`; it also names Scamwatch and IDCARE as support resources.
3. Bunnings says passwords were not accessed. Do not reset a password solely because of this incident; reset it promptly if it was disclosed to a suspected phishing attempt or shows other signs of misuse.

## Verification

- A confirmed Bunnings notice has been reviewed, and unexpected contacts have not been answered through their supplied links or numbers.
- Accounts used with Bunnings have unique passwords and multifactor authentication where available. This is general account hygiene, not evidence that Bunnings passwords were exposed.
- Bunnings says stores and online services remain available; a working account or order does not show whether a contact record was accessed.

## Compromise response

If a person gave a password, payment detail, or one-time code to an impersonator, immediately change or revoke it with the service that issued it and contact the financial institution if payment data was shared. Retain the message as evidence and report the suspected scam to the appropriate local reporting service. Bunnings says its incident did not access passwords, payment-card details, dates of birth, or transaction information, but that does not protect information separately given to a scammer.

## Sources

- [Bunnings, Notice regarding Bunnings data breach, 2026-12-10][notice] — affected systems, approximately 70,000 records, confirmed and excluded data fields, remediation, notification, and support.

[notice]: https://www.bunnings.com.au/media-centre/media-releases/2026/notice-regarding-bunnings-data-breach
