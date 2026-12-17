# Apple IOSurfaceAccelerator: a malicious app reaches kernel privileges

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2022-26771](https://www.cve.org/CVERecord?id=CVE-2022-26771)** is a memory-corruption flaw in Apple's **IOSurfaceAccelerator** component. Apple says a malicious application may execute arbitrary code with kernel privileges. Apple fixed it in **iOS and iPadOS 15.5, tvOS 15.5, and watchOS 8.6**. The public Apple material does not name a workaround or an indicator of compromise.

Apple, the CNA, publishes no CVSS score. **NVD rates the CVE CVSS 3.1 7.8 High**, vector `CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H`. The local, user-interaction-required vector is consistent with Apple's stated malicious-application precondition; it is not a claim that a web page alone reaches the kernel.

**CISA KEV:** Listed — added 2026-12-16, federal due date 2026-12-19. Ransomware use is Unknown. CISA requires agencies to follow the linked BOD 26-04 mitigation and forensics-triage guidance; the due date applies to U.S. federal civilian agencies and is an urgency signal for other organizations. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Apple fixes available** | **2022-05-16; time/TZ unknown** | Apple published iOS/iPadOS 15.5, tvOS 15.5, and watchOS 8.6 security content. [Apple advisories][apple-ios] [Apple tvOS advisory][apple-tvos] [Apple watchOS advisory][apple-watchos] |
| CVE record published | 2022-05-26 19:26:34 UTC | Apple CNA record. It names the same fixed releases. [CVE record][cve] |
| **CISA KEV** | **2026-12-16; time/TZ unknown** | Added with a federal due date of 2026-12-19. [KEV][kev] |
| **Last updated** | **2026-12-17 (America/New_York)** | New guide after the KEV addition. |

## Detection

1. Inventory iPhone, iPad, Apple TV, and Apple Watch versions through MDM or each device's About page. The historical vulnerable floors are **below iOS/iPadOS 15.5, tvOS 15.5, and watchOS 8.6**. A device on a later supported release is beyond this affected range.
2. The 2022 Apple notices name the supported hardware for their releases: iPhone 6s and later, the listed iPad models and iPod touch (7th generation) for iOS/iPadOS; Apple TV HD and the listed Apple TV 4K models for tvOS; and Apple Watch Series 3 and later for watchOS. Hardware not named by the old notice is not thereby known safe; determine its last vendor-supported version.
3. Apple publishes no log signature, process name, or other IOC for this CVE. A version check establishes exposure to the disclosed affected range, not whether the flaw was used.

## Remediation

1. Install the latest update Apple offers for every managed iPhone, iPad, Apple TV, and Apple Watch. At a minimum, the applicable historical floors are iOS/iPadOS **15.5**, tvOS **15.5**, and watchOS **8.6**.
2. Restart the device if the normal Apple update flow requires it, and keep MDM update enforcement enabled where it is available. An iPhone update does not update a paired watch, Apple TV, or another device.
3. Apple publishes no supported workaround for a device that cannot install a fixed version. Restrict that device's access to organizational data and plan replacement rather than treating app-install restrictions as a fix.

## Verification

- Read the installed version after the update: Settings, General, About on iPhone or iPad; Settings, System, About on Apple TV; or Watch app, General, About for the paired watch.
- Confirm it is at or beyond the applicable fixed floor, preferably the newest release offered for that hardware.
- Do not install a malicious application or use an exploit sample to test the update.

## Compromise response

CISA's KEV listing establishes reliable evidence of exploitation, but neither CISA's catalog entry nor Apple's 2022 notices identifies an actor, an app, or an IOC. Preserve MDM inventory, installed-app records, device backups, and endpoint telemetry before wiping a suspected device. Review for unexpected mobile-device-management profiles, unfamiliar apps, and credential use from the device; remove or isolate a device under the organization's mobile incident-response procedure. Updating closes the disclosed flaw but does not establish that an earlier kernel-level compromise did not persist.

## Sources

- [Apple iOS 15.5 and iPadOS 15.5 security content][apple-ios] — IOSurfaceAccelerator; a malicious application may execute code with kernel privileges; fixed by iOS/iPadOS 15.5.
- [Apple tvOS 15.5 security content][apple-tvos] and [watchOS 8.6 security content][apple-watchos] — the same IOSurfaceAccelerator CVE and their respective fixed releases.
- [CVE-2022-26771][cve] — Apple CNA record, published 2022-05-26. It names the four fixed releases and no CNA CVSS score.
- [NVD record][nvd] — CVSS 3.1 7.8 High, NVD primary vector.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, released 2026-12-16T20:17:57.528Z, checked 2026-12-17. Listed 2026-12-16; federal due date 2026-12-19; ransomware use Unknown.

[apple-ios]: https://support.apple.com/en-us/HT213258
[apple-tvos]: https://support.apple.com/en-us/HT213254
[apple-watchos]: https://support.apple.com/en-us/HT213253
[cve]: https://www.cve.org/CVERecord?id=CVE-2022-26771
[nvd]: https://nvd.nist.gov/vuln/detail/CVE-2022-26771
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
