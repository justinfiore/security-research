# Erlang/OTP: a TLS 1.2 client accepts a server with no certificate

**Last updated:** 2026-11-30 (America/New_York)

[Main guide](../black-october-2026.md#erlangotp-a-tls-12-client-accepts-a-server-with-no-certificate)

The Erlang Ecosystem Foundation rates [CVE-2026-124286](https://www.cve.org/CVERecord?id=CVE-2026-124286) **Critical, CVSS 4.0 9.1**. The vector is `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`. Attack requirements are Present. NVD has not scored it. The weakness is CWE-347, improper verification of a cryptographic signature.

An Erlang/OTP TLS client configured for full server authentication completes a TLS 1.2 handshake when the server sends no Certificate message and a ServerKeyExchange with no signature. The handshake code treats that missing signature as anonymous and accepts it. Certificate path validation, `verify_fun`, and the hostname check do not run. `ssl:connect/3` returns `{ok, Socket}` with `{verify, verify_peer}` set. An attacker who can sit on the path then impersonates any server the client meant to reach, and can read and modify the traffic. The attacker picks the cipher suite, so the key type in the real certificate does not matter. The default client offers TLS 1.2 and the affected key exchanges.

TLS 1.3 is not affected. Cipher suites with no ServerKeyExchange, which are RSA key transport, ECDH_RSA, and ECDH_ECDSA, are not affected. Servers are not affected. The same flaw applies to a DTLS client.

The advisory names the patched releases as **27.3.4.14**, **28.5.0.9**, and **29.0.3**. OTP 27.3.4.14 contains the June fix, commit `d9a93196`, and every later 27.3.4 release contains it, including 27.3.4.20. OTP 28.5.0.9, published 2026-11-24, lists this CVE in its release notes. OTP 29.0.3 contains the same June fix, and 29.1.3 is past it. OTP 26 and older are past the project's three-release support window and get no patch. The advisory was published 2026-11-24. It does not report exploitation.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-30). The catalog's Erlang entry is the older SSH flaw, CVE-2025-32433, not this one. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Fix on the 29 and 27 lines | 2026-06-11 07:41:32 UTC | Commit `d9a93196`, "ssl: Make anonymous handling stricter." It is an ancestor of OTP-29.0.3 and of OTP-27.3.4.14. [Commit](https://github.com/erlang/otp/commit/d9a931963d3d49c7f73ea509221c9c66737977c7) |
| CVE reserved | 2026-11-12 20:33:15 UTC | [CVE-2026-124286](https://www.cve.org/CVERecord?id=CVE-2026-124286) |
| Fix on the 28 line | 2026-11-23 20:09:57 UTC | Merged to maint-28 as `a7f7f2ab`. The advisory's commit for this line is `74782afe`, dated 2026-11-13, and that commit is not an ancestor of the 27 or 29 tags. |
| **Fix released** | **2026-11-24** | OTP-28.5.0.9 at 14:34:54 UTC names CVE-2026-124286. OTP-29.1.3 is 12:17:43 UTC the same day. OTP-27.3.4.20 is 15:02:12 UTC and does not name the CVE; the fix was already in 27.3.4.14, tagged 2026-07-02. |
| **Public announcement** | **2026-11-24 14:58:58 UTC** | GHSA-7mff-v332-665j. CVSS 4.0 9.1. The CVE record is 15:12:02 UTC the same day. [Advisory][ghsa] |
| **Last updated** | **2026-11-30 (America/New_York)** | New item. The advisory is November 24. |

## Detection

Read the OTP version of every application that opens TLS with the Erlang `ssl` application. `erl -eval 'io:format("~s~n",[erlang:system_info(otp_release)]),halt().' -noshell` prints only the major version. The patch level is in `lib/ssl/ebin/ssl.app` or in the release file the install was built from. A container that copies a compiled release does not move when the base image's package manager does.

| Line | Affected | Fixed |
|---|---|---|
| OTP 29 | Before 29.0.3 | 29.0.3 or later, including 29.1.3 |
| OTP 28 | Before 28.5.0.9 | 28.5.0.9 or later |
| OTP 27 | Before 27.3.4.14 | 27.3.4.14 or later, including 27.3.4.20 |
| OTP 26 and older | Affected from 17.0, and out of support | No patch. Move to 27, 28, or 29 |

The `ssl` application floors in the advisory are 11.7.3, 11.6.0.8, and 11.2.12.10. Those travel with the OTP releases above. A client that offers only TLS 1.3 is outside the flaw. A client that offers TLS 1.2, which is the default, is inside it. Servers are not affected. A version you cannot read is unknown, not safe. Reading the version changes no state.

RabbitMQ, CouchDB, EMQX, and other products that ship their own OTP build are affected when that build is below the floor. The product's own advisory, if it has one, names the build to install. This guide did not find one.

## Remediation

1. Upgrade the line you run and restart every node that loaded `ssl`: OTP **29** to **29.0.3 or later** (29.1.3 is current), OTP **28** to **28.5.0.9 or later**, OTP **27** to **27.3.4.14 or later**. The [downloads page](https://www.erlang.org/downloads) is the vendor's distribution. OTP's version order is not numeric: 28.5.0.9 is after 28.5.0.8 and before 28.6.
2. OTP 26 and older get no patch. Move them to a supported line. The project supports the newest three releases, which are 27, 28, and 29.
3. A client that cannot move yet, and that can require TLS 1.3, sets `{versions, ['tlsv1.3']}`. That drops the affected handshake. The advisory's last resort, offering only static RSA key transport, has no forward secrecy, and many servers refuse it. Prefer the upgrade.

A distribution package can lag the upstream tag. Debian, Ubuntu, and the other OS packages were not rechecked for this run. The floor above is the upstream release.

## Verification

- The running node reports a release at or after the floor for its line, and it was restarted after that install.
- Do not point a client at a server that omits its certificate to test the bypass.

## Compromise response

The advisory does not report exploitation. A client that completed a TLS 1.2 handshake against a peer whose certificate does not match the name it asked for is the place to look. The upgrade does not show whether that happened. Credentials the client sent on such a connection should be treated as exposed.

## Sources

- [GHSA-7mff-v332-665j][ghsa] — Erlang/OTP, published 2026-11-24 14:58:58 UTC. CVSS 4.0 9.1. Patched in 29.0.3, 28.5.0.9, and 27.3.4.14, and in `ssl` 11.7.3, 11.6.0.8, and 11.2.12.10. TLS 1.3 and servers are not affected. No exploitation statement.
- [CVE-2026-124286](https://www.cve.org/CVERecord?id=CVE-2026-124286) — Erlang Ecosystem Foundation, published 2026-11-24 15:12:02 UTC. Same score. [CNA page](https://cna.erlef.org/cves/CVE-2026-124286.html).
- [OTP-28.5.0.9](https://github.com/erlang/otp/releases/tag/OTP-28.5.0.9) — published 2026-11-24 14:34:54 UTC. The release notes list CVE-2026-124286. [OTP-29.1.3](https://github.com/erlang/otp/releases/tag/OTP-29.1.3) is 12:17:43 UTC the same day. [OTP-27.3.4.14](https://github.com/erlang/otp/releases/tag/OTP-27.3.4.14) is 2026-07-02 and already contains the fix.
- [Supported versions](https://www.erlang.org/versions) — the project supports the last three releases. OTP 26 is marked no longer supported. [SECURITY.md](https://github.com/erlang/otp/blob/master/SECURITY.md).
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.27, checked 2026-11-30. CVE-2026-124286 is not listed.

[ghsa]: https://github.com/erlang/otp/security/advisories/GHSA-7mff-v332-665j
