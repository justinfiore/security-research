# Queensland Department of Justice: phishing scam accessed government documents

**Last updated:** 2026-12-16 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Queensland's Department of Justice is investigating a phishing scam that occurred on 2026-12-09. The Queensland Government's 2026-12-12 response reported unauthorised access to approximately 11,300 documents and a review focused on possible personal information. Its current 2026-12-14 update says that review identified duplicate documents that are being cross-checked; it promises a further update when that work is complete.

The public notice does not identify the phishing method, compromised account or system, attacker, CVE, or a complete final record count. It does not establish that the Department of Justice incident resulted from the separately described Microsoft vulnerabilities, even though both matters appear on the same Queensland Government response page. Do not infer a common cause or treat a listed agency, service, or document category as confirmation that a particular person was affected.

**CISA KEV:** Not applicable — Queensland Government has not assigned a CVE to this phishing incident, and KEV lists CVEs. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Scope and uncertainty](#scope-and-uncertainty)
- [Timeline](#timeline)
- [Detection](#detection)
- [Response steps](#response-steps)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Scope and uncertainty

The Queensland Government's 2026-12-12 update reported approximately 11,300 accessed documents and said 82% had been reviewed. It said the then-current review covered documents from the Office of Liquor and Gaming Regulation, Courts and Tribunal Services, Office of the Public Guardian, Forensic Science Queensland, and Office of the Director of Public Prosecutions. It reported no evidence of access to information from Blue Card Services, the Office of Fair Trading, Births, Deaths and Marriages, or Justices of the Peace. Those are interim review findings, not a final inventory or an affected-person count.

In that update, the government said all 6,682 Office of Liquor and Gaming Regulation documents had an initial review, with about 1,100 needing further assessment; the information identified primarily concerned security staff, including security-provider identification details and some photographs. It said no driver licence or passport documents had been identified as accessed. It also reported about 3,500 Courts and Tribunal Services documents, including 12 potentially sensitive matters relating to criminal proceedings at Beenleigh Magistrates Court, and said further assessment was needed to determine who might be affected.

The intermediate 2026-12-13 update said 89% of documents had been reviewed. The current 2026-12-14 update does not give a revised document or affected-person count; it says duplicates identified in the review are being cross-checked. It does not say whether the approximately-11,300 figure, the earlier agency-level counts, or the possibly affected population will change, and it does not say that documents were copied, published, altered, or used fraudulently.

Legal Aid is described separately on the 2026-12-12 update as having had approximately 800 mostly administrative documents accessed in a phishing attack. The government page does not state whether that event shared an access path, actor, or affected systems with the Department of Justice incident.

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Phishing scam occurred | 2026-12-09; time/TZ unknown | The Department of Justice says it is investigating a phishing scam that occurred on this date. [Queensland Government response][response] |
| Detailed public scope update | 2026-12-12 17:45; timezone not stated | Queensland Government reports approximately 11,300 accessed documents, 82% reviewed, interim agency-level findings, direct notifications, and the separately described Legal Aid event. [Queensland Government response][response] |
| Review-progress update | 2026-12-13 15:00; timezone not stated | Queensland Government says 89% of documents had been reviewed, focusing on documents that might contain personal information. [Queensland Government response][response] |
| Current duplicate-document update | 2026-12-14 16:00; timezone not stated | Queensland Government says the review identified duplicates that are being cross-checked and promises a further update after that work. [Queensland Government response][response] |
| **Last updated** | **2026-12-16 (America/New_York)** | Rechecked the current Queensland Government response; no later Department of Justice scope or notification update is published there. |

## Detection

1. The public response provides no affected-person lookup, record list, indicator of compromise, or local technical test. The Department says it will communicate directly with people it identifies as affected; a direct, verified notice is the incident-specific signal a person can receive.
2. Treat unexpected messages that cite the incident or ask for a password, one-time code, identity document, payment detail, or personal information as untrusted. Open Queensland Government or Department of Justice contact details independently instead of using a link, attachment, reply address, or phone number supplied in the message.
3. The government's general advice is to avoid suspicious links, attachments, and QR codes; be cautious about unsolicited requests for personal information; and report suspicious emails, messages, or online activity. It does not publish a Department-of-Justice-specific phishing indicator or log query. [Queensland Government response][response]

## Response steps

1. Queensland Government says the Department of Justice is investigating the phishing scam and reviewing the accessed documents, with a focus on possible personal information. It is cross-checking duplicate documents before issuing a further update.
2. The 2026-12-12 update says the Department will communicate directly with affected individuals with incident information, recommended protective actions, and support. Follow that direct notice only after verifying it through independently obtained Department or Queensland Government details; the public response provides no public lookup or universal individual action.
3. Use strong, unique passwords and multifactor authentication where available, and keep devices and software updated. These are the government's general protective measures, not evidence that a particular account, device, identity document, or credential was involved in this incident. [Queensland Government response][response]
4. Queensland Government also says its Cyber Security Unit is coordinating urgent security updates, strengthened protections, and investigations across agencies in response to Microsoft vulnerabilities. That is a whole-of-government precautionary response; the notice does not identify it as remediation for the Department of Justice phishing incident.

## Verification

- A verified direct notification from the Department of Justice is the public notice's stated path for an affected person to receive incident-specific actions and support.
- The public notice provides no indicator, self-service search, record list, or local technical test to determine whether a particular person's information was accessed.
- No notification, an 82% or 89% review figure, or normal access to a government service does not prove that a person's information was unaffected while duplicate cross-checking and impact assessment remain incomplete.

## Compromise response

Preserve an authentic notification and any suspicious messages that impersonate Queensland Government, then use established Department of Justice or Queensland Government channels for guidance. If a verified notice identifies a credential, identity document, or other account-specific risk, take the protective actions it specifies and report suspected identity misuse through the relevant official channel. The published notice does not identify which credentials or document fields, if any, require rotation or replacement; do not take a broad technical action based solely on the approximately-11,300-document interim figure.

## Sources

- [Queensland Government, “Cyber response,” last updated 2026-12-14 16:00][response] — Department of Justice phishing-incident date, current duplicate-document review status, the 2026-12-12 approximately-11,300-document/82%-reviewed scope and agency figures, 2026-12-13 89%-reviewed status, direct-notification commitment, separately described Legal Aid phishing event, public anti-phishing guidance, and the separate whole-of-government Microsoft-vulnerability response.

[response]: https://www.cdsb.qld.gov.au/news/cyber-response
