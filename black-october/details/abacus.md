# Abacus Research: AI-assisted cyberattack disrupted EDI services

**Last updated:** 2026-12-11 (America/New_York)

[Main Abacus Research incident summary](../black-october-2026.md#abacus-research-ai-assisted-cyberattack-disrupted-edi-services) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Abacus Research AG said on 2026-12-09 that it was actively defending against an AI-assisted cyberattack with external specialists. It disconnected several internal servers. The company says the incident affects its internal network, not customers' Abacus ERP systems, and that an isolated server made E-Business and EDI document-exchange services unavailable. EDI and E-Business exchange documents automatically between business partners.

In its 2026-12-10 update, Abacus said DeepServices and AbaService were also unaffected, while EDI and E-Business remained affected. It hoped to restore those functions later that day in a new protected environment. The notice does not confirm restoration, data access or exfiltration, the entry method, the actor, or how AI was used.

No CVE is assigned and no vendor or CNA score has been published. This is an incident at Abacus Research, not a disclosed vulnerability in customer ERP deployments.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Abacus confirms an ongoing response and service disruption, but does not disclose data access or exfiltration. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Abacus notice** | **2026-12-09 16:45; timezone not stated** | Abacus says an AI-assisted cyberattack is under way, internal servers were disconnected, and E-Business and EDI were unavailable. [Incident notice][notice] |
| **Status update** | **2026-12-10 10:08; timezone not stated** | Customer ERP systems, DeepServices, and AbaService reported unaffected; EDI and E-Business still affected. Abacus hoped to restore them that afternoon in a new protected environment. [Incident notice][notice] |

## Detection

1. Check the [Abaservices Service Status][status] page and Abacus's own incident notice for the service state. An EDI or E-Business failure can be the vendor's containment action rather than a fault in the customer's ERP deployment.
2. Confirm whether business-document exchanges queued, failed, or were sent by a manual fallback during the outage. Reconcile orders, delivery notices, and invoices with trading partners before treating a missing exchange as a security event.
3. Abacus says customer ERP systems are unaffected. That statement does not establish that a particular exchange was delivered, nor does it establish that no data was accessed from Abacus's internal network.

## Remediation

1. There is no customer ERP patch or version change in Abacus's notice.
2. Use the business-continuity procedure agreed with trading partners for delayed EDI or E-Business documents; do not bypass normal authorization or accounting controls to clear a queue.
3. Follow a subsequent Abacus notice if it identifies affected data, customer actions, or a reauthentication requirement. Do not provide credentials or business documents to an unsolicited caller claiming to restore the service.

## Verification

- Confirm the affected Abacus service is reported available by Abacus and that an authorized test exchange completes and reconciles at both business partners.
- Reconcile the outage window before replaying queued documents, so a restored service does not create duplicate invoices, orders, or deliveries.
- A restored service does not verify that the incident did not involve data access; Abacus has not made that determination public.

## Compromise response

Abacus reports that its internal network was affected and customer ERP systems were not. Preserve failed-exchange records and relevant integration logs, and investigate unauthorized transactions through normal financial and procurement controls. Do not assert that customer data was or was not accessed: Abacus's public notice does not say. If Abacus later notifies an organization of data exposure, follow that notice and assess credentials, documents, and partner systems named there.

## Sources

- [Abacus Research cyberattack information][notice] — company statements dated 2026-12-09 16:45 and 2026-12-10 10:08. The confirmed containment, affected and unaffected services, and restoration expectation.
- [Abaservices Service Status][status] — Abacus's current technical service-status destination.

[notice]: https://abacus.ch/cyberangriff
[status]: https://status.abaservices.ch/
