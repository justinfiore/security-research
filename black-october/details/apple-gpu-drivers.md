# Apple GPU Drivers: an app can disclose kernel memory

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2022-32793](https://www.cve.org/CVERecord?id=CVE-2022-32793)** covers multiple out-of-bounds writes in Apple's **GPU Drivers**. Apple says an app may disclose kernel memory. The affected Apple releases are fixed in **macOS Monterey 12.5, iOS and iPadOS 15.6, tvOS 15.6, and watchOS 8.7**. Apple does not publish a CVSS score, exploitation statement, workaround, or IOC in these 2022 notices.

**NVD rates the CVE CVSS 3.1 7.5 High**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`. This is NVD's score, not Apple's. Its network/no-user-interaction vector conflicts with Apple's description that an app performs the kernel-memory disclosure; this guide preserves both rather than treating the score as an Apple attack-path statement.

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
| **Apple fixes available** | **2022-07-20; time/TZ unknown** | Apple published security content for macOS Monterey 12.5, iOS/iPadOS 15.6, tvOS 15.6, and watchOS 8.7. [Apple advisories][apple-macos] [Apple iOS/iPadOS advisory][apple-ios] [Apple tvOS advisory][apple-tvos] [Apple watchOS advisory][apple-watchos] |
| CVE record published | 2022-08-24; time unknown | Apple CNA record. [CVE record][cve] |
| **CISA KEV** | **2026-12-16; time/TZ unknown** | Added with a federal due date of 2026-12-19. [KEV][kev] |
| **Last updated** | **2026-12-17 (America/New_York)** | New guide after the KEV addition. |

## Detection

1. Inventory macOS Monterey, iPhone, iPad, Apple TV, and Apple Watch versions through device management or the platform's About view. The historical affected floors are below **macOS Monterey 12.5**, **iOS/iPadOS 15.6**, **tvOS 15.6**, and **watchOS 8.7**.
2. The advisory applies to the GPU Drivers component. It requires the affected Apple operating system, not merely a Mac or mobile device that uses a GPU. A device on a later Apple release is beyond the range in the Apple CNA record.
3. Apple does not name a kernel log, crash signature, malicious app, or other IOC. Absence of an unexpected GPU-related event cannot rule out prior disclosure of kernel memory.

## Remediation

1. Install the latest update Apple offers for each Mac, iPhone, iPad, Apple TV, and Apple Watch. The minimum documented historical fixed builds are macOS Monterey **12.5**, iOS/iPadOS **15.6**, tvOS **15.6**, and watchOS **8.7**.
2. Install the update separately on every device. Updating an iPhone does not update its paired watch, and updating a Mac does not update an Apple TV.
3. Apple supplies no workaround for an unpatchable device. Limit its access to organizational services and retire or replace it; reducing local app installation is defense in depth, not a documented fix.

## Verification

- Read the installed operating-system version after the update and confirm it meets the applicable fixed floor, preferably the newest version offered for that hardware.
- For a Mac, use Apple menu, About This Mac. For mobile devices, use Settings, General, About. Use Settings, System, About on Apple TV and Watch app, General, About for the paired watch.
- Do not run a kernel-memory read, a crafted graphics workload, or an exploit proof of concept as a verification test.

## Compromise response

CISA's KEV listing establishes reliable evidence of exploitation, but the catalog and Apple notices do not identify the exploiting app, activity, or persistence mechanism. Preserve device-management inventory, installed-app history, relevant system diagnostics, backups, and authentication telemetry before resetting a suspected endpoint. Investigate unexpected profiles, unknown apps, elevated-access artifacts, and unusual credential use through the mobile or macOS incident-response process. A successful update prevents the disclosed path but does not prove a previously compromised device is clean.

## Sources

- [Apple macOS Monterey 12.5 security content][apple-macos], [iOS 15.6 and iPadOS 15.6 security content][apple-ios], [tvOS 15.6 security content][apple-tvos], and [watchOS 8.7 security content][apple-watchos] — GPU Drivers entries for CVE-2022-32793 and the platform-specific fixed releases.
- [CVE-2022-32793][cve] — Apple CNA record, published 2022-08-24. It describes the out-of-bounds writes, kernel-memory disclosure, and fixed releases; Apple provides no CVSS score.
- [NVD record][nvd] — CVSS 3.1 7.5 High, NVD primary vector. The vector's network precondition differs from Apple's app-based impact statement.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, released 2026-12-16T20:17:57.528Z, checked 2026-12-17. Listed 2026-12-16; federal due date 2026-12-19; ransomware use Unknown.

[apple-macos]: https://support.apple.com/en-us/HT213345
[apple-ios]: https://support.apple.com/en-us/HT213346
[apple-tvos]: https://support.apple.com/en-us/HT213342
[apple-watchos]: https://support.apple.com/en-us/HT213340
[cve]: https://www.cve.org/CVERecord?id=CVE-2022-32793
[nvd]: https://nvd.nist.gov/vuln/detail/CVE-2022-32793
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
