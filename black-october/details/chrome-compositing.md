# Google Chrome Compositing: a compromised GPU process can escape its sandbox

**Last updated:** 2026-12-17 (America/New_York)

[Main guide](../black-october-2026.md) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2024-3157](https://www.cve.org/CVERecord?id=CVE-2024-3157)** is an out-of-bounds memory access (CWE-787) in Chrome's **Compositing** code. Chrome's CNA record says that, before **123.0.6312.122**, an attacker who has already compromised the GPU process can potentially escape the sandbox through specific UI gestures. This is a sandbox-escape stage, not a statement that visiting an ordinary page alone compromises a fully patched browser.

Google rates the flaw **High** in its release post. **NVD rates it CVSS 3.1 9.6 Critical**, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:H`. NVD's score does not replace Google's High severity. Google shipped the fix in Chrome **123.0.6312.122/.123** for Windows, **123.0.6312.122/.123/.124** for macOS, and **123.0.6312.122** for Linux.

**CISA KEV:** Listed — added 2026-12-16, federal due date 2026-12-30. Ransomware use is Unknown. The catalog identifies Chromium as the affected component and requires agencies to follow the linked BOD 26-04 mitigation and forensics-triage guidance. The due date applies to U.S. federal civilian agencies and is an urgency signal for other organizations. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Researcher report | 2024-03-26; time/TZ unknown | Google credits DarkNavy in the release post. [Google release][google] |
| **Chrome stable update** | **2024-04-10; time/TZ unknown** | Google announced the fixed Windows, macOS, and Linux builds. [Google release][google] |
| CVE record published | 2024-04-10 18:41:38 UTC | Chrome CNA record. [CVE record][cve] |
| **CISA KEV** | **2026-12-16; time/TZ unknown** | Added with a federal due date of 2026-12-30. [KEV][kev] |
| **Last updated** | **2026-12-17 (America/New_York)** | New guide after the KEV addition. |

## Detection

1. Use managed-browser inventory or **About Google Chrome** to collect each desktop browser's full version and channel. Chrome versions below the platform's documented fixed build are exposed to this CVE.
2. The Google release establishes fixes for Chrome desktop. CISA lists Chromium because other products can consume the open-source component; do not assume a Chromium-based browser is fixed solely because its major version is 123. Obtain that vendor's Chromium-security update status.
3. The CNA description requires a GPU-process compromise and specific UI gestures. It does not identify a URL, a log signature, extension, or indicator that confirms exploitation. A current browser version does not prove that an earlier browser session was not compromised.

## Remediation

1. Update Google Chrome through its supported channel and relaunch it. At minimum, install **123.0.6312.122/.123** on Windows, **123.0.6312.122/.123/.124** on macOS, or **123.0.6312.122** on Linux; install the newest available Chrome build rather than holding at the historical floor.
2. Ensure enterprise browser auto-updates remain enabled. An installed update that waits for relaunch leaves the old browser process running.
3. Update other Chromium-based browsers through their own vendor channels. The Chrome release does not establish fixed builds for Edge, Brave, Electron applications, or other consumers.

## Verification

- Relaunch Chrome and confirm the full version in **About Google Chrome** or managed inventory is at or above the platform's fixed build.
- Confirm the browser's update mechanism reports no pending relaunch.
- Do not load a proof-of-concept page or attempt UI gestures to test sandbox escape.

## Compromise response

CISA's KEV listing establishes reliable evidence of exploitation, but neither the catalog, the Chrome release post, nor the CNA record identifies a campaign, URL, or IOC. If browser compromise is suspected, preserve browser and endpoint telemetry, isolate the endpoint as appropriate, review extensions and managed policies for unauthorized changes, and rotate browser-held credentials from a known-clean device. Updating Chrome ends this documented path but does not remove an extension, malware, or stolen session token that may already be present.

## Sources

- [Google Chrome Stable Channel Update for Desktop, 2024-04-10][google] — fixed desktop builds; Google severity High; CVE-2024-3157 is an out-of-bounds write in Compositing, reported by DarkNavy on 2024-03-26.
- [CVE-2024-3157][cve] — Chrome CNA record, published 2024-04-10. It describes the GPU-process precondition, specific UI gestures, potential sandbox escape, and the affected range before 123.0.6312.122.
- [NVD record][nvd] — NVD CVSS 3.1 9.6 Critical.
- [CISA KEV JSON feed][kev] — catalog 2026.12.16, released 2026-12-16T20:17:57.528Z, checked 2026-12-17. Listed 2026-12-16; federal due date 2026-12-30; ransomware use Unknown.

[google]: https://chromereleases.googleblog.com/2024/04/stable-channel-update-for-desktop_10.html
[cve]: https://www.cve.org/CVERecord?id=CVE-2024-3157
[nvd]: https://nvd.nist.gov/vuln/detail/CVE-2024-3157
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
