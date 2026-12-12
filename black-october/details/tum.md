# Technical University of Munich: no evidence of a large-scale leak; a few hundred accounts directly compromised

**Last updated:** 2026-12-08 (America/New_York)

[Main TUM summary](../black-october-2026.md#technical-university-of-munich-stolen-passwords-for-every-mytum-account) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

In its final update of December 8, 2026, the Technical University of Munich (TUM) says there is no evidence of a large-scale data leak. It says a few hundred accounts were directly compromised and that their owners were informed separately. TUM identifies TUMonline and the myTUM portal as the affected systems and says no other systems were targeted. There is no CVE and no software update for a reader to install. [Final update][it]

The initial notice dated Friday, November 6, 2026, 12:20 p.m. (the page does not name the timezone) described a much broader *potential* exposure: passwords for central login, names, home addresses, and dates of birth for people registered with myTUM, with additional employee and student data. It also said that a TUMonline administrator login had been used against that campus system and that TUMonline was taken offline. The December 8 final update is TUM's later assessment based on its evidence at that time; it does not provide a new per-account data inventory. [Notice][notice] [Final update][it]

TUM's final update describes an AI-assisted attack aimed at making changes to its student-management system. It says production systems are available, ongoing maintenance and intensive monitoring are in place, and the investigation continues. It strongly recommends multi-factor authentication (MFA). [Final update][it]

TUM says it asked all members to change passwords as a precaution. Owners of accounts whose password has not yet been changed will be asked to set a new password by December 15, 2026. This is a request to the account owners, not a statement that every account was directly compromised. [Final update][it]

TUMonline is available again, but myTUM will not return to service. TUM says replacement services include a job portal and TUM Bazaar. [Final update][it]

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. This is an account-security incident, not a vulnerability a reader can patch. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-11-06 12:20; timezone not stated on the page** | TUM notice, status line "Friday, November 6, 2026, 12:20 p.m." [Notice][notice] |
| TUMonline taken offline | Date not stated separately | After the stolen administrator login was used. Same notice. |
| Password reset published | 2026-11-07 13:00 CET (UTC+01:00) | German IT news page. Change the password if it was not changed since 2026-11-05 00:00. Every TUM account, not only myTUM. No deadline yet. [IT news][it-de] |
| English IT page points at the reset | 2026-11-08 05:07 CET (UTC+01:00) | The English news page and the TUMonline status entry say the change is possible immediately and link the German instructions. The English press page was still the November 6 status. The EduVPN entry still says a reset is not yet possible. [English IT news][it] [Status][status] |
| Press page reread | 2026-11-09; time unknown | The English and German press pages no longer show the Monday, November 9, 7:00 a.m. status. Both lead with Friday, November 6, 12:20 p.m., and again say the options will be provided by Monday. The November 9 line that password changes are re-enabled is withdrawn. [Press][notice] |
| **Final update** | **2026-12-08; time not stated** | TUM says there is no evidence of a large-scale data leak; a few hundred accounts were directly compromised and their owners were informed separately. Owners of passwords not yet changed will be asked to set a new one by December 15. Production systems are available; myTUM will not return. [Final update][it] |

## Detection

This was TUM's portal, not software you patch.

- TUMonline is available again. myTUM will not be restored; use the replacement services TUM identifies instead.
- TUM says it informed directly compromised account owners separately. The final update does not publish a list of affected accounts.
- There is no version number to check.

## Remediation

1. If TUM has not yet asked you to set a new password, expect that request by **2026-12-15** and complete it promptly. The final update does not describe this as a universal compromise notification or a new self-service reset procedure. [Final update][it]
2. Set up MFA at [go.tum.de/mfa](https://go.tum.de/mfa). TUM strongly recommends it in the final update.
3. If TUM notified you that your account was directly compromised, change any reused TUM password on other services and replace stored credentials in mail clients, eduroam, and phones.
4. Use TUMonline for campus management. Do not wait for myTUM to come back; it will not return to service.

## Verification

- If TUM requested a new password, it has been changed and TUMonline accepts it. TUM says it will make requests for unchanged passwords by December 15, 2026.
- MFA is enabled.
- TUMonline works. myTUM is not expected to return; use the replacement service relevant to the task.

## Compromise response

TUM's final assessment says there is no evidence of a large-scale data leak and that a few hundred accounts were directly compromised; those owners were informed separately. It does not establish that every person who registered with myTUM was compromised. [Final update][it]

- A person directly notified by TUM should treat reused credentials as exposed and change them elsewhere.
- The November 6 notice's broader data list was a potential-exposure description, not the December 8 confirmed scope. TUM's final update does not enumerate the data associated with the directly compromised accounts. [Notice][notice] [Final update][it]
- TUM says its investigation and security work continue; its conclusion is limited to the evidence it has today.

## Sources

- [TUM notice][notice] — the university's initial English notice of November 6. It describes potential exposure and the initial response; it is not the final scope assessment.
- [TUM IT news, German][it-de] — "Informationen zum Passwort Reset." Updated 2026-11-07 13:00 CET. Three reset methods. Applies to every TUM account if the password was not changed since 2026-11-05 00:00.
- [TUM IT news, English][it] — final update of 2026-12-08. TUM says there is no evidence of a large-scale data leak, a few hundred accounts were directly compromised, owners of unchanged passwords will be asked to set new passwords by December 15, and myTUM will not return to service.
- [TUMonline status entry][status] — \"Die Passwortänderung ist ab Sofort möglich,\" with the German IT link. The page shows the event window as 2026-11-03 08:55 through 2026-11-08 09:55, Central European Time, and does not date the sentence itself.

[notice]: https://www.tum.de/en/news-and-events/all-news/press-releases/details/it-security-incident-at-tum
[it]: https://www.it.tum.de/en/it/news-1/
[status]: https://status.it.tum.de/entry/bfc5bb29-06b2-4b0f-afb8-aabcf0104220
[it-de]: https://www.it.tum.de/it/aktuelles/
