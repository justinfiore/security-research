# DCMTK: a request replaces a stored image

**Last updated:** 2026-12-01 (America/New_York)

[Main DCMTK summary](../black-october-2026.md#dcmtk-a-request-replaces-a-stored-image) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 CISA published [ICSMA-26-335-02](https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-02). CISA ICS-CERT, the CNA, rates [CVE-2026-125130](https://www.cve.org/CVERecord?id=CVE-2026-125130) **CVSS 3.1 9.1 Critical** and **CVSS 4.0 8.8 High**. The 3.1 vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H`. The 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N`. The record was published 2026-12-01 at 19:21 UTC, and its public date is 18:00 UTC the same day. NVD has not scored it.

An attacker who has not logged in deletes stored objects from a read-only storage area and inserts different objects in their place. The record covers the OFFIS DCMTK toolkit from **3.5.4 through 3.7.0**. CISA says OFFIS was notified and has provided a fix, and that the fix is in the latest commits. No released version number is named. Abhinav Agarwal reported it.

The same advisory covers [CVE-2026-126500](https://www.cve.org/CVERecord?id=CVE-2026-126500), CVSS 3.1 **5.9 Medium** and CVSS 4.0 **6.0 Medium**, on the same versions. Quota eviction picks the oldest study and then deletes every index record whose Study Instance UID starts with that study's UID. The same commit note covers it.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01) for either. The advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| **Public announcement** | **2026-12-01; time/TZ unknown** | ICSMA-26-335-02. CVE-2026-125130 is 9.1 and 8.8. [Advisory][cisa] |
| CVE records | 2026-12-01 19:21 UTC | Public date 2026-12-01 18:00 UTC. CISA ICS-CERT is the CNA. |
| **Last updated** | **2026-12-01 (America/New_York)** | New item. |

## Detection

The product is the OFFIS DCMTK toolkit, version **3.5.4 through 3.7.0**. A deployment that stores DICOM objects with that toolkit's storage service is inside the range. A build newer than 3.7.0 is outside the record's range. Reading the version changes no state. A version you cannot read is unknown, not safe.

## Remediation

1. There is no numbered release. CISA says the fix is in the latest commits. Build from a commit that contains it, or take the build your supplier ships from those commits.
2. Until that build is deployed, do not expose the storage service to networks that do not need it.
3. Deploying the new build does not restore an object that was already replaced.

## Verification

- The running build contains the commits CISA refers to, or the supplier names this advisory in the build you run.
- Do not send a delete to test the flaw.

## Compromise response

The advisory does not report exploitation. The fix does not restore a stored object that was already deleted or replaced. Compare stored studies against a copy you trust, and re-acquire one you cannot account for.

## Sources

- [ICSMA-26-335-02][cisa] — released 2026-12-01. OFFIS DCMTK toolkit 3.5.4 through 3.7.0. CVE-2026-125130 is CVSS 3.1 9.1 and CVSS 4.0 8.8. The fix is in the latest commits. No release number. Credit Abhinav Agarwal.
- [CVE-2026-125130](https://www.cve.org/CVERecord?id=CVE-2026-125130) — published 2026-12-01T19:21:11Z, public date 2026-12-01T18:00:00Z. CISA ICS-CERT is the CNA. CWE-862. An unauthenticated attacker deletes stored objects from a read-only storage area and inserts different ones.
- [CVE-2026-126500](https://www.cve.org/CVERecord?id=CVE-2026-126500) — CVSS 3.1 5.9 Medium, CVSS 4.0 6.0 Medium. Same versions. Quota eviction deletes every index record whose Study Instance UID starts with the chosen study's UID.
- [CSAF](https://github.com/cisagov/CSAF/blob/develop/csaf_files/OT/white/2026/icsma-26-335-02.json) — the same remediation text: the fix is in the latest commits.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-01. Neither is listed.

[cisa]: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-02
