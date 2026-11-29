# React Native: an unsigned token is accepted as verified

**Last updated:** 2026-11-29 (America/New_York)

[Main React Native summary](../black-october-2026.md#react-native-an-unsigned-token-is-accepted-as-verified) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**VulnCheck rates [CVE-2026-138378](https://www.cve.org/CVERecord?id=CVE-2026-138378) CVSS 4.0 9.1 Critical and CVSS 3.1 7.4 High.** VulnCheck is the CNA. The CVSS 4.0 vector is `CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`. The CVSS 3.1 vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`. On Android, `decode()` in `react-native-pure-jwt` accepted a token whose header said `alg: none` and whose signature was empty. A caller without the secret could forge the claims, and the library treated them as verified. The project's release notes say iOS was not affected, and that `skipValidation: true` still decodes a token without a signature check, as documented. Versions before **3.1.1** are affected on Android. **3.1.1**, published 2026-11-28, rejects every token that is not signed.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-29). The release notes do not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Fix released | 2026-11-28 12:01:58 UTC | v3.1.1. Android only. [Release notes][rel] |
| **Public announcement** | **2026-11-29 13:24:17 UTC** | VulnCheck published [CVE-2026-138378][cve]. CVSS 4.0 9.1 and CVSS 3.1 7.4. |
| **Last updated** | **2026-11-29 (America/New_York)** | New item. |

## Detection

Read the installed version of `react-native-pure-jwt`. Anything before **3.1.1** on Android is inside this. An iOS-only build is outside it, per the release notes. An app that never calls `decode()` to decide who the user is does not take this path. A version you cannot read is unknown, not safe.

`skipValidation: true` is a separate, documented choice. 3.1.1 does not change it.

## Remediation

1. Update `react-native-pure-jwt` to **3.1.1 or later** and ship a new Android build.
2. An app that treats `decode()` as proof of identity should reject a session that was accepted before the update. The library update does not revoke a session the app already stored.
3. Do not turn on `skipValidation` to get past a failing token. That option skips the check on purpose.

## Verification

The Android app's dependency lockfile names `react-native-pure-jwt` **3.1.1 or later**, and the shipped binary was built from that lockfile. Do not send a forged token to a production app to test it.

## Compromise response

A token the old Android build accepted may have set a role or an identity the app then stored. The update does not undo that. Review accounts created or roles changed while a build before 3.1.1 was in use, and sign those sessions out.

## Sources

- [v3.1.1 release notes][rel] — published 2026-11-28 12:01:58 UTC. Android `decode()` accepted `alg: none` with an empty signature. iOS not affected. `skipValidation: true` unchanged. Credits Vishal Suwalka.
- [CVE-2026-138378][cve] — VulnCheck, published 2026-11-29 13:24:17 UTC. CVSS 4.0 9.1 Critical (`CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`) and CVSS 3.1 7.4 High (`CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`). Before 3.1.1.
- [CISA KEV JSON feed][kev] — not listed (catalog 2026.11.27, checked 2026-11-29).

[rel]: https://github.com/zaguiini/react-native-pure-jwt/releases/tag/v3.1.1
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-138378
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
