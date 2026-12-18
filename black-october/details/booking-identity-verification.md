# Booking.com: identity-verification provider incident

**Last updated:** 2026-12-18 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Booking.com is notifying affected people of a security incident at an independent identity-verification provider. The notice says an unauthorized third party **may** have accessed identity-verification information held in the provider's systems: personal data from identity documents, images submitted during verification, and verification results. Booking.com says its own systems and platforms were not affected. It has not named the provider, said how many people are affected, identified the countries or document types involved, or said that data was downloaded or otherwise exfiltrated.

This is material because Booking.com's privacy notice says its verified-account process can ask for a passport or ID card and a selfie, and can use a third party to validate it. The customer notice does not establish that every account holder, reservation, password, payment card, or Booking.com system is affected.

AU10TIX's official December 5 incident update separately confirms that it detected unauthorized access to identity-verification data through a vulnerability on November 25. It says an attacker began with legitimate verification links from one customer account and used a platform vulnerability to reach information relating to a limited number of other customer organizations. AU10TIX's May press release lists Booking.com among its customers and partners. **Neither Booking.com nor AU10TIX has confirmed that AU10TIX was the provider in Booking.com's notification, so this guide does not attribute Booking.com's incident to AU10TIX.**

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Booking.com reports possible unauthorized access at a provider; it has not said the data was copied, and it has not identified that provider. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| AU10TIX unauthorized access identified | 2026-11-25; time/TZ unknown | AU10TIX says it found unauthorized access to identity-verification data through a vulnerability. It does not name an affected customer. [AU10TIX incident update][au10-incident] |
| AU10TIX public update | 2026-12-05; time/TZ unknown | It says the vulnerability was fixed within hours, its forensic investigation was complete, and it was working directly with affected customers. |
| Booking.com incident confirmation and customer notifications reported | 2026-12-17; time/TZ unknown | Booking.com confirmed to Cyberattaque.org that it had been informed of a security incident at an independent identity-verification provider and was notifying affected people. BleepingComputer published the text of a notification it reviewed. [Booking confirmation][booking-report] · [Notice report][notice-report] |
| **Last updated** | **2026-12-18 (America/New_York)** | Initial guide from the Booking.com notice and AU10TIX's official incident statement. |

## Detection

1. A direct Booking.com notification about this incident is the only published way to identify an affected individual. Preserve the message and independently navigate to Booking.com rather than using links or phone numbers in an unexpected follow-up.
2. Booking.com's privacy notice says its verified-account program may request a passport or ID card and a selfie and may use a third party for that verification. People who submitted those materials are the relevant population to ask Booking.com about, but the notice does not identify every affected verification or document type.
3. There is no published product version, log indicator, provider name, access interval, or self-service account check that proves whether a particular document or image was accessed. Lack of a notification or an alert is unknown, not proof that a person's verification data was unaffected.

## Remediation

1. There is no customer patch or published technical mitigation. Follow directions in a direct Booking.com notification; the company says the provider investigated, contained the incident, and added security measures.
2. Treat unsolicited messages, calls, and texts citing this incident as potential phishing. Use the Booking.com app or a URL you enter yourself to reach support; do not give a password, one-time code, bank-transfer authorization, or another identity-document copy to a caller or sender who invokes this notice.
3. Use unique passwords for Booking.com and other online accounts, and review financial, email, loyalty, and tax records for suspicious activity as Booking.com's notification recommends. A password change cannot invalidate a copied identity document or selfie, and the notice does not say that passwords or payment cards were involved.

## Verification

- Verify a notification through Booking.com's ordinary app, website, or support path. The public reports do not provide an incident-specific status page or verification-record lookup.
- A normal login, no phishing message, or no contact from Booking.com cannot establish that a submitted identity document was not accessed.
- Do not upload an ID document or selfie again merely to test whether the verification service is working.

## Compromise response

If Booking.com contacts you, retain the original message and record which document and verification process it identifies. Watch for targeted phishing, account-opening attempts, and unexpected activity in the accounts and records the notice names; use the relevant bank, account provider, or government reporting channel if fraud is suspected. Do not assume that AU10TIX was involved based only on its public customer list and separate incident update. Booking.com has not confirmed the provider, affected count, intrusion date, or exfiltration, while AU10TIX has not named the customer organizations involved in its incident.

## Sources

- [AU10TIX, Security Incident Update, 2026-12-05][au10-incident] — primary provider statement: unauthorized access identified November 25 through a vulnerability; attacker used legitimate links issued through one customer account to reach information relating to a limited number of other customer organizations; mitigation, forensic investigation, and authority notification.
- [AU10TIX, Money20/20 Europe press release, 2026-05-21][au10-booking] — primary provider statement that its customers and partners include Booking.com; it does not tie Booking.com to the November incident.
- [Booking.com Privacy Statement][privacy] — primary Booking.com statement: its verified-account process may request a passport or ID card and a selfie and may use a third-party verification service.
- [Cyberattaque.org, 2026-12-17][booking-report] — reports Booking.com's direct confirmation of the independent-provider incident, its statement that Booking.com systems were not affected, and notification of affected people. This is reporting of Booking.com's statement, not a Booking.com-hosted notice.
- [BleepingComputer, 2026-12-17][notice-report] — reports the text of a Booking.com customer notification: potentially accessed identity-document data, submitted images, and verification results; provider containment and phishing/fraud guidance. This is a report of the customer notice, not a Booking.com-hosted notice.

[au10-incident]: https://www.au10tix.com/blog/security-incident-update/
[au10-booking]: https://www.au10tix.com/press-releases/au10tix-joins-booking-com-transunion-and-lseg-at-money20-20-europe-to-address-the-next-wave-of-ai-driven-fraud/
[privacy]: https://www.booking.com/content/privacy.html
[booking-report]: https://cyberattaque.org/booking-com-une-cyberattaque-expose-les-pieces-didentite-de-ses-utilisateurs/
[notice-report]: https://www.bleepingcomputer.com/news/security/bookingcom-warns-of-third-party-breach-exposing-id-verification-data/
