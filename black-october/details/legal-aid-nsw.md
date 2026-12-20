# Legal Aid NSW: cyber security incident

**Last updated:** 2026-12-20 (America/New_York)

[Main summary](../black-october-2026.md#legal-aid-nsw-cyber-security-incident) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Legal Aid NSW says it is responding to a cyber security incident that resulted in a data breach and is under police investigation. Its initial investigation indicates that accessed documents include some personal information, including bank details. It has engaged external specialists to determine exactly what data was taken and whose data was affected; it says this will take a few weeks. Legal Aid NSW says it will contact people directly as it confirms that their information was affected.

| Topic | What Legal Aid NSW reports |
|---|---|
| Severity | No CVSS score or severity rating is published. This is a disclosed data-breach incident, not a disclosed product vulnerability. |
| Affected material | Accessed documents include some personal information, including bank details. The exact data taken and affected people remain under analysis. |
| Attack conditions and actor | The notice does not identify the entry point, affected system, attacker, or exploitation method. |
| Confirmed result | Legal Aid NSW says the incident resulted in a data breach; the matter is under police investigation. |
| Response | Legal Aid NSW is using external specialists to analyze the breach and directly contacting people as their affected information is confirmed. |

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Legal Aid NSW confirms a data breach but does not identify an exploit, actor, or vulnerability. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Earliest retained update | 2026-12-17; time/TZ unknown | Legal Aid NSW says initial investigation indicates that accessed documents include some personal information, including bank details, and that it is directly contacting people as it confirms affected information. [Legal Aid NSW][notice] |
| Latest public update | 2026-12-18; time/TZ unknown | Legal Aid NSW says external specialists are analyzing exactly what data was taken and whose data was impacted, and that it expects more information in a few weeks. [Legal Aid NSW][notice] |
| **Last updated** | **2026-12-20 (America/New_York)** | New detailed guide based on Legal Aid NSW's 2026-12-18 update; no CVE or product-specific remediation is identified. |

## Detection

1. A person should use a direct notice from Legal Aid NSW to understand whether Legal Aid NSW has confirmed that person's information was affected. The organization says it is contacting people directly as it confirms affected information.
2. Legal Aid NSW publishes no self-service lookup, system indicators, log queries, affected-system inventory, or technical compromise indicators. Do not manufacture a scan or signature from the public notice.
3. Treat unexpected emails, texts, or calls claiming to be from Legal Aid NSW or another trusted organization as suspicious, particularly if they ask for unfamiliar-link clicks or attachment downloads, passwords, MFA codes, other sensitive information, urgent action, unexpected account-detail changes, or changed bank/payment instructions.
4. Confirm an unexpected message through Legal Aid NSW's usual trusted channels before acting. A lack of a direct notice does not establish that a person's data was not accessed: Legal Aid NSW says its analysis of the data and affected people is ongoing.

## Remediation

There is no customer-side software patch or product-specific remediation in Legal Aid NSW's notice. It does not identify a technical entry point or affected product.

1. Do not provide information, passwords, MFA codes, or bank/payment changes in response to an unexpected contact. Verify the request through Legal Aid NSW's usual trusted channels.
2. If concerned that data has been compromised, Legal Aid NSW directs people to [ID Support NSW](https://www.nsw.gov.au/departments-and-agencies/id-support-nsw/get-support) or its phone service, and says people may contact their bank.
3. Follow a direct Legal Aid NSW notification when one arrives. The notice says the organization will contact people as it confirms their information was affected; it does not publish a different remediation path for people who have not been contacted.

## Verification

- Confirm that any Legal Aid NSW communication was reached through a known, trusted channel rather than a link, attachment, phone number, or reply path supplied in an unexpected message.
- The public notice offers no patch version, service-restoration condition, technical indicator, or self-service affected-person lookup to verify. A working service or no direct notification is not evidence that a particular person's data was not included in the accessed documents.
- Check the official incident notice for later updates. Legal Aid NSW says determining exactly what data was taken and whose data was impacted will take a few weeks.

## Compromise response

- Preserve suspicious messages, calls, and any related records, and report concerns through Legal Aid NSW's usual trusted channels rather than engaging with the unexpected contact.
- If there is concern that personal data has been compromised, contact the bank and seek help through ID Support NSW as Legal Aid NSW directs. The notice does not say which individuals' bank details were accessed, so do not infer exposure for a particular person without a direct notification or other case-specific evidence.
- Contact NSW Police on 000 if there is an immediate safety concern, as the notice directs. The police investigation and Legal Aid NSW's ongoing analysis do not establish the entry point, actor, or full data scope.

## Sources

- [Legal Aid NSW, *Cyber security incident – December 2026*][notice] — last updated 2026-12-18. Primary source for the confirmed data breach, police investigation, accessed-document and personal-information scope, external analysis, direct-notification process, scam warning, and support directions.
- [CISA Known Exploited Vulnerabilities Catalog JSON feed][kev] — catalog 2026.12.18, checked 2026-12-20. The catalog contains CVE entries; Legal Aid NSW's notice identifies no CVE.

[notice]: https://www.legalaid.nsw.gov.au/about-us/news/other-news/cyber-security-incident-december-2026
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
