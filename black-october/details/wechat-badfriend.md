# WeChat for Android: BADFRIEND zero-click chain

**Last updated:** 2026-12-17 (America/New_York)

[Main summary (proposed)](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Citizen Lab reports that a Candiru-operated or -associated server exposed a zero-click chain against **WeChat for Android**. An attacker could send a crafted friend request; when the recipient subsequently opened or foregrounded WeChat, the chain could make code run with WeChat's full app privileges. Citizen Lab reproduced end-to-end execution of its own APK on WeChat 8.0.79 downloaded from WeChat's website and 8.0.77 from Google Play. It reports that Tencent mitigated the server-side portion by at least 2026-10-10 and that the full client fixes appear in the **8.0.80** family, whose first mainline Android release was 2026-10-28. [Citizen Lab][citizen-lab]

**This is a chain, not a High/Critical rating for [CVE-2026-51936](https://www.cve.org/CVERecord?id=CVE-2026-51936).** The chain's impact came from six linked server and client weaknesses: an avatar-URL validation failure, XML attribute injection in the friend-request flow, WeChat SQL injection, the SQLCipher `sqlcipher_export` issue, a WePkg path traversal, and a download-integrity logic error. Only the SQLCipher link has the CVE above. MITRE's CNA record rates SQLCipher before **4.15.0** **CVSS 4.0 2.1 Low** (`CVSS:4.0/AV:L/AC:L/AT:P/PR:N/UI:N/VC:N/VI:L/VA:L/SC:N/SI:N/SA:L`), not High or Critical. Its practical precondition is an existing SQL injection or unrestricted SQL access reaching `sqlcipher_export`; SQLCipher 4.15.0 validates the source database name. WeChat was using an out-of-date copy, but the CVE's low library score does not describe the risk of the whole chained WeChat exploit. [CVE record][cve] [SQLCipher release][sqlcipher-release]

**Evidence and attribution limit:** Citizen Lab attributes the exploit to Candiru in qualified terms (it “appears” to have produced it) after reviewing publicly exposed logs and a panel on infrastructure it assessed as Candiru-linked. It did **not** test the panel, could not obtain the later stages from the attacker server, and assesses the discovered instance was likely for development, testing, or demonstrations rather than a customer deployment. Its logs show the exploit was fired at telephone numbers in Israel, Finland, China, and Yemen; that is evidence of attempted use on that server, **not confirmation that those people, or any other actual victims, were compromised**. The report describes in-the-wild exploitation of the chain but does not publish a victim count, device-forensic confirmation, or a complete payload. [Citizen Lab][citizen-lab]

**CISA KEV:** [CVE-2026-51936](https://www.cve.org/CVERecord?id=CVE-2026-51936) is not listed (catalog 2026.12.16, checked 2026-12-17). Citizen Lab reports active use of the broader WeChat chain; that evidence is separate from a KEV listing and does not establish a confirmed victim for this server instance. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Attack chain and boundaries](#attack-chain-and-boundaries)
  - [What the chain did](#what-the-chain-did)
  - [What the evidence does not establish](#what-the-evidence-does-not-establish)
- [Detection](#detection)
  - [Inventory exposure](#inventory-exposure)
  - [Investigate without creating new risk](#investigate-without-creating-new-risk)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| SQLCipher 4.15.0 released | 2026-04-28 08:00 -0400 | Zetetic released the `sqlcipher_export` source-name validation before Citizen Lab found this WeChat chain. The release calls the issue a defensive-mode bypass and rates it CVSS 4.0 2.1 Low. [SQLCipher release][sqlcipher-release] |
| Candiru-linked panel discovered | Late 2026-09; exact date/time/TZ unknown | While tracking Candiru infrastructure, Citizen Lab found the internet-reachable “Panel – WeChat Server” on port 8001 of an IP in Israel. |
| CVE record published | 2026-09-30 00:19:30 UTC | MITRE published CVE-2026-51936 for SQLCipher before 4.15.0; it does not assign CVEs to the other BADFRIEND links. [CVE record][cve] |
| Private disclosure to Tencent | 2026-10-01; Eastern Time | Citizen Lab disclosed the Android WeChat chain to `security@tencent.com`. [Disclosure appendix][disclosure] |
| Tencent reports mitigation and client updates | 2026-10-08 evening; timezone not further specified | Tencent told Citizen Lab that it had implemented server-side fixes and released client updates. [Disclosure appendix][disclosure] |
| Special 8.0.79 client re-release | 2026-10-08; time/TZ unknown | Citizen Lab says the client fixes first appeared in special 8.0.79 build tag `#8301`. Do not treat an arbitrary 8.0.79 build as the documented fixed floor. [Disclosure appendix][disclosure] |
| Server-side mitigation verified | 2026-10-10; time/TZ unknown | Citizen Lab verified that the server-side issues were mitigated or fixed. A server-side mitigation is not a substitute for updating a vulnerable installed client. [Disclosure appendix][disclosure] |
| First mainline fixed WeChat release | 2026-10-28; time/TZ unknown | WeChat 8.0.80 is the first mainline release Citizen Lab identifies as including the client fixes. [Disclosure appendix][disclosure] |
| **Public announcement** | **2026-12-17; time/TZ unknown** | Citizen Lab published BADFRIEND. [Citizen Lab][citizen-lab] |
| **Last updated** | **2026-12-17 (America/New_York)** | New detailed guide. |

## Attack chain and boundaries

### What the chain did

Citizen Lab describes the following linked stages. This high-level account is for defensive scoping, not instructions to reproduce the exploit:

1. The attacker supplied an avatar URL that WeChat's server accepted without proper quote validation, then sent a friend request. The server put the value into XML without escaping it, enabling an injected duplicate `fromusername` attribute.
2. Android WeChat selected that attacker-controlled attribute and concatenated it into a database query. The injected query reached `sqlcipher_export` in the bundled SQLCipher copy. The pre-4.15.0 SQLCipher flaw let this second SQL injection make database changes that its normal defensive mode would block.
3. Those changes queued WePkg downloads. The WePkg path-traversal and failed-download hash-check logic let the chain write attacker-controlled XWeb files in WeChat's app container.
4. Opening or foregrounding WeChat triggers the downloads; opening or foregrounding it again can load the malicious XWeb version. Citizen Lab says a fresh account also needed a server-side mini-app-use flag before the automatic XWeb load occurred. The payload then ran at WeChat's full app privilege level.

The report says the Google Play build retained the relevant XWeb loading code even though Play policy prevents ordinary automatic XWeb downloading/updating outside Play. The source establishes successful testing on 8.0.77 (Google Play) and 8.0.79 (WeChat website), not a complete vulnerable-version list or a claim about every WeChat/Weixin distribution. [Citizen Lab][citizen-lab]

### What the evidence does not establish

- No victim device or successful infection is publicly confirmed by this report. The logged attempts and Citizen Lab's test execution must not be reported as proof that a particular telephone-number owner was compromised.
- Citizen Lab did not obtain the attacker’s later-stage files. The report says those files may have included additional privilege-escalation exploits, but does not establish that they did.
- Code execution described here is in the WeChat app's sandbox and permissions. The report does not establish Android root, OS-wide compromise, or access to data outside what WeChat could access.
- The source does not publish a complete set of malicious file hashes, payload names, domains, victim-device artefacts, or a supported self-service detector. Lack of a public indicator is an evidence limitation, not a clean result.

## Detection

### Inventory exposure

Identify Android devices with WeChat installed, their installation channel, exact version/build, and when the app was last updated. Use MDM/EMM inventory where available; otherwise read the version in WeChat's own About page or Android's app-information page. An authorized administrator can also read, without changing the device:

```sh
adb shell dumpsys package com.tencent.mm | grep versionName
```

Treat **anything below 8.0.80**, or a version/build that cannot be established, as requiring an update. A special 8.0.79 re-release did contain client fixes, but Citizen Lab's reliable public client floor for ordinary remediation is the 8.0.80 family. The report does not establish whether an app with a different package name, a China-specific distribution, or a later-but-unverifiable repackaging has the same fix; obtain confirmation from its distributor rather than infer it.

Inventory is an exposure check only. It cannot establish that a friend request was delivered, that the chain cleared all of its state conditions, or that code ran. Conversely, a current version does not prove a device was not affected before it updated. [Citizen Lab][citizen-lab]

### Investigate without creating new risk

- Preserve available MDM application inventory, WeChat version/update history, Android security telemetry, DNS/proxy records, and any relevant user reports before retention windows expire. Scope any review to the period when a device had a pre-8.0.80 WeChat build.
- Do not send crafted friend requests, change an avatar URL, query the exposed panel, retrieve alleged payloads, or open a suspect WeChat mini app to test a device. Those are exploit actions, not detection.
- Citizen Lab did not publish sufficient network or file indicators for a general enterprise search. A failed search, absent logs, an unavailable app sandbox, or a normal-looking WeChat installation is **unknown**, not proof that the chain was not used.
- An unexplained friend request or app foreground event alone is not an indicator of compromise. Correlate a report with device state and independently retained telemetry; do not contact people named in the research logs.

## Remediation

1. Update WeChat for Android through its official distribution channel to the newest release available, and require at least **8.0.80** where that is the applicable product line. Prefer the current vendor release over stopping at the historical floor. Do not sideload an APK supplied by a message, an untrusted site, or an incident contact. [Citizen Lab][citizen-lab]
2. Relaunch WeChat after the update and use device-management reporting to confirm every managed device received it. Tencent's server-side mitigation reduces exposure to this reported chain, but it does not replace the client update or address an earlier compromise.
3. Update any product that bundles SQLCipher independently to **4.15.0 or later** through that product's supported update path. This is a separate dependency action: SQLCipher 4.15.0 closes CVE-2026-51936, but it does not by itself remediate WeChat's other chain components or update WeChat. [SQLCipher release][sqlcipher-release]
4. Where immediate updating is impossible, limit use of the old WeChat client for sensitive communications and do not accept unsolicited friend requests. This is risk reduction only; the report supplies no validated client-side configuration workaround. Do not mistake blocking a known contact, removing a friend request after delivery, or relying on server-side mitigation for a fix.
5. For a device suspected of compromise, preserve evidence before uninstalling, clearing WeChat storage, factory-resetting, or replacing it; those actions may remove the relevant app-container artefacts. Plan any cleanup with the incident-response process below.

## Verification

- Re-read the installed WeChat version/build after update and reconcile it with MDM/EMM inventory for every work profile, device owner, and personally owned device in scope. Confirm it is at least 8.0.80 on the applicable Android WeChat line and preferably current.
- Confirm the app came from the authorized store or WeChat distribution process for the organization. A displayed version from an unknown APK source is not adequate provenance.
- Test only ordinary, benign application use on an updated test device, such as opening WeChat and making a normal communication with a consenting colleague. Do **not** emulate a malicious friend request, manipulate downloads, or try to load an XWeb payload.
- This confirms the update deployment, not that Tencent's server controls remain enabled and not that a prior payload was absent or removed. There is no public benign test that proves a historical device was never compromised.

## Compromise response

Treat a credible case as potential compromise of the WeChat account and data accessible to WeChat, while preserving the boundary that this report does not prove Android root or compromise of any particular device.

1. Isolate a suspected device from untrusted networks in a way that preserves it for authorized mobile-forensic collection; avoid repeatedly opening or foregrounding WeChat. Record the device, account, package/version/build, distribution channel, reported time, and any relevant friend-request details.
2. Preserve available MDM, endpoint, network, account, and update records. Engage qualified mobile-forensics and incident-response personnel before app removal, storage clearing, reset, or replacement. The public report does not provide enough IOCs to support a conclusive self-service examination.
3. From a known-clean device, use WeChat/Tencent's official account-recovery and session-management processes as appropriate, and change or revoke credentials, sessions, payment authorizations, and connected-service tokens that case evidence indicates WeChat could have exposed. Notify affected contacts or organizations based on evidence, not merely because a version was vulnerable.
4. After evidence preservation and account recovery, reinstall WeChat from the official source or replace/reset the device under the response plan, then confirm the supported current build. Updating alone closes the disclosed path but cannot establish that attacker code did not already run or that data was not previously accessed.
5. Keep case communications precise: describe Candiru attribution as Citizen Lab's assessment, separate observed exploit attempts from confirmed victim compromise, and do not identify or contact the telephone-number owners mentioned in the logs without a lawful, case-specific basis.

## Sources

- [Citizen Lab — *BADFRIEND: A Look at Candiru’s In-the-Wild Zero-Click Exploit Against Android WeChat Users*][citizen-lab] — primary source for the chain, test versions, Candiru assessment, evidence limitations, server mitigation, client-fix floor, and operational cautions.
- [Citizen Lab disclosure appendix and Tencent correspondence][disclosure] — primary source for the 2026-10-01 disclosure, Tencent's reported 2026-10-08 response, 2026-10-10 server-side verification, special 8.0.79 build, and 8.0.80 mainline release.
- [CVE-2026-51936 CVE record][cve] — MITRE CNA description, affected SQLCipher range before 4.15.0, CVSS 4.0 2.1 Low vector, publication timestamp, and CISA ADP SSVC metadata.
- [Zetetic SQLCipher 4.15.0 release][sqlcipher-release] — release timestamp, source-name validation, practical precondition, low score, integrity boundary, and upgrade guidance.
- [SQLCipher fix commit][sqlcipher-fix] — upstream implementation referenced by the CVE record.
- [CISA Known Exploited Vulnerabilities Catalog JSON feed][kev] — catalog 2026.12.16, released 2026-12-16T20:17:57.528Z, checked 2026-12-17; CVE-2026-51936 is not listed.

[citizen-lab]: https://citizenlab.ca/research/candirus-zero-click-exploit-against-android-wechat-users/
[disclosure]: https://citizenlab.ca/research/candirus-zero-click-exploit-against-android-wechat-users/#appendix-a-vulnerability-disclosure
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-51936
[sqlcipher-release]: https://www.zetetic.net/blog/2026/04/28/sqlcipher-4.15.0-release/
[sqlcipher-fix]: https://github.com/sqlcipher/sqlcipher/commit/30842cda35c88cdfc7a8adba1c9b20821d2c08d1
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
