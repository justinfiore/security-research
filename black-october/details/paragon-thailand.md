# Paragon spyware: Thai opposition leader’s iPhone compromise

**Last updated:** 2026-12-12 (America/New_York)

[Main summary](../black-october-2026.md#paragon-spyware-thai-opposition-leaders-iphone-compromise) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Citizen Lab reports that it forensically confirmed repeated 2026 compromises of the iPhone of Natthaphong Ruengpanyawut, leader of Thailand’s opposition People’s Party, and attributes the compromise to Paragon mercenary spyware with **high confidence**. It reports no CVE, severity score, affected iOS version, exploit chain, or generally applicable product vulnerability. The documented impact is persistent surveillance: Citizen Lab says the spyware could hijack iOS functionality to upload call history and chat messages from Signal and WhatsApp, and was configured to retain some functions across restarts and iOS updates.

Citizen Lab assesses that initial access in February was obtained through an Apple service and that subsequent Apple changes mitigate those vectors. Its publication does not identify the service, the changes, an iOS version, or an installable patch. The later observed exploitations used operating-system file modifications made by the February infections; Citizen Lab says it has not established their purpose and does not rule out additional exploitation dates.

**Attribution limit:** Citizen Lab is **not attributing the infection to a particular Paragon customer**. It notes a Thai phone number associated with the attacker on the device in connection with the February exploitation and infections, but that is not attribution to an operator, customer, or government. Its analysis is ongoing.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Citizen Lab confirmed compromise of this one device and attributes it to Paragon spyware with high confidence. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

The dates of infection and exploitation below are Citizen Lab’s approximate forensic observations, not exploit-disclosure or patch dates.

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Initial Paragon infection observed | On or around 2026-02-04; time/TZ unknown | Citizen Lab’s first observed infection. |
| Initial Paragon infection observed | On or around 2026-02-09; time/TZ unknown | Citizen Lab’s second observed infection. It assesses that the operator may have retained some unbroken access from February until artefact collection began. |
| Subsequent exploitation observed | On or around 2026-03-13; time/TZ unknown | Citizen Lab says it leveraged operating-system modifications made by the February infections. |
| Subsequent exploitation observed | On or around 2026-05-19; time/TZ unknown | Purpose not established. |
| Subsequent exploitation observed | On or around 2026-06-26; time/TZ unknown | Purpose not established. Citizen Lab does not exclude additional exploitation dates. |
| Forensic artefact collection begins | 2026-11; exact day/time/TZ unknown | Citizen Lab says collection for its analysis began in November; the infection may have persisted afterward. |
| **Public announcement** | **2026-12-10; time/TZ unknown** | Citizen Lab published its findings. |
| **Last updated** | **2026-12-12 (America/New_York)** | New detailed guide; no CVE or product-specific patch identified by the cited research. |

## Detection

- This report concerns one iPhone that Citizen Lab analyzed at the owner’s request and with consent. It does not establish which other devices, if any, were targeted or compromised.
- Citizen Lab identifies two high-confidence Paragon indicators on that device: the **PRETZELBATH** activity pattern and persistent iOS modifications it calls **PRETZELBASKET**. The publication does not provide public file paths, hashes, detection rules, or a self-service scanner for those indicators. Do not manufacture a signature from the indicator names alone.
- A suspected-device assessment needs appropriately authorized mobile forensic collection and specialist review. Preserve available forensic artefacts and relevant device/account records before actions that could overwrite evidence. Do not run untrusted tools or test an alleged exploit against a device.
- A normal device-health check, no visible symptoms, a reboot, or an iOS update cannot establish that this device was never compromised. Citizen Lab reports that some functions were configured to survive reboots and iOS updates.

## Remediation

1. Do not claim a CVE, affected iOS range, exploit mechanism, or Apple patch from this report. Citizen Lab says subsequent Apple changes mitigate the initial-access vectors, but it does not name an Apple service change or version that an operator can verify or install.
2. Do not treat an iOS update or restart as removal of an existing implant. The cited analysis says persistence-related functions were configured to survive both; it also says the infection may have persisted after artefact collection.
3. For a suspected affected person, use a case-specific response led by qualified mobile-forensics and incident-response practitioners. Coordinate any device replacement, reset, update, or account-recovery step with evidence preservation; this research does not publish a universal removal procedure.
4. Keep iOS and applications supported and current through their official channels as normal security hygiene, but do not represent that maintenance as a verified remedy for this particular historical compromise without Apple’s applicable guidance.

## Verification

- There is no public version floor, patch identifier, removal tool, or clean-device test in the cited research. A successful update, reboot, or ordinary application test is not verification that prior surveillance has ended.
- Record the exact device and OS state, the provenance and time of any collected material, and the limits of the collection. Treat unavailable artefacts and missing indicators as unknown, not as proof of no compromise.
- A case-specific forensic conclusion should distinguish evidence of the reported PRETZELBATH/PRETZELBASKET indicators from the absence of evidence. Citizen Lab says its analysis remains ongoing.

## Compromise response

- Preserve the affected person’s privacy and obtain appropriate consent and legal authority before collecting, sharing, or analyzing a device and its communications. Limit access to collected material and maintain chain-of-custody records.
- Assess exposure of call history and Signal/WhatsApp communications because Citizen Lab says Paragon functions could upload those categories. The report does not identify which particular messages, calls, accounts, or contacts were accessed.
- Review sensitive-account and communication activity with the affected person and responders, then take account-recovery or notification actions that the case evidence supports. Do not claim a specific account, credential, or organization was compromised from this report alone.
- Preserve the attribution boundary in incident communications: the source attributes the spyware to Paragon with high confidence, but does not identify a Paragon customer or other responsible operator.

## Sources

- [Citizen Lab — *Thai Opposition Leader Hacked With Paragon Spyware During 2026 Elections*](https://citizenlab.ca/research/thai-opposition-leader-hacked-with-paragon-spyware-during-2026-elections/) — published 2026-12-10. Primary source for the high-confidence Paragon attribution, PRETZELBATH/PRETZELBASKET indicators, approximate infection dates, persistence, Apple-service assessment, and the non-attribution limitation.
- [CISA Known Exploited Vulnerabilities Catalog JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.12.11, checked 2026-12-12. KEV contains CVE records; this incident has no assigned CVE.
