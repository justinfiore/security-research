# Firefox: a layout bug can run code from a web page

**Last updated:** 2026-12-11 (America/New_York)

[Back to Firefox summary](../black-october-2026.md#firefox-a-layout-bug-can-run-code-from-a-web-page) · [Changelog](../../CHANGELOG.md)

**Mozilla rates [CVE-2026-120572](https://www.cve.org/CVERecord?id=CVE-2026-120572) High.** [MFSA 2026-123][mfsa], announced 2026-11-03, gives the advisory and this one issue that rating. The CNA record publishes no numeric score and no vector. NVD shows **CVSS 3.1 8.8 High** from CISA-ADP, `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H`, with CWE-119. The description is one sentence: incorrect boundary conditions in the Layout: Block and Inline component, fixed in Firefox **159.0.1**. Neither Mozilla nor the CVE record says which versions before 159.0.1 are affected, and neither names Firefox ESR. The CVE record, updated November 10, now says the same flaw was fixed in **Thunderbird 160**, and [MFSA 2026-128](https://www.mozilla.org/en-US/security/advisories/mfsa2026-128/) lists it at impact high. The release notes for 159.0.1, first offered to Release channel users on November 3, list the advisory as a security fix and do not describe the bug. Bug 2079035 is not public. This is not the [eMudhra](emudhra.md) certificate distrust and not the [Edge](edge-pwn2own.md) Pwn2Own chain.

Mozilla's current Firefox security floors are **162** on the Release channel, **115.47** on ESR 115, and **153.9** on ESR 153. [MFSAs 2026-136][mfsa162], [2026-137][mfsa11547], and [2026-138][mfsa1539], all announced December 8 and rated impact high, fix their respective release lines. Firefox 162's [release notes][notes162] say it was first offered that day and link MFSA 2026-136 for the security fixes. The advisories cover high-, moderate-, and low-impact issues, including use-after-free bugs, sandbox escapes, privilege escalations, site-isolation issues, and same-origin-policy bypasses; the issue sets are not identical across the two ESR lines.

The corresponding Thunderbird floors are **162** and **153.9**. [MFSA 2026-140][mfsa-tb162] and [MFSA 2026-141][mfsa-tb1539], also announced December 8 and rated impact high, include shared platform issues and seven Thunderbird-specific moderate issues: a junk-filter crash, sender spoofing through a bare CR in headers, S/MIME name-constraint handling, a malformed-S/MIME denial of service, local-mbox `From ` escaping, unencrypted calendar-invitation replies, and calendar content injection. Mozilla says many of the shared flaws cannot be exploited through email because scripting is disabled while reading mail, but they may be risks in browser or browser-like contexts. Thunderbird 162 [release notes][notes-tb162] link its security fixes.

On 2026-11-10 Mozilla published [MFSA 2026-125][mfsa160], impact high, fixed in Firefox **160**. It lists 57 issues Mozilla rates high, including sandbox escapes, plus moderate and low issues. [CVE-2026-124903](https://www.cve.org/CVERecord?id=CVE-2026-124903) is one of the high ones: a sandbox escape from a use-after-free in IPC. [CVE-2026-124917](https://www.cve.org/CVERecord?id=CVE-2026-124917) is in the same advisory at impact **moderate**, a sandbox escape in the Gtk widget code. Secondary pages score both 9.6. Mozilla publishes no numeric score, and this guide uses Mozilla's rating. Firefox **159.0.1 does not contain these fixes.** [MFSA 2026-127][mfsa153] fixes both CVEs in Firefox ESR **153.7**. [MFSA 2026-126][mfsa115] fixes CVE-2026-124903 in Firefox ESR **115.45** and does not list CVE-2026-124917.

**CISA KEV:** Not listed (catalog 2026.11.27, checked 2026-11-27) for CVE-2026-120572, CVE-2026-124903, CVE-2026-124917, CVE-2026-135500, CVE-2026-136226, CVE-2026-136227, or CVE-2026-92027. Mozilla does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

**A September flaw got a public demonstration on November 26, and the current floors already contain the fix.** [CVE-2026-92027](https://www.cve.org/CVERecord?id=CVE-2026-92027): Mozilla rates it high, a use-after-free in DOM Streams, and the CNA record publishes no numeric score. [MFSA 2026-92](https://www.mozilla.org/en-US/security/advisories/mfsa2026-92/), announced September 15, 2026, fixes it in Firefox ESR **140.16**. The record also lists Firefox **156**, Firefox ESR **115.41** and **153.3**, and Thunderbird **156**, **140.16**, and **153.3** as unaffected. Calif showed on November 26 that Tor Browser **15.0.22** leaks the user's real IP address from one click, and says the chain stops at Tor Browser **15.0.23**, which the Tor Project released the same day as the Firefox fix. Firefox **161**, ESR **153.8**, and ESR **115.46** are already past this individual CVE; the current targets are later still. A Tor Browser that stopped at 15.0.22 is not.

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
| Public announcement and fix | 2026-11-03; time/TZ unknown | MFSA 2026-123. Firefox 159.0.1, first offered to Release channel users the same day. [MFSA][mfsa] [Release notes][notes] |
| CVE record | 2026-11-03 14:17:35 UTC | Mozilla CNA. No numeric score. Unaffected at 159.0.1. Updated 16:15:28 UTC the same day. [CVE][cve] |
| CISA-ADP score | 2026-11-03; time/TZ unknown | NVD shows CVSS 3.1 8.8 High from CISA-ADP. The CVE.org page does not print that score. [NVD][nvd] |
| **Firefox 160** | **2026-11-10; time/TZ unknown** | MFSA 2026-125, impact high. 57 issues Mozilla rates high, including CVE-2026-124903. CVE-2026-124917 is moderate in the same advisory. [MFSA 2026-125][mfsa160] |
| Firefox ESR | 2026-11-10; time/TZ unknown | ESR 153.7 (MFSA 2026-127) fixes both. ESR 115.45 (MFSA 2026-126) fixes CVE-2026-124903 only. |
| **Current Firefox and Thunderbird security releases** | **2026-12-08; time/TZ unknown** | Firefox 162 (MFSA 2026-136), ESR 115.47 (MFSA 2026-137), and ESR 153.9 (MFSA 2026-138), each impact high. Thunderbird 162 (MFSA 2026-140) and 153.9 (MFSA 2026-141) are also impact high. [Firefox 162 release notes][notes162] [Thunderbird 162 release notes][notes-tb162] |

## Detection

1. Read the running Firefox version. In the browser, Help, About Firefox, which also starts an update check. From a shell, `firefox --version` prints the version of the binary on `PATH`, which may not be the profile that is open.
2. Mozilla's record says 159.0.1 is unaffected for CVE-2026-120572 and does not name the first affected version. Treat a Release channel build below 159.0.1 as inside that advisory, and a build below **160** as inside MFSA 2026-125. A build that does not report a version is unknown, not safe.
3. A Firefox Release build below **162** is inside the December 8 Firefox 162 set (MFSA 2026-136); ESR 115 below **115.47** and ESR 153 below **153.9** are inside their respective December 8 sets (MFSAs 2026-137 and 2026-138). Those current floors do not change the narrower historical scope: ESR below **153.7** is inside MFSA 2026-127, while the 115 line below **115.45** is inside MFSA 2026-126; the October 27 ESR 153.6 advisories are a different set.
4. Thunderbird is not in the Firefox-only MFSA 2026-125. Its current floors are **162** and **153.9**: a build below either misses MFSA 2026-140 or MFSA 2026-141, respectively. Those advisories include the seven Thunderbird-specific moderate email, S/MIME, mbox, and calendar issues described above as well as shared platform issues. Mozilla says many flaws cannot be exploited through email because scripting is disabled while reading mail; the seven product-specific issue descriptions identify their mail-path scope. [MFSA 2026-128](https://www.mozilla.org/en-US/security/advisories/mfsa2026-128/), announced November 10, fixes the same high-rated issues in **Thunderbird 160**, plus Thunderbird-only flaws. [CVE-2026-126132](https://www.cve.org/CVERecord?id=CVE-2026-126132) is Thunderbird-only and high: forwarding a crafted link attachment on Linux or Windows can replace it with a local file. Thunderbird below **161** (or ESR below **153.8**) is inside the November 24 set. [MFSA 2026-134](https://www.mozilla.org/en-US/security/advisories/mfsa2026-134/) rates the advisory critical. [CVE-2026-136226](https://www.cve.org/CVERecord?id=CVE-2026-136226) is critical and Thunderbird-only: a second From header makes a signed OpenPGP message look as if someone else signed it. [CVE-2026-136227](https://www.cve.org/CVERecord?id=CVE-2026-136227) is high: opening a crafted message can inject IMAP commands and load a page with scripting on. [MFSA 2026-135](https://www.mozilla.org/en-US/security/advisories/mfsa2026-135/) fixes the same two in Thunderbird **153.8**.
5. Mozilla publishes no log signature. A quiet crash log does not show the page was not opened.

## Remediation

1. Update Firefox to **162 or later** on the Release channel, then relaunch; update ESR 115 to **115.47 or later** or ESR 153 to **153.9 or later**. MFSAs 2026-136 through 2026-138 are the December 8 current security sets. They supersede the operational targets without changing the older advisory floors: [MFSA 2026-131](https://www.mozilla.org/en-US/security/advisories/mfsa2026-131/) fixes Firefox **161**; [MFSA 2026-132](https://www.mozilla.org/en-US/security/advisories/mfsa2026-132/) fixes ESR **115.46**; and [MFSA 2026-133](https://www.mozilla.org/en-US/security/advisories/mfsa2026-133/) fixes ESR **153.8**. 160.0.1 does not contain that November 24 set, 160 fixes the November 10 set and leaves the November 17 flaws, and 159.0.1 fixes only CVE-2026-120572. Update Thunderbird to **162 or later**, or Thunderbird ESR to **153.9 or later**. MFSAs 2026-140 and 2026-141 include the December 8 Thunderbird-specific issues and the applicable shared-platform issues. Thunderbird 160 does not contain the November 24 set; Thunderbird 161 and ESR 153.8 remain the floors for MFSAs 2026-134 and 2026-135, which rate the advisories critical. CVE-2026-136226 and CVE-2026-136227 are in the mail path.
2. Mozilla publishes no workaround. Not opening untrusted pages is not a control the advisory states.
3. The update does not show whether a page already ran code.

## Verification

- Help, About Firefox reports **162 or later** on the Release channel, **153.9 or later** on ESR 153, or **115.47 or later** on ESR 115. Thunderbird reports **162 or later** or **153.9 or later** on its ESR line. A package-manager version and a separately installed binary can disagree; check the one that is running.

## Compromise response

Mozilla does not report exploitation, and the bug is not public. If a host shows code execution you cannot account for and Firefox was below 159.0.1, treat that as a lead, not as proof this CVE was used. Preserve the process list from a clean system, then update Firefox. The update does not remove a payload that already ran.

## Sources

- [MFSA 2026-123][mfsa] — announced 2026-11-03. Impact high. One issue, CVE-2026-120572, impact high. Fixed in Firefox 159.0.1.
- [MFSA 2026-130](https://www.mozilla.org/en-US/security/advisories/mfsa2026-130/) — announced 2026-11-17. Impact high. Fixed in Firefox 160.0.1 only. CVE-2026-130020, high, CanvasWebGL privilege escalation on Android. CVE-2026-130021, high, use-after-free in audio and video playback. No ESR or Thunderbird advisory that day.
- [Firefox 159.0.1 release notes][notes] — first offered to Release channel users on November 3, 2026. Lists the advisory as a security fix and does not describe the bug.
- [CVE-2026-120572][cve] — Mozilla CNA, published 2026-11-03 14:17:35 UTC. No CVSS in the CNA container. Unaffected at 159.0.1. No affected range below that.
- [NVD][nvd] — CISA-ADP CVSS 3.1 8.8 High, CWE-119. Published 2026-11-03.
- [MFSA 2026-125][mfsa160] — announced 2026-11-10. Impact high. Fixed in Firefox 160. CVE-2026-124903 is high. CVE-2026-124917 is moderate.
- [MFSA 2026-127][mfsa153] — announced 2026-11-10. Fixed in Firefox ESR 153.7. Both CVEs.
- [MFSA 2026-126][mfsa115] — announced 2026-11-10. Fixed in Firefox ESR 115.45. CVE-2026-124903 only.
- [MFSA 2026-136][mfsa162] — announced 2026-12-08. Impact high. Fixed in Firefox 162.
- [MFSA 2026-137][mfsa11547] — announced 2026-12-08. Impact high. Fixed in Firefox ESR 115.47.
- [MFSA 2026-138][mfsa1539] — announced 2026-12-08. Impact high. Fixed in Firefox ESR 153.9.
- [MFSA 2026-140][mfsa-tb162] — announced 2026-12-08. Impact high. Fixed in Thunderbird 162; includes shared-platform issues and seven Thunderbird-specific moderate issues.
- [MFSA 2026-141][mfsa-tb1539] — announced 2026-12-08. Impact high. Fixed in Thunderbird 153.9; includes shared-platform issues and seven Thunderbird-specific moderate issues.
- [Firefox 162 release notes][notes162] — first offered to Release channel users on December 8, 2026; links MFSA 2026-136 for security fixes.
- [Thunderbird 162 release notes][notes-tb162] — released December 8, 2026; links Thunderbird 162 security fixes.
- [MFSA 2026-92](https://www.mozilla.org/en-US/security/advisories/mfsa2026-92/) — announced September 15, 2026. Impact high. CVE-2026-92027, use-after-free in DOM Streams, impact high. Fixed in Firefox ESR 140.16.
- [CVE-2026-92027](https://www.cve.org/CVERecord?id=CVE-2026-92027) — Mozilla CNA, published 2026-09-15. No numeric score. Unaffected at Firefox 156, ESR 115.41, 140.16, and 153.3, and Thunderbird 156, 140.16, and 153.3.
- [Tor Browser 15.0.23](https://blog.torproject.org/new-release-tor-browser-15023/) — September 15, 2026. Rebases on Firefox ESR 140.16.0 and backports the Firefox 156 fixes.
- [CISA KEV JSON feed][kev] — not listed (catalog 2026.11.27, checked 2026-11-27).

[mfsa]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-123/
[mfsa160]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-125/
[mfsa153]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-127/
[mfsa115]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-126/
[mfsa162]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-136/
[mfsa11547]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-137/
[mfsa1539]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-138/
[mfsa-tb162]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-140/
[mfsa-tb1539]: https://www.mozilla.org/en-US/security/advisories/mfsa2026-141/
[notes]: https://www.firefox.com/firefox/159.0.1/releasenotes/
[notes162]: https://www.firefox.com/firefox/162.0/releasenotes/
[notes-tb162]: https://www.thunderbird.net/en-US/thunderbird/162.0/releasenotes/
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-120572
[nvd]: https://nvd.nist.gov/vuln/detail/CVE-2026-120572
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
