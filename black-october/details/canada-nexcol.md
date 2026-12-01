# Government of Canada: unauthorized activity, and the export-permit system

**Last updated:** 2026-12-01 (America/New_York)

[Main Canada summary](../black-october-2026.md#government-of-canada-unauthorized-activity-and-the-export-permit-system) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-30 the Office of the Chief Information Officer of the Government of Canada said it had detected unauthorized activity on government networks over the past several weeks. The statement says the activity appears to be malicious actors using AI-enabled tools, and that other organizations in Canada and elsewhere have reported similar incidents. It says the government may take some public web pages and services offline while it applies security patches. It does not name the pages, the attackers, or a vulnerability. It says that where the government determines that someone's information was affected, the responsible department will notify them.

The same day, Foreign Affairs Minister Anita Anand said Global Affairs Canada had found a breach of New Export Controls Online (NEXCOL), the system companies use to apply for permits to export military and strategic goods. Reporting of her statement says the department became aware on November 25, took NEXCOL offline while it tested protective measures, and restored every service on November 28. Officials are contacting affected users. The government has not said whether information was accessed or stolen, and has not named the attackers. This guide did not read Anand's statement on a Government of Canada page. The Hacker News quotes it and links a post on X.

No CVE is assigned. There is nothing for an operator outside the Government of Canada to patch.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. The government says it detected unauthorized activity and has not said what was accessed. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Unauthorized activity | "the past several weeks" before 2026-11-30; start date unknown | CIO statement. No systems named. [Statement][cio] |
| NEXCOL breach found | 2026-11-25; time unknown | Anand, as quoted by The Hacker News. This guide did not read her statement on a government page. |
| NEXCOL restored | 2026-11-28; time unknown | The same reporting. All services back. Investigation continuing. |
| **Public notice** | **2026-11-30; time/TZ unknown** | CIO statement, Ottawa. Anand's remarks the same day, as reported. |

## Detection

Nothing to inventory outside the Government of Canada. A NEXCOL account holder is the person the department says it is contacting. A public Government of Canada page that is temporarily offline is the precaution the CIO statement describes, not confirmation that the page was breached.

## Remediation

1. Nothing to install. The statement does not name a vulnerability or a patch for anyone outside the government.
2. A NEXCOL user should wait for the department's own contact. Do not give a password or a permit file to a message that cites this notice and does not come from the department.

## Verification

- The CIO statement is the check for the network activity. A service that is back online does not say what was accessed while it was offline.

## Compromise response

The government has not said that information was stolen. It says the responsible department will notify the people and organizations whose information was affected. This guide has no indicator to add.

## Sources

- [Statement from the Office of the Chief Information Officer][cio] — Treasury Board of Canada Secretariat, 2026-11-30, Ottawa. Unauthorized activity over several weeks. AI-enabled tools. Public pages may go offline while patches are applied. No systems, attackers, or vulnerability named.
- [The Hacker News, December 1, 2026](https://thehackernews.com/2026/12/hackers-breach-canadas-military-export.html) — quotes Anand on NEXCOL: found after unauthorized activity, taken offline, restored Saturday, users being contacted. Links her statement on X. This guide did not read that post.

[cio]: https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html
