# Bunnings: customer and supplier data breaches

**Last updated:** 2026-12-15 (America/New_York)

[Main Bunnings summary](../black-october-2026.md#bunnings-customer-and-supplier-data-breach) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Bunnings has disclosed two unauthorized-access incidents involving different systems that appear linked by the same root cause. The December 9 incident affected about 70,000 customer and supplier records; Bunnings says names, email addresses, and, in some cases, phone numbers were accessed. On December 14, it disclosed further unauthorized access to customer information through Australian and New Zealand e-commerce platforms that process orders from its websites, apps, and Bunnings Marketplace. That later incident may include names, addresses, email addresses, telephone numbers, and order information; Bunnings is still confirming the number of affected customers. It says no dates of birth, passwords, or credit-card details were accessed. Bunnings says it has remediated the issue, continues investigating with technology partners and independent cyber experts, and has had no service disruption.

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
| **Further unauthorized access disclosed** | **2026-12-14; time/TZ unknown** | Bunnings says customer information was accessed through separate Australian and New Zealand e-commerce platforms. The incidents appear linked by the same root cause; the number of customers affected by the later incident is not yet confirmed. [Bunnings update][update] |
| **Last updated** | **2026-12-15 (America/New_York)** | Added the further e-commerce-platform incident, its data categories, and the continuing-investigation status. |

## Detection

1. Bunnings says it will contact affected customers after it can identify them. Use a direct notice only to understand the information Bunnings says was involved for that person; the public update provides no self-service lookup, indicators, or log queries.
2. Treat unexpected emails, texts, or calls that claim to be from Bunnings or refer to an order as suspicious, especially if they request personal, payment, or account information or contain unfamiliar links. Names, addresses, contact details, and order information may make targeted impersonation more convincing.
3. Get updates from Bunnings' official [data-breach page](https://www.bunnings.com.au/data-breach), opened through a known address. The investigation and affected-customer count for the later incident remain ongoing, so no notification does not establish that a record was absent from the accessed data.

## Remediation

There is no customer-side software patch. Bunnings says it has taken steps to remediate the issue and is working with technology partners and independent cyber experts to establish the extent of both incidents and strengthen security.

1. Do not share personal or financial information through a link, phone number, or reply in an unexpected message. Open Bunnings through a known address instead.
2. Follow the support instructions on Bunnings' verified data-breach page. Bunnings directs questions not answered there to `databreach@bunnings.com.au`.
3. Bunnings says passwords were not accessed. Do not reset a password solely because of this incident; reset it promptly if it was disclosed to a suspected phishing attempt or shows other signs of misuse.

## Verification

- A confirmed Bunnings notice or official data-breach update has been reviewed, and unexpected contacts have not been answered through their supplied links or numbers.
- Bunnings has identified the route of access and says it has remediated the issue, but it is still investigating the later incident and confirming its affected-customer count. That remediation statement is not evidence that a particular person's record was not accessed.
- Bunnings says stores and online services remain available; a working account or order does not show whether a contact record or order information was accessed.

## Compromise response

If a person gave a password, payment detail, or one-time code to an impersonator, immediately change or revoke it with the service that issued it and contact the financial institution if payment data was shared. Retain the message as evidence and report the suspected scam to the appropriate local reporting service. Confirm unexpected order, delivery, refund, or address-change requests through Bunnings' known channels. Bunnings says no passwords, payment-card details, or dates of birth were accessed, but its later incident may include order information; the first incident's statement that transaction information was not accessed does not exclude order information from the later incident.

## Sources

- [Bunnings, Bunnings provides further update on cyber security incident, 2026-12-14][update] — separate but apparently linked e-commerce-platform incident, later-incident data categories, ongoing investigation, remediation, customer contact, service status, and current support channel.
- [Bunnings, Notice regarding Bunnings data breach, 2026-12-10][notice] — initial affected systems, approximately 70,000 customer and supplier records, initial data categories, remediation, notification, and support.

[update]: https://www.bunnings.com.au/media-centre/media-releases/2026/bunnings-update-on-cyber-security-incident
[notice]: https://www.bunnings.com.au/media-centre/media-releases/2026/notice-regarding-bunnings-data-breach
[data-breach]: https://www.bunnings.com.au/data-breach
