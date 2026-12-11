# Government of Canada: unauthorized activity, and the export-permit system

**Last updated:** 2026-12-03 (America/New_York)

[Main Canada summary](../black-october-2026.md#government-of-canada-unauthorized-activity-and-the-export-permit-system) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-30 the Office of the Chief Information Officer of the Government of Canada said it had detected unauthorized activity on government networks over the past several weeks. The statement says the activity appears to be malicious actors using AI-enabled tools, and that other organizations in Canada and elsewhere have reported similar incidents. It says the government may take some public web pages and services offline while it applies security patches. It does not name the pages, the attackers, or a vulnerability. It says that where the government determines that someone's information was affected, the responsible department will notify them.

The same day, Foreign Affairs Minister Anita Anand published a statement. Global Affairs Canada became aware on November 25 of a breach of New Export Controls Online (NEXCOL), the system companies use to apply for permits to export military and strategic goods. NEXCOL was taken offline while protective measures were tested, and every service was restored on November 28. She directed officials to contact the affected users. The statement does not say what was accessed.

On December 1 Prime Minister Mark Carney told reporters that data was compromised. The Associated Press quotes him: "There's some data compromised. We will contact those entities that are affected by it." He did not say what information, or how many people or organizations. The government has not named the attackers.

No CVE is assigned. There is nothing for an operator outside the Government of Canada to patch.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. The government says it detected unauthorized activity. On December 1 the Prime Minister said some data was compromised and did not say what. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| NEXCOL breach found | 2026-11-25; time unknown | Anand's statement, published November 30. [Statement][anand] |
| NEXCOL restored | 2026-11-28; time unknown | All services back. |
| **Public notice** | **2026-11-30; time/TZ unknown** | CIO statement and Anand's statement, both Ottawa. |
| Prime Minister | 2026-12-01; time unknown | Carney: "There's some data compromised." He did not say what, or how many. [AP][ap] |
| Cyber Centre update | 2026-12-03; time unknown | NEXCOL was the sole confirmed serious breach; Global Affairs Canada had notified all affected individuals and organizations. The Canadian Armed Forces recruitment portal was taken offline as a precaution, and further analysis found no data breach. [Update][cyber-centre] |

## Detection

Nothing to inventory outside the Government of Canada. A NEXCOL account holder is the person the department says it is contacting. A public Government of Canada page that is temporarily offline is the precaution the CIO statement describes, not confirmation that the page was breached.

## Remediation

1. Nothing to install. The statement does not name a vulnerability or a patch for anyone outside the government.
2. A NEXCOL user should wait for the department's own contact. Do not give a password or a permit file to a message that cites this notice and does not come from the department.

## Verification

- The CIO statement is the check for the network activity. A service that is back online does not say what was accessed while it was offline.

## Compromise response

Global Affairs Canada's December 2 update says about 4,600 people or organizations were affected through NEXCOL, and about 125,000 documents. It says Global Affairs Canada directly contacted all affected individuals and organizations. The Cyber Centre's December 3 update confirms that NEXCOL was the sole confirmed serious breach and that Global Affairs Canada had notified all affected individuals and organizations. It says the Canadian Armed Forces recruitment portal was taken offline as a precaution after suspicious activity was detected; further analysis found no data breach. The November 30 statements did not give those numbers. This guide has no indicator to add.

## Sources

- [Statement from the Office of the Chief Information Officer][cio] — Treasury Board of Canada Secretariat, 2026-11-30, Ottawa. Unauthorized activity over several weeks. AI-enabled tools. Public pages may go offline while patches are applied. No systems, attackers, or vulnerability named.
- [Statement by the Minister of Foreign Affairs, November 30][anand] — NEXCOL, found November 25, restored November 28. She directed officials to contact the affected users. The page details say 2026-12-01.
- [Associated Press, December 1][ap] — Carney, in Toronto: "There's some data compromised. We will contact those entities that are affected by it." He did not say what information or how many.
- [The Hacker News, December 1, 2026](https://thehackernews.com/2026/12/hackers-breach-canadas-military-export.html) — quotes Anand. The government pages are the primary sources.
- [Update on Canada’s Cyber Security Environment][cyber-centre] — Canadian Centre for Cyber Security, 2026-12-03. One government department had confirmed a serious breach; no other data-compromise incidents had been identified. The Canadian Armed Forces recruitment portal precaution did not find a data breach.
- [Update on the Global Affairs Canada Cyber Security Breach][gac-update] — Global Affairs Canada, 2026-12-02. About 4,600 people or organizations and about 125,000 documents. Global Affairs Canada directly contacted all affected individuals and organizations.

[cio]: https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html
[anand]: https://www.canada.ca/en/global-affairs/news/2026/11/statement-by-minister-of-foreign-affairs-on-cyber-security-breach.html
[ap]: https://abcnews.com/Business/wireStory/carney-data-compromised-canadian-cyberattack-warns-growing-ai-138568610
[cyber-centre]: https://cyber.gc.ca/en/news-events/update-canadas-cyber-security-environment
[gac-update]: https://www.canada.ca/en/global-affairs/news/2026/12/update-on-the-global-affairs-canada-cyber-security-breach.html
