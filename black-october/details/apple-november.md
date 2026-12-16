# Apple: iMessage, Bluetooth, and libxslt security fixes

**Last updated:** 2026-12-16 (America/New_York)

[Back to Apple summary](../black-october-2026.md#apple-an-imessage-group-accepts-an-outsider-and-a-nearby-bluetooth-device-corrupts-memory) · [Changelog](../../CHANGELOG.md)

Apple released security updates on November 9. Two of the flaws in them have a High score. Apple publishes no score of its own.

**CISA-ADP scores [CVE-2026-113961](https://www.cve.org/CVERecord?id=CVE-2026-113961) CVSS 3.1 7.5 High.** The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`. Apple's description is an authorization issue in Messages: a remote attacker may be able to join an iMessage group chat and receive its messages. The ADP record, timestamped 2026-11-09 21:02:34 UTC, says Exploitation none, Automatable yes, and Technical Impact partial. Apple's record has no score, and NVD has added none of its own. The score above is CISA-ADP's, not Apple's.

**CISA-ADP scores [CVE-2026-113970](https://www.cve.org/CVERecord?id=CVE-2026-113970) CVSS 3.1 8.8 High.** The vector is `CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. Apple's description is a use after free in Bluetooth: an attacker in Bluetooth range may be able to corrupt process memory. The ADP record says Exploitation none, Automatable no, and Technical Impact total. Apple's record has no score.

On December 14, Apple released iOS 27.3 and iPadOS 27.3. Its advisory says [CVE-2026-125350](https://www.cve.org/CVERecord?id=CVE-2026-125350) is a **libxslt** double-free issue: processing maliciously crafted web content may lead to memory corruption. Apple lists iOS 27.3 and iPadOS 27.3 as the fixes for the supported iPhone and iPad models. This is the CVE Chrome describes as a use after free in XML and rates **High**. CISA-ADP scores it CVSS 3.1 **8.8 High** and marks Exploitation **active**; CISA KEV lists it as a Google Chromium vulnerability, added November 10 with a November 24 federal due date. Google says an exploit exists in the wild. Apple’s advisory does not say that the CVE has been exploited on iOS or iPadOS, and the Apple fix does not establish Apple-platform exploitation.

On November 12 Apple released HomeView Software Version 27.2. Its notes list the same two High flaws, CVE-2026-113961 and CVE-2026-113970, plus the seven lower-scored issues and the Brotli fix. On November 18 Apple released HomeView **27.2.1**. Apple's releases page says that update has no published CVE entries. The CVE records still name 27.2, not 27.2.1. A HomeView device is a separate product from the iPhone, iPad, Mac, Watch, and Vision Pro lines.

The same updates fix seven more issues. None of those reaches 7.0. [CVE-2026-113960](https://www.cve.org/CVERecord?id=CVE-2026-113960) lets someone newly added to a group read messages sent before they joined, and it has no score. [CVE-2026-113964](https://www.cve.org/CVERecord?id=CVE-2026-113964) and [CVE-2026-113965](https://www.cve.org/CVERecord?id=CVE-2026-113965) are 5.4: a device in Bluetooth range can pair without the user. [CVE-2026-113968](https://www.cve.org/CVERecord?id=CVE-2026-113968) is 5.4, an AirPlay pairing-code limit. [CVE-2026-113963](https://www.cve.org/CVERecord?id=CVE-2026-113963) is 5.5, an app reading sensitive data. [CVE-2026-113969](https://www.cve.org/CVERecord?id=CVE-2026-113969) has no score. iOS 27.2.1 also lists [CVE-2026-111497](https://www.cve.org/CVERecord?id=CVE-2026-111497), the Brotli decoder flaw already tracked [separately](brotli.md).

**CISA KEV:** [CVE-2026-125350](https://www.cve.org/CVERecord?id=CVE-2026-125350) is listed as Google Chromium, added 2026-11-10 with a federal due date of 2026-11-24 (catalog 2026.12.15, checked 2026-12-16). Neither November High CVE is in the feed, and neither is any of the other seven. CISA-ADP records Exploitation none for both November High CVEs. The KEV listing and Google’s exploitation statement concern the Chrome/Chromium vulnerability; neither reports exploitation on an Apple platform. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| **Public announcement and fixes** | **2026-11-09; time/TZ unknown** | Apple's security releases page dates every update November 9. The page does not give a time. [Releases][releases] |
| CVE records published | 2026-11-09 20:27:59–20:28:01 UTC | Apple CNA. No CVSS score in either record. [CVE-2026-113961][cve961] [CVE-2026-113970][cve970] |
| CISA-ADP scores | 2026-11-09 21:02:34 UTC | 7.5 High for the iMessage flaw, 8.8 High for the Bluetooth flaw. Exploitation none for both. |
| HomeView 27.2 | 2026-11-12; time/TZ unknown | Apple's notes date the release November 12 and list CVE-2026-113961 and CVE-2026-113970. [HomeView 27.2][homeview] |
| **iOS 27.3 and iPadOS 27.3** | **2026-12-14; time/TZ unknown** | Apple released the updates and lists CVE-2026-125350 under libxslt. [iOS 27.3 and iPadOS 27.3][ios273] |
| **Last updated** | **2026-12-16 (America/New_York)** | Added the iOS/iPadOS 27.3 fix for CVE-2026-125350. |

## Detection

1. Read the installed version. On an iPhone or iPad, Settings, General, About, iOS Version or iPadOS Version. On a Mac, Apple menu, About This Mac. On Apple Watch, the Watch app, General, About. On Apple Vision Pro, Settings, General, About.
2. The iMessage flaw, CVE-2026-113961, is fixed below these versions: iOS and iPadOS **26.7.3** and **27.2.1**, macOS Sequoia **15.8.3**, macOS Tahoe **26.7.3**, macOS Golden Gate **27.2.1**, visionOS **27.2.1**, and watchOS **27.2.1**. The CVE record does not list iOS 18, and the [iOS 18.7.12 notes][ios18] do not list this CVE. An iPhone XS, XS Max, or XR on 18.7.12 is still inside the range the record calls affected for this flaw.
3. The Bluetooth flaw, CVE-2026-113970, adds more lines: iOS and iPadOS **18.7.12**, watchOS **26.6.1**, and tvOS **27.2.1**, released November 13. The [tvOS 27.2.1 notes](https://support.apple.com/en-us/149721) list it for Apple TV 4K (2nd generation) and later.
4. CVE-2026-125350 is fixed in iOS and iPadOS **27.3**. Apple's 27.3 advisory lists the supported iPhone and iPad models; it does not name a log line or an Apple-platform exploitation indicator.
5. A version number does not show whether a group was joined or whether a nearby device corrupted memory. Apple names no log line.

## Remediation

Install the latest available update for the device's line, then restart.

| Device | Install |
|---|---|
| iPhone 11 and later, and the iPads listed for 27 | iOS or iPadOS **27.3** ([notes][ios273]). This fixes CVE-2026-125350. |
| iPhone 11 and later, and the iPads listed for 26, that stay on 26 | iOS or iPadOS **26.7.3** ([notes][ios26]) |
| iPhone XS, XS Max, XR, iPad 7th generation | iOS or iPadOS **18.7.12** ([notes][ios18]). This closes the Bluetooth flaw. It does not list the iMessage flaw. |
| Mac | macOS Sequoia **15.8.3**, macOS Tahoe **26.7.3**, or macOS Golden Gate **27.2.1** |
| Apple Watch | watchOS **27.2.1**, or **26.6.1** for the Bluetooth flaw |
| Apple Vision Pro | visionOS **27.2.1** |
| Apple HomeView | HomeView Software Version **27.2** ([notes][homeview]) |

Apple publishes no workaround. The update does not show whether a group was already joined or whether a nearby device already corrupted memory. For CVE-2026-125350, it also does not show whether web content used the flaw; Apple does not report Apple-platform exploitation.

## Verification

- The version in Settings is one of the builds in the table, or later.
- For CVE-2026-125350, confirm iOS or iPadOS **27.3** or later on a model Apple lists for 27.3.
- Check each device on its own. An updated iPhone does not update a Mac signed into the same Apple Account.
- An iPhone on 18.7.12 has the Bluetooth fix and does not have the iMessage fix. The CVE record gives no 18.x build for that one.

## Compromise response

CISA-ADP says Exploitation none for both November flaws, and Apple's notes do not mention attacks. Google says an exploit for CVE-2026-125350 exists in the wild, but Apple does not say it was used on iOS or iPadOS. If a group shows a member nobody added, or messages arrived for someone who was not in it, treat that as a lead and not as proof this CVE was used. Remove the member, and review what that group exchanged. The update does not remove a message already received.

## Sources

- [Apple security releases][releases] — iOS 27.2.1, iOS 26.7.3, iOS 18.7.12, macOS Golden Gate 27.2.1, macOS Sequoia 15.8.3, and the other November 9 updates, each dated 09 Nov 2026 with no time. HomeView 27.2 is dated 12 Nov 2026.
- [HomeView Software Version 27.2][homeview] — released November 12, 2026. Lists CVE-2026-113961, CVE-2026-113970, and the same lower-scored issues as iOS 27.2.1, plus CVE-2026-111497.
- [iOS 27.2.1 and iPadOS 27.2.1][ios27] — nine entries. Messages CVE-2026-113961 and CVE-2026-113960, Bluetooth CVE-2026-113970, CoreUtils CVE-2026-113964 and CVE-2026-113965, AirPlay CVE-2026-113968, rapportd CVE-2026-113969, App Intents CVE-2026-113963, and brotli CVE-2026-111497. Published Date November 09, 2026.
- [iOS 27.3 and iPadOS 27.3][ios273] — released December 14, 2026. Lists CVE-2026-125350 under libxslt: a double free where maliciously crafted web content may lead to memory corruption. Apple lists iOS 27.3 and iPadOS 27.3 as the fixes. The advisory does not report exploitation.
- [iOS 18.7.12 and iPadOS 18.7.12][ios18] — lists CVE-2026-113970 and does not list CVE-2026-113961.
- [CVE-2026-113961][cve961] — Apple CNA. Published 2026-11-09 20:27:59 UTC. No CNA score. CISA-ADP CVSS 3.1 7.5 High, timestamp 2026-11-09 21:02:34 UTC. Exploitation none, Automatable yes, Technical Impact partial.
- [CVE-2026-113970][cve970] — Apple CNA. Published 2026-11-09 20:28:01 UTC. No CNA score. CISA-ADP CVSS 3.1 8.8 High. Exploitation none, Automatable no, Technical Impact total.
- [CVE-2026-125350][cve125350] — Chrome CNA: use after free in XML before 157.0.8103.50, Chromium severity High. CISA-ADP CVSS 3.1 8.8 High and Exploitation active. This record describes Chrome, not Apple-platform exploitation.
- [Google Chrome desktop Stable release, November 9][chrome125350] — Google rates CVE-2026-125350 High and says an exploit exists in the wild.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, checked 2026-12-16. CVE-2026-125350 is listed as Google Chromium, added 2026-11-10 with federal due date 2026-11-24. The November Apple CVEs are not listed.

[releases]: https://support.apple.com/en-us/100100
[ios27]: https://support.apple.com/en-us/149715
[ios273]: https://support.apple.com/en-us/150141
[ios26]: https://support.apple.com/en-us/149716
[ios18]: https://support.apple.com/en-us/149717
[homeview]: https://support.apple.com/en-us/149851
[cve961]: https://www.cve.org/CVERecord?id=CVE-2026-113961
[cve970]: https://www.cve.org/CVERecord?id=CVE-2026-113970
[cve125350]: https://www.cve.org/CVERecord?id=CVE-2026-125350
[chrome125350]: https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop_018223192.html
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
