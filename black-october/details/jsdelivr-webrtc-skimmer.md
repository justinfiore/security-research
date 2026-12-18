# jsDelivr: WebRTC skimmer loaders published from GitHub accounts

**Last updated:** 2026-12-18 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Reflectiz verified malicious WebRTC **loaders on eight websites**. The loaders were served through the genuine `cdn.jsdelivr.net` CDN from attacker-controlled files published by five personal GitHub accounts, while impersonating Vue, jQuery, or Bootstrap. They exposed a `ChatSDK` global, waited for a payment-form field, opened a WebRTC data channel to a configured peer on UDP port 40000, and could pass received text to `eval`. The fake Vue file found on six regional sites was 12,099 bytes and contained Vue's license header but no Vue code. This is a web-supply-chain incident, not a CVE-assigned vulnerability or a confirmed compromise of jsDelivr, GitHub, or an official library package. [Reflectiz][reflectiz]

Reflectiz confirmed the loader on live sites, but did not connect to the remote servers, retrieve the second stage, or assess checkout. **There is no confirmed card theft.** The potential impact is serious because a remote second stage could read payment data accessible to the page, but the reported jsDelivr request counts cannot determine how many shoppers were exposed. Reflectiz says its five GitHub accounts and nine configured server IPs do not overlap the November PaperCut report's indicators, and that a common operator has not been established. [Reflectiz][reflectiz]

On December 17, Guardio VP of Research and Innovation Yuval Barkan told *The Hacker News* that Guardio had found the same loader on additional payment pages, served from two GitHub accounts still online; he said three loader files were being served on two live payment portals, including one card-entry page. This is a direct researcher statement reported by a news outlet, not a public Guardio technical report, and it does not identify the accounts or portals or establish that they overlap Reflectiz's five removed accounts. Reflectiz's public report separately says it had not verified a new deployment after those removals. Treat the claimed continued activity and common-operator attribution as Guardio's assessment, not as confirmed cross-researcher attribution. [Guardio statement reported by *The Hacker News*][guardio-thn] [Reflectiz][reflectiz]

This is separate from the [Lowe's first-party CDN checkout incident](lowes-checkout-skimmer.md): that guide documents a modified `www.lowescdn.com` asset and a researcher's test-card transmission. This incident concerns look-alike library files published from personal GitHub accounts and delivered through jsDelivr; it does not establish that Lowe's, jsDelivr, GitHub, or an official library was compromised. [Lowe's guide][lowes]

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Reflectiz verified malicious loaders on live sites, but says whether anyone stole card data is unknown. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Historical page and script evidence](#historical-page-and-script-evidence)
  - [Behavioral indicators](#behavioral-indicators)
  - [Evidence limits](#evidence-limits)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Fake jQuery variant appears | 2026-11-30; time/TZ unknown | Reflectiz's timeline identifies this as one of the related variants. [Reflectiz][reflectiz] |
| Fake Vue repository's only commit | 2026-12-15 03:44 UTC | The fake Vue file was later found on six regional sites. [Reflectiz][reflectiz] |
| Reflectiz captures loader on first site | 2026-12-15 16:06 UTC | The assessment captured the script a little over 12 hours after the commit. [Reflectiz][reflectiz] |
| Notifications and GitHub account removals | 2026-12-16; time/TZ unknown | Reflectiz notified affected organizations, GitHub, and jsDelivr. GitHub removed all five identified accounts; Reflectiz says jsDelivr had not taken down the malicious files. [Reflectiz][reflectiz] |
| Cleanup recheck | After 2026-12-16; exact time unknown | Reflectiz rechecked all six regional sites and found the injected code gone from their public pages. It had not verified a new deployment since GitHub removed the accounts. This is not a clean bill for the seventh/eighth sites, browser caches, or unknown variants. [Reflectiz][reflectiz] |
| Guardio continued-activity statement | 2026-12-17; time/TZ unknown | Guardio's Yuval Barkan told *The Hacker News* that three loader files were still served from two online GitHub accounts and appeared on two live payment portals. The statement does not name the accounts or portals or tie them to Reflectiz's five removed accounts. [Guardio statement reported by *The Hacker News*][guardio-thn] |
| **Public report** | **2026-12 (exact publication day not established)** | Reflectiz published its findings on eight websites, 11 variants, five accounts, and nine distinct configured WebRTC peer IP addresses. [Reflectiz][reflectiz] |
| **Last updated** | **2026-12-18 (America/New_York)** | Added a carefully bounded report of Guardio's claimed continued loader activity; it is not evidence that Reflectiz's removed accounts returned. |

## Detection

Do not load a suspected script in a production browser or connect to the identified peers to test it. Begin with retained page captures, content-management/deployment history, CDN/script inventories, and browser telemetry. Reflectiz found the initial HTML change in a footer on a homepage, so a review limited to checkout can miss the injection. [Reflectiz][reflectiz]

### Historical page and script evidence

1. Search current and retained HTML, shared templates, CMS changes, and archived pages for an unexpected image `onload` handler that loads JavaScript, and for unfamiliar script tags in the document head. On six sites, different footer images loaded the same fake Vue file without a visitor click. [Reflectiz][reflectiz]
2. Inventory every external script by the complete URL, repository owner, exact revision, and intended library. Investigate an unfamiliar `cdn.jsdelivr[.]net/gh/` path that names an unrecognized GitHub account and the mutable `@main` branch, especially when its repository or filename resembles a library release. The genuine CDN domain alone is not an indicator of safety. [Reflectiz][reflectiz]
3. Compare retained copies of the fake Vue file with SHA-256 `c96423e1cf2b1296e27ee61685f16154839366bdbf9b973cb090892b314633d2`. This hash was identified on six sites; **other variants have different hashes**, so a non-match does not clear another suspicious file. [Reflectiz][reflectiz]
4. Review authorized-source and deployment audit trails for the shared content that inserted the element or script. Preserve the original markup, script, URL, response headers, source-map/build records, and timestamps before removing or overwriting them.

### Behavioral indicators

In retained JavaScript, endpoint telemetry, or browser instrumentation, look for the **combination** of these indicators:

- A `ChatSDK` global; a selector for a payment field (the fake Vue sample watched `#tCvv`); or code that triggers a connection merely when that field appears.
- `RTCPeerConnection` configured to use UDP port **40000** and WebRTC message handling that supplies received text to `eval`.
- A library-looking jsDelivr file from an unrecognized GitHub owner/@`main` path that does not contain the library it claims to be.

Reflectiz found nine distinct configured peer IP addresses across 11 files but does not publish them in the report. Do not treat a CDN hostname, a WebRTC connection, `ChatSDK`, or port 40000 in isolation as confirmation: the researcher specifies that a CDN hostname or WebRTC connection alone is inconclusive. [Reflectiz][reflectiz]

### Evidence limits

Reflectiz did not retrieve the WebRTC-delivered second stage or inspect checkout, so the loaders establish capability—not confirmed collection or exfiltration of card data. The reported 240,383 jsDelivr requests over 30 days across nine files include repeat visits, automation, and pages that might never reach checkout; the two fake Vue files had unavailable counts. Those figures do not prove shopper exposure or card theft. [Reflectiz][reflectiz]

GitHub's removal of the five identified accounts does not remove files already cached or prove other accounts/variants are absent. Reflectiz says jsDelivr had not taken down the malicious files when it reported. In a December 17 statement reported by *The Hacker News*, Guardio's Yuval Barkan said three loader files from two other online GitHub accounts remained live on two payment portals; the public report names neither the accounts nor portals and does not link them to Reflectiz's five accounts. Conversely, Reflectiz's later clean public-page check covers the six regional sites only. Absence of the listed hash or an observed WebRTC session in incomplete logs is unknown, not evidence that no malicious script was delivered. [Guardio statement reported by *The Hacker News*][guardio-thn] [Reflectiz][reflectiz]

## Remediation

1. Preserve the evidence listed above, then remove unauthorized event handlers and script references from all shared templates and pages. Redeploy a reviewed, known-good build rather than editing only the rendered page.
2. Replace mutable or unrecognized third-party script URLs with an approved owner, exact reviewed version, and an integrity-controlled deployment process. Do not assume that a familiar filename, a GitHub-hosted source, or `cdn.jsdelivr.net` identifies an official package. Review the owner and exact file behind every approved CDN URL. [Reflectiz][reflectiz]
3. Identify and review the CMS, repository, deployment, and template-authoring access that could have introduced the reference. Rotate or revoke access only where the investigation identifies exposure or an unauthorized change; the source does not establish an initial access path or a compromise of any CDN/provider.
4. Enforce and test a Content Security Policy that blocks inline event handlers and string evaluation, and tightly authorizes script sources. This addresses the reported `onload` and `eval` mechanisms, but CSP changes must be tested in report-only/controlled rollout before enforcement so legitimate payment flows are not broken. [Reflectiz][reflectiz]
5. Reassess payment pages separately from the homepage/template cleanup. If an indicator is found, preserve the evidence, notify the payment processor or acquirer through established incident procedures, and establish the possible exposure window; do not claim cards were stolen from the loader evidence alone.

## Verification

- Re-inventory production and retained templates across the whole site, including homepages, footers, and checkout, and confirm no unauthorized image `onload` handler or unapproved jsDelivr/GitHub source remains.
- Confirm every approved external library resolves to the reviewed owner and immutable release/file, not an unrecognized owner or `@main`; compare the delivered bytes with the organization’s approved artifact record.
- Validate ordinary payment-page functions with authorized, non-sensitive test controls after the cleanup. Do not trigger suspicious code, connect to a WebRTC peer, or submit real payment data as a verification test.
- Review CSP reports and browser/network telemetry for the identified behavior after deployment. A clean current page, successful test transaction, or lack of one indicator does not establish that historic visitors did not receive a cached or different variant.

## Compromise response

If a script, historical capture, or telemetry matches the evidence, preserve it and retain relevant CMS, source-control, CI/CD, CDN, web, CSP, browser, and payment-provider records before their retention windows expire. Scope the affected shared template, the time it was published, all pages that inherited it, and the accounts and workflows that could change it.

Coordinate potential payment-card exposure assessment, customer communications, and monitoring with the payment processor/acquirer, legal/privacy teams, and applicable incident-response process. The reported loader can support payment-form collection, but **no card theft is confirmed**; do not represent a potential exposure window, jsDelivr request count, or malicious-loader match as a count of affected shoppers. Hunt for related unauthorized JavaScript across properties, while keeping the proven scope distinct from the Lowe's first-party-CDN incident and from unverified variants.

## Sources

- [Reflectiz, “WebRTC Skimmer: How GitHub Repos and jsDelivr Served Malicious Code to E-Commerce Sites”][reflectiz] — primary researcher source for the eight-site finding, loader behavior, fake-library/source evidence, hash, variants, GitHub removals, jsDelivr status, cleanup recheck, and stated limits.
- [*The Hacker News*, “Hackers Abuse jsDelivr and Lowe's CDNs to Deploy WebRTC Payment Card Skimmers”][guardio-thn] — secondary publication of a direct December 17 statement from Guardio VP of Research and Innovation Yuval Barkan about three then-live loader files, two online GitHub accounts, and two live payment portals. Guardio has not published those additional account or portal details in its technical report.
- [Lowe's checkout-skimmer guide][lowes] — related existing guide used only to distinguish the separate first-party-CDN incident; it is not evidence for the Reflectiz findings.

[reflectiz]: https://www.reflectiz.com/blog/webrtc-skimmer-github-jsdelivr/
[guardio-thn]: https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html
[lowes]: lowes-checkout-skimmer.md
