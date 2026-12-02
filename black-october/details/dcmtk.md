# DCMTK: a request replaces a stored image

**Last updated:** 2026-12-02 (America/New_York)

[Main DCMTK summary](../black-october-2026.md#dcmtk-a-request-replaces-a-stored-image) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-01 CISA published [ICSMA-26-335-02](https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-02). CISA ICS-CERT, the CNA, rates [CVE-2026-125130](https://www.cve.org/CVERecord?id=CVE-2026-125130) **CVSS 3.1 9.1 Critical** and **CVSS 4.0 8.8 High**. The 3.1 vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H`. The 4.0 vector is `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N`. The record was published 2026-12-01 at 19:21 UTC, and its public date is 18:00 UTC the same day. NVD has not scored it.

An attacker who has not logged in deletes stored objects from a read-only storage area and inserts different objects in their place. The record covers the OFFIS DCMTK toolkit from **3.5.4 through 3.7.0**. CISA says OFFIS was notified and has provided a fix, and that the fix is in the latest commits. The advisory names no release. The commits are in **DCMTK 3.7.1**, a public minor release dated 2026-10-15. The change note for 2026-09-13, credited to Abhinav Agarwal, closes issue #1283: a C-STORE sent on the Verification presentation context bypassed the refusal that enforces "Access R" and then triggered the quota deletion. Abhinav Agarwal reported it.

The same advisory covers [CVE-2026-126500](https://www.cve.org/CVERecord?id=CVE-2026-126500), CVSS 3.1 **5.9 Medium** and CVSS 4.0 **6.0 Medium**, on the same versions. Quota eviction picks the oldest study and then deletes every index record whose Study Instance UID starts with that study's UID. The same day's change note closes issue #1284 for it, and 3.7.1 contains that too. Debian's tracker, read 2026-12-02, still ships 3.6.7 on bookworm, 3.6.9 on trixie, and 3.7.0 on forky and sid, and it does not yet list either CVE.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-02) for either. The advisory does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| DCMTK 3.7.1 | 2026-10-15; time/TZ unknown | The GitHub release. The change notes are dated 2026-09-13 and close issues #1283 and #1284. The notes do not use the CVE IDs. [Release][rel] |
| **Public announcement** | **2026-12-01; time/TZ unknown** | ICSMA-26-335-02. CVE-2026-125130 is 9.1 and 8.8. The advisory still says the fix is in the latest commits and names no release. [Advisory][cisa] |
| CVE records | 2026-12-01 19:21 UTC | Public date 2026-12-01 18:00 UTC. CISA ICS-CERT is the CNA. |
| **Last updated** | **2026-12-02 (America/New_York)** | 3.7.1 contains both fixes. |

## Detection

The product is the OFFIS DCMTK toolkit, version **3.5.4 through 3.7.0**. A deployment that stores DICOM objects with that toolkit's storage service is inside the range. **3.7.1** and a build taken from the commits after 2026-09-13 are outside it. A Debian package is not: bookworm, trixie, forky, and sid are all still below 3.7.1. Reading the version changes no state. A version you cannot read is unknown, not safe.

## Remediation

1. Install **DCMTK 3.7.1 or later**. The release is dated 2026-10-15 and contains the fixes for both issues, #1283 and #1284. CISA's advisory still says the fix is in the latest commits and names no release. A distribution package is not that release yet: Debian bookworm, trixie, forky, and sid are all below 3.7.1.
2. Until that build is deployed, do not expose the storage service to networks that do not need it.
3. Deploying the new build does not restore an object that was already replaced.

## Verification

- The running build is 3.7.1 or later, or the supplier names this advisory in the build you run.
- Do not send a delete to test the flaw.

## Compromise response

The advisory does not report exploitation. The fix does not restore a stored object that was already deleted or replaced. Compare stored studies against a copy you trust, and re-acquire one you cannot account for.

## Sources

- [ICSMA-26-335-02][cisa] — released 2026-12-01. OFFIS DCMTK toolkit 3.5.4 through 3.7.0. CVE-2026-125130 is CVSS 3.1 9.1 and CVSS 4.0 8.8. The fix is in the latest commits. No release number. Credit Abhinav Agarwal.
- [CVE-2026-125130](https://www.cve.org/CVERecord?id=CVE-2026-125130) — published 2026-12-01T19:21:11Z, public date 2026-12-01T18:00:00Z. CISA ICS-CERT is the CNA. CWE-862. An unauthenticated attacker deletes stored objects from a read-only storage area and inserts different ones.
- [CVE-2026-126500](https://www.cve.org/CVERecord?id=CVE-2026-126500) — CVSS 3.1 5.9 Medium, CVSS 4.0 6.0 Medium. Same versions. Quota eviction deletes every index record whose Study Instance UID starts with the chosen study's UID.
- [CSAF](https://github.com/cisagov/CSAF/blob/develop/csaf_files/OT/white/2026/icsma-26-335-02.json) — the same remediation text: the fix is in the latest commits.
- [DCMTK 3.7.1][rel] — GitHub release published 2026-10-15T12:44:23Z. `docs/CHANGES.371` dates both fixes 2026-09-13, credits Abhinav Agarwal, and closes issues #1283 and #1284. The notes do not use the CVE IDs.
- [Debian source package dcmtk](https://security-tracker.debian.org/tracker/source-package/dcmtk) — read 2026-12-02. bookworm 3.6.7-9~deb12u4, trixie 3.6.9-5+deb13u3, forky and sid 3.7.0+really3.7.0-7. Neither CVE is listed there yet.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, released 2026-11-30T19:44:39.2733Z, checked 2026-12-02. Neither is listed.

[cisa]: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-02
[rel]: https://github.com/DCMTK/dcmtk/releases/tag/DCMTK-3.7.1
