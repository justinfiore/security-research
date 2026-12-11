# Czechia: Citizen Portal and eDoklady outage after cyberattack

**Last updated:** 2026-12-11 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Czechia's Digital and Information Agency (DIA) says the Citizen Portal, Public Administration Portal (PVS), and eDoklady are unavailable because supporting Ministry of Interior services were taken offline after a detected cyberattack. The Ministry says the preventive shutdown affects administrative-record systems and disrupts population-record, identity-card, travel-document, and driving-licence services. Neither agency's published notice establishes that citizen data was accessed or exfiltrated.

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
| Prior, separate service interruption | 2026-11-29; time unknown | DIA reported an attempted attack on the Citizen Portal and temporarily disabled it, PVS, and eDoklady as a precaution. DIA later began restoring them after security testing. This notice does not establish that it is the same incident as the December outage. [DIA November notice][november] |
| **Cyberattack and preventive shutdown** | **2026-12-10; time/TZ unknown** | The Ministry's information, published by DIA, says a detected cyberattack led to a preventive shutdown of its systems. [DIA December notice][december] |
| **DIA availability notice** | **2026-12-11; time/TZ unknown** | Citizen Portal, PVS, and eDoklady remain temporarily unavailable because Ministry supporting services are unavailable. [DIA December notice][december] |
| **Last updated** | **2026-12-11 (America/New_York)** | DIA gives no restoration time or data-impact finding. |

## Detection

1. Check the official DIA availability notice and Ministry of Interior social accounts for service status. An unavailable app or portal is consistent with this outage but does not establish an account compromise.
2. For a required government transaction, confirm with the responsible authority whether the supporting administrative service is operating before travelling. The Ministry specifically names population records, identity cards, travel documents, and driving licences as affected services.
3. The notices name no indicators, affected accounts, or data categories. A citizen cannot use their portal login history to determine whether data was accessed.

## Remediation

There is no user-side patch or password-reset instruction.

1. Do not bypass the outage by sending identity documents or authentication codes to an unsolicited contact claiming to restore access.
2. Use official alternatives or wait for the responsible authority's instructions for a time-sensitive transaction. The Ministry says a crisis staff is coordinating restoration.
3. Keep a physical identity document available where it is legally required; eDoklady availability cannot be assumed until DIA announces restoration.

## Verification

- Confirm that the needed portal or government service has been officially restored before relying on it for a time-sensitive task.
- Confirm a transaction's completion with the relevant authority after service recovery; a submitted request or a browser error alone is not proof of its final state.
- No public check can establish whether an individual's data was accessed, because the agencies have not published an affected-record list or a data-impact conclusion.

## Compromise response

If an individual entered credentials, identity-document data, or a one-time code into a suspected impersonation site during the outage, they should use the official identity-provider recovery route and report the suspected fraud to the relevant Czech authority. Do not reset credentials merely because the portal is unavailable: the published notices confirm a cyberattack and outage, not an account-data breach.

## Sources

- [DIA, Temporary unavailability of the Citizen Portal, PVS and eDoklady, 2026-12-11][december] — the current outage and the Ministry's statement on the preventive shutdown and affected administrative services.
- [DIA, Updated: cyberattack on the Citizen Portal, 2026-11-29][november] — separate earlier attempted-attack notice and subsequent staged restoration.

[december]: https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu
[november]: https://www.dia.gov.cz/cs/aktualizovano-kyberneticky-utok-na-portal-obcana
