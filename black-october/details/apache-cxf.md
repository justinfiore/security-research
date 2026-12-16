# Apache CXF: JMS StreamMessage bypasses the ObjectMessage restriction

**Last updated:** 2026-12-16 (America/New_York)

[Main Apache CXF summary](../black-october-2026.md#apache-cxf-jms-streammessage-bypasses-the-objectmessage-restriction) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

[CVE-2026-135912](https://www.cve.org/CVERecord?id=CVE-2026-135912) is a deserialization flaw in Apache CXF's JMS transport artifact, `org.apache.cxf:cxf-rt-transports-jms` (CWE-502). Apache rates it **Important** in text. CISA-ADP separately scores it **CVSS 3.1 9.8 Critical**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.

The affected JMS transport rejects inbound `ObjectMessage` values when `allowObjectMessages` is disabled, but affected builds still call `StreamMessage.readObject()` for an inbound `StreamMessage`. A JMS provider that can deserialize serialized Java objects through that method—Apache names the RabbitMQ JMS client in its default configuration—can deserialize the attacker's data before CXF security interceptors run. This can lead to code execution if a suitable gadget chain is on the application classpath.

The affected ranges are **4.2.0 before 4.2.5**, **4.0.0 before 4.1.10**, and **all versions before 3.6.14**. Apache names **4.2.5**, **4.1.10**, and **3.6.14** as fixed. The issue requires the JMS transport to consume the destination, a provider whose `StreamMessage` implementation can deserialize Java objects, and an attacker able to publish to that destination. A CXF endpoint can consume the message, or a CXF client can consume it as a reply. Providers that limit `StreamMessage` to the primitive types allowed by the JMS specification are not affected. A deployment that only uses another CXF transport does not reach this code. `allowObjectMessages=false` is not a protection in affected builds; setting it to true is not a mitigation.

**CISA KEV:** [CVE-2026-135912](https://www.cve.org/CVERecord?id=CVE-2026-135912) is not listed (catalog 2026.12.15, checked 2026-12-16). CISA-ADP's SSVC assessment says exploitation is `none`; that assessment and absence from KEV are not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private discovery/report | Unknown | Apache credits whwlsfb and does not give a report date. [Advisory][advisory] |
| **Public advisory and fixed versions** | **2026-12-11; time/TZ unknown** | Apache says 4.2.5, 4.1.10, and 3.6.14 fix the issue. [Advisory][advisory] |
| CVE record published | 2026-12-14 11:32:52 UTC | Apache CNA record. [CVE record][cve] |
| CISA-ADP enrichment | 2026-12-15 04:55:33 UTC | CVSS 3.1 9.8 Critical; SSVC records exploitation `none`, automatable `yes`, and technical impact `total`. [CVE record][cve] |
| **Last updated** | **2026-12-16 (America/New_York)** | New guide; fixed-version and conditional JMS scope recorded. |

## Detection

1. Inventory deployed applications, containers, and dependency locks for `org.apache.cxf:cxf-rt-transports-jms`, then identify the version actually packaged and loaded. A CXF core dependency without this JMS transport, or a JMS transport that is not used, does not establish exposure.
2. For each affected version, identify CXF JMS endpoints and clients that consume replies. Record every queue or topic they read, the configured JMS provider and its `StreamMessage` behavior. Apache specifically identifies the RabbitMQ JMS client in its default configuration as a provider that can deserialize Java objects; do not assume a different provider is safe without confirming that it limits `StreamMessage` to primitive types.
3. Review who can publish to each consumed destination, including shared topics, service identities, broker bridges, and anonymous or less-trusted producers. The condition is publication to a destination the CXF endpoint or client consumes; an HTTP-facing CXF service alone is not that condition.
4. `allowObjectMessages=false` does not clear an affected JMS deployment: this is the setting the affected `StreamMessage` path bypasses. The advisory supplies no indicator of compromise. Missing broker or application evidence does not prove that deserialization did not occur.

## Remediation

1. Upgrade the deployed `cxf-rt-transports-jms` artifact, and aligned CXF artifacts where the application manages them together, to **4.2.5**, **4.1.10**, or **3.6.14** or a later supported release. Rebuild and redeploy every affected application, then restart each process so it no longer has the old transport loaded. [Apache advisory][advisory]
2. Do not treat `allowObjectMessages=false` as a sufficient interim control on an affected version, and do not enable object messages to address this issue. The fixed code applies that gate to inbound `StreamMessage` values before it reads their body.
3. Until the fixed build is running, restrict publishing to every JMS destination consumed by CXF to only trusted producers. This reduces the attacker-publication condition described by Apache; it is not a vendor-described patch, does not change a provider's behavior, and does not remove a message that was already consumed.

## Verification

- Confirm the artifact in each deployed image or application is **4.2.5**, **4.1.10**, **3.6.14**, or later, as applicable, and that every process was restarted or redeployed from that artifact.
- Confirm expected, authorized JMS traffic still works through each endpoint and client reply path after the upgrade. Do not publish a serialized-object `StreamMessage` to test the fix.
- Recheck broker authorization for all destinations CXF consumes. A restricted destination reduces current exposure but does not establish that earlier messages were harmless.

## Compromise response

If an affected CXF JMS consumer used a provider capable of deserializing objects and an untrusted party could publish to its consumed destination, preserve the relevant broker audit records, application logs, deployment metadata, and message-routing configuration before making disruptive changes where practical. Review unexpected publishers, message properties and destinations, application restarts, child processes, outbound connections, and changes to application data or configuration. The advisory gives no signature that proves exploitation, and deserialization occurs before CXF security interceptors. If investigation finds evidence of code execution, contain and rebuild the application environment from trusted artifacts and rotate credentials or secrets that process could read. Upgrading does not remove attacker changes already made.

## Sources

- [Apache CXF advisory][advisory] — public announcement on 2026-12-11. Important severity; exact affected and fixed versions; JMS-provider, destination-publication, interceptor-order, primitive-only-provider, and gadget-chain conditions.
- [Official CVE record][cve] — Apache CNA record published 2026-12-14 11:32:52 UTC. Identifies `org.apache.cxf:cxf-rt-transports-jms`, CWE-502, CISA-ADP CVSS 3.1 9.8 Critical, and CISA-ADP SSVC.
- [Apache fix commit][fix] — applies the `allowObjectMessages` gate to inbound `StreamMessage` handling before `readObject()`.
- [CISA KEV JSON][kev] — catalog 2026.12.15, checked 2026-12-16; CVE-2026-135912 not listed.

[advisory]: https://cxf.apache.org/security-advisories.data/CVE-2026-135912.txt
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-135912
[fix]: https://github.com/apache/cxf/commit/bfb81ca9f977f5ba8d63fdb94d3812730d257c4b
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
