# FBIJobs.gov: congressional report of recruitment-portal breach

**Last updated:** 2026-12-12 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

House Judiciary Committee Democratic materials say the FBI reported to Congress that a September breach of its recruitment portal, FBIJobs.gov, compromised personal information for at least 100,000 people. The materials identify personnel records and security-clearance investigation materials among the affected information, including material concerning FBI agents and other federal, state, and local law-enforcement officers, White House personnel, federal judges, and congressional staff. This guide attributes those facts to the congressional release and letter; neither is an FBI technical incident report.

The confirmed minimum in those materials is **at least 100,000 people**. The letter says the FBI warned Congress that the eventual total would likely be significantly higher, but does not provide a final count or a data-field inventory. It also says a cybercriminal group claimed to have taken two to three terabytes concerning nearly all current and former FBI employees and applicants; that is a claim quoted in the letter, not a confirmed scope. The congressional sources do not establish the access path, duration, the full population or records affected, whether data was copied, or whether an individual was affected.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Reported breach | 2026-09 (exact day and time unknown) | The congressional release and letter describe a September breach of FBIJobs.gov. They do not establish when access began or ended. [Release][release] [Letter][letter] |
| Congressional letter | 2026-12-09; time/TZ unknown | Ranking Member Raskin asked the FBI Director to explain the FBIJobs.gov and NCIC incidents. The letter describes the FBI's report to Congress of at least 100,000 people affected. [Letter][letter] |
| Public release | 2026-12-10; time/TZ unknown | The House Judiciary Committee Democratic minority published the letter and summarized its assertions. [Release][release] |
| **Last updated** | **2026-12-12 (America/New_York)** | New guide based only on the congressional release and letter. |

## Detection

1. The congressional sources name FBIJobs.gov as the affected recruitment portal. They do not provide an indicator, a public lookup tool, log-query guidance, or a list of affected people or records.
2. A direct notification from the FBI is the only evidence in these sources that would identify a particular person as affected. The letter says that, when the FBI briefed Congress weeks after the incident, tens of thousands of affected people had not yet received notice.
3. Do not treat the absence of a notice, a suspicious message, or an employment application alone as proof that a person was or was not affected. The sources do not state notification criteria or a completion date.

## Remediation

The congressional sources do not provide a reader-side remediation, an official customer action, or a technical recovery instruction. They also do not identify the data fields needed to determine whether any particular credential, account, or document requires action.

1. Use independently obtained FBI or employing-agency contact details to validate an incident notice or a request for information.
2. Do not send security-clearance material, identity documents, passwords, or authentication codes in response to an unsolicited message that cites this incident.
3. Follow a direct, verified notice from the FBI or the relevant employing agency if one arrives; this guide does not infer additional actions from the congressional allegations.

## Verification

- Confirm any purported notice through an independently verified FBI or employing-agency channel before responding.
- The congressional sources provide no safe local test that can determine whether a record was accessed or copied.
- No notice and no apparent account activity leave individual impact unknown; they do not verify that information was unaffected.

## Compromise response

If an official notice or an organization’s own review identifies possible exposure, preserve the notice and relevant message headers, then report it through established FBI or employing-agency security and privacy channels. Escalate suspected impersonation, account misuse, or disclosure of sensitive government information through those same known channels. The congressional sources do not publish indicators, a confirmed intrusion path, or a complete affected-data inventory, so do not attribute unrelated activity to this incident or claim that a particular record was taken.

## Sources

- [House Judiciary Committee Democratic minority, press release, December 10, 2026][release] — public summary of the FBIJobs.gov breach and the at-least-100,000-person figure reportedly provided by the FBI to Congress.
- [Ranking Member Raskin letter to FBI Director Patel, December 9, 2026][letter] — the Committee's account of the FBI's report to Congress, the reported data categories, notification status, and the unconfirmed ShinyHunters claim.

[release]: https://democrats-judiciary.house.gov/media-center/press-releases/ranking-member-raskin-demands-fbi-director-patel-testify-before-year-s-end-on-two-fbi-cybersecurity-breaches
[letter]: https://democrats-judiciary.house.gov/sites/evo-subsites/democrats-judiciary.house.gov/files/evo-media-document/2026-12-09-raskin-to-patel-fbi-re-cyber-breaches.pdf
