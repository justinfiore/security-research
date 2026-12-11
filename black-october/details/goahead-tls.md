# GoAhead TLS backend flaws: detection and remediation

**Last updated:** 2026-12-11 (America/New_York)

[Main GoAhead summary](../black-october-2026.md#goahead-embedded-web-server-tls-backend-flaws-bypass-revocation-or-expose-sessions) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

GoAhead 3.4.5–6.1.0 can inherit three distinct TLS defects according to its backend and compiled verification settings. [CVE-2026-115881](https://www.cve.org/CVERecord?id=CVE-2026-115881) is an OpenSSL-compatible backend CRL enforcement failure; EmbedThis rates it CVSS 9.1 Critical. [CVE-2026-115884](https://www.cve.org/CVERecord?id=CVE-2026-115884) is a LibreSSL legacy-verifier chain-depth bypass, rated 7.4 High. The related Mbed TLS finite-field DHE parameter truncation has no public CVE and is rated 5.9 Medium by FoxIO.

**CISA KEV:** Not listed (catalog 2026.11.10, checked 2026-11-12) for either CVE. FoxIO published proof-of-concept reproductions, but no in-the-wild exploitation was reported. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

The same 6.1.1 release also fixes a Windows-only flaw published November 8. [CVE-2026-121706](https://www.cve.org/CVERecord?id=CVE-2026-121706), GitHub [GHSA-mj5c-4rh5-f5pf](https://github.com/embedthis/goahead/security/advisories/GHSA-mj5c-4rh5-f5pf), is CVSS 3.1 8.1 High: on a Windows build with CGI on, a request with no login can change the arguments a CGI program receives, and an interpreter such as `php-cgi.exe` can then run code. GoAhead ships no interpreter, so this needs one the operator deployed. POSIX, VxWorks and WinCE builds are not affected. Two more advisories from the same day, CVE-2026-121704 and CVE-2026-121703, are 6.5 Medium and are fixed in the same release.

GoAhead **6.2.0**, published 2026-12-07, is the current security and reliability release. Its TLS build requirements are OpenSSL 3.0+ or Mbed TLS 3.6.7+; LibreSSL is not a supported TLS backend for that release. Its release notes state that no vulnerability known to the manufacturer remains open. The release also changes defaults and requires embedding applications to be rebuilt against the 6.2.0 headers and their routes, build settings, and clients reviewed.

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and evidence |
|---|---|
| Private reports | 2026-04-22 through 2026-04-30; FoxIO reports LibreSSL, Mbed TLS and OpenSSL findings separately. |
| Fixed release | 2026-08-02; GoAhead 6.1.1. |
| Vendor advisories | 2026-10-12; GOAHEAD-SA-2026-0004 through -0006. |
| Public disclosure | 2026-10-26 20:21 UTC; FoxIO analysis and PoCs. |
| Windows CGI argument injection | 2026-11-08; time unknown | GHSA-mj5c-4rh5-f5pf, CVE-2026-121706, CVSS 3.1 8.1. Fixed in the same 6.1.1. |
| LibreSSL depth check reported incomplete | 2026-10-30; time unknown | EmbedThis confirms the 6.1.1 depth check does not fire on LibreSSL's legacy verifier. Bitsight published the report on 2026-11-10. No newer release. [Bitsight][bitsight] |
| Current release | 2026-12-07 04:13 UTC | GoAhead 6.2.0. TLS requires OpenSSL 3.0+ or Mbed TLS 3.6.7+; review its breaking and behavior changes before upgrading. [Release][release] |

## Detection

Inventory every appliance and embedded image that contains GoAhead, then obtain the supplier's TLS-backend and build-setting information. A GoAhead version alone cannot establish exposure.

- **OpenSSL-compatible:** affected only when a CRL is configured; mTLS deployments are the highest-risk case. A successful load of the CRL does not prove it is enforced before 6.1.1.
- **Mbed TLS:** affected only for TLS 1.2 `TLS_DHE_RSA_*` negotiation with a client that accepts the malformed finite-field parameters. TLS 1.3 and ECDHE are not this path. FoxIO lists affected JA4S patterns and cipher suites; use passive authorized logs rather than sending test handshakes to production.
- **LibreSSL legacy:** affected only by LibreSSL 3.2.x or 3.3.2–3.3.6 with `VERIFY_PEER=1` and `VERIFY_ISSUER=0`. OpenSSL, BoringSSL, AWS-LC and LibreSSL 4.x do not have this legacy-verifier trigger.

Missing build metadata is **unknown**, not safe. Device firmware may statically link its TLS library, so operating-system package versions are insufficient.

## Remediation

1. Upgrade OpenSSL-compatible and Mbed TLS GoAhead builds to **6.2.0**, using the device vendor's supported firmware path. The same release requires OpenSSL 3.0+ or Mbed TLS 3.6.7+, so rebuild embedding applications and review the release's breaking and behavior changes. GoAhead 6.1.1 is the first release that fixes the documented OpenSSL-compatible and Mbed TLS defects and the Windows CGI argument injection, CVE-2026-121706. On a Windows build that serves an interpreter such as `php-cgi.exe` from a CGI route, that flaw is the reason to move, and until the firmware is in, take that interpreter off the route or turn CGI off.
2. For legacy LibreSSL builds, set `VERIFY_ISSUER=1` with a trusted CA bundle, or migrate to a supported 6.2.0 TLS backend (OpenSSL 3.0+ or Mbed TLS 3.6.7+). Do not treat 6.1.1 as the fix for that case. Bitsight reports that 6.1.1, built with LibreSSL 3.3.6, still accepted a 17-certificate chain, and EmbedThis confirmed on October 30 that the new depth comparison never fires because the legacy verifier caps the depth it reports at the limit. GoAhead 6.2.0 no longer supports LibreSSL, and its release notes state that no manufacturer-known vulnerability remains open. Confirm the configuration does not lock out required managed clients before rollout.
3. Until an upgrade is available, confine device management interfaces to a dedicated management network and revoke or remove untrusted client identities through the appliance's supported controls. Do not rely on a configured CRL alone on affected OpenSSL-compatible builds.
4. Do not disable certificate validation to work around deployment problems; that broadens the affected trust boundary.

## Verification

- On a staging device, verify the vendor reports GoAhead 6.2.0 and OpenSSL 3.0+ or Mbed TLS 3.6.7+ after firmware installation.
- For mTLS, use a normal, authorized valid client certificate and confirm normal administrative access. Do **not** test with a revoked certificate or malformed DHE parameters on production.
- Confirm management access remains restricted to the intended management network and that no old device image or failover appliance remains in service.

## Compromise response

For suspected unauthorized management access, preserve appliance audit, TLS and authentication logs before resetting or upgrading. Review administrative accounts, configuration changes, firmware images, certificates and credentials reachable from the device; rotate affected management credentials and rebuild the appliance from a verified vendor image if its integrity is uncertain. A patch prevents the documented paths but cannot establish that earlier access did not occur.

## Sources

- [FoxIO technical disclosure](https://foxio.io/blog/choose-your-backend-three-tls-bugs-in-goahead): affected configurations, proof-of-concept evidence and mitigations.
- [GOAHEAD-SA-2026-0004 / CVE-2026-115884](https://github.com/embedthis/goahead/security/advisories/GHSA-r392-vqwx-3r4g) and [GOAHEAD-SA-2026-0006 / CVE-2026-115881](https://github.com/embedthis/goahead/security/advisories/GHSA-5m75-xq69-c3c5).
- [Bitsight][bitsight] — published 2026-11-10. GoAhead 6.1.1 with LibreSSL 3.3.6 accepted a 17-certificate chain. EmbedThis confirmed on 2026-10-30 that the depth check does not work on the legacy verifier and that the fix is in the next release. No newer release as of publication. EmbedThis does not treat it as a new vulnerability.
- [GOAHEAD-SA-2026-0005](https://github.com/embedthis/goahead/security/advisories/GHSA-fmvx-2xfx-2gq4) and [GoAhead SSL documentation](https://www.embedthis.com/goahead/doc/users/ssl.html).
- [GoAhead 6.2.0][release] — published 2026-12-07. Current security and reliability release; TLS requires OpenSSL 3.0+ or Mbed TLS 3.6.7+, no longer supports LibreSSL, and states that no manufacturer-known vulnerability remains open. Rebuild embedding applications and review breaking changes.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.10.27.

[bitsight]: https://www.bitsight.com/blog/cve-2026-115884-goahead-tls-vulnerabilities-incomplete-fix
[release]: https://github.com/embedthis/goahead/releases/tag/v6.2.0
