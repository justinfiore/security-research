# Nestlé: unauthorized access to company data

**Last updated:** 2026-12-11 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Nestlé confirmed that an unauthorized third party accessed some company data, including employee information and certain consumer and business-partner data. It says it contained the incident, engaged external cybersecurity specialists, and is notifying authorities and, where appropriate, affected people. Nestlé says operations and its ability to serve customers and consumers remain unaffected. It has not described the access method, the data fields, the number of people affected, or whether data was copied.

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
| Initial public statement | 2026-12-07; time unknown | Nestlé says it was investigating indications of a cybersecurity incident and had identified no operational impact at that point. [Nestlé initial statement][initial] |
| **Confirmed unauthorized access** | **2026-12-10; time unknown** | Nestlé confirms unauthorized third-party access to some employee, consumer, and partner data. [Nestlé confirmation][notice] |
| **Last updated** | **2026-12-11 (America/New_York)** | No further technical or individual-impact details have been published. |

## Detection

1. A direct notice from Nestlé is the only source that can establish that the company believes an individual is affected; Nestlé says it is notifying people where appropriate.
2. Be alert for unexpected messages that cite Nestlé and request passwords, payment details, codes, or documents. The company has not published indicators, compromised data fields, or a customer lookup service.
3. Do not infer that an employee, consumer, or partner was unaffected from the absence of a notice. Nestlé has not published the affected-population criteria or the notification schedule.

## Remediation

There is no customer-side software patch or credential rotation instruction in Nestlé's notice.

1. Use contact details independently obtained from Nestlé rather than links or phone numbers in an unexpected incident message.
2. Do not provide passwords, payment details, or one-time codes in response to an unsolicited message. The confirmed data types are not specific enough to determine whether any particular credential needs rotation.
3. Follow a direct Nestlé notice if one arrives. Nestlé says it will update its incident page as information becomes available.

## Verification

- Confirm that a purported incident message is from an independently verified Nestlé channel before responding to it.
- Monitor the official incident page for an update; a lack of new public detail does not establish that no data was accessed or copied.
- There is no safe customer test that can prove whether a particular record was included.

## Compromise response

If a recipient disclosed a password, payment detail, or authentication code to a message claiming to be about this incident, change or revoke it with the organization that issued it and contact that organization through a known channel. Preserve the message and report it through the relevant fraud or security-reporting process. Do not attribute an unrelated account compromise to this incident: Nestlé has not published the accessed fields, attack path, or evidence of data exfiltration.

## Sources

- [Nestlé, Cybersecurity incident, 2026-12-10][notice] — confirms unauthorized third-party access to some company data; says operations are unaffected and notification is underway where appropriate.
- [Nestlé, Investigating indications of a cybersecurity incident, 2026-12-07][initial] — initial statement and ongoing-update page.

[notice]: https://www.nestle.com/media/news/cyber-security-incident-december-2026
[initial]: https://www.nestle.com/ask-nestle/our-company/answers/cyber-security-incident
