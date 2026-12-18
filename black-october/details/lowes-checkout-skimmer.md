# Lowe's: checkout JavaScript card skimmer on the first-party CDN

**Last updated:** 2026-12-18 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-12-16, Report URI published independently collected evidence that an unauthorized change to a JavaScript file on Lowe's CDN loaded a payment-card skimmer on `lowes.com`. Its researchers observed the script send a test card's data from Lowe's live checkout. On December 17, InfoHawk reported a second altered Lowe's CDN file, `load-chat-invite.min.js`, which it saw load the same `topadi[.]com` checkout loader and which it says was used on checkout pages. The observed compromise is a **web supply-chain incident**, not a vulnerability with a CVE or CVSS score. Lowe's has not published an incident notice in the sources reviewed here; do not treat either researcher's observed window as a complete victim list or a statement about the initial access path. [InfoHawk][infohawk]

The observed payload captured payment-card number, expiration date and CVV, plus name, address, telephone number and email address, then sent the encrypted result through a WebRTC data channel. The researcher observed the changed CDN file from 2026-12-15 09:53:27 UTC until it was restored at 19:29:34 UTC. Some edge caches remained affected until 2026-12-16 01:25 UTC; the researcher saw clean responses from 01:48 UTC. A browser that cached the file can retain it longer. The attacker’s loader stopped returning the Lowe's-specific payload by 10:29 UTC on December 16. [Report URI][report-uri]

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Report URI demonstrated the skimmer with a test card; the number of real customers whose data was captured is unknown. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Evidence |
|---|---|---|
| Clean CDN copy observed | 2026-12-07; time unknown | `react@18.3.1.js` clean copy in Report URI's comparison. [Report URI][report-uri] |
| Attacker loader registered | 2026-12-07 04:23 UTC | `topadi.com` registration, according to the researcher's timeline. [Report URI][report-uri] |
| Second CDN file last seen clean | 2026-12-12 02:25 UTC | InfoHawk last saw `load-chat-invite.min.js` clean; it says an earlier altered copy cannot be ruled out. [InfoHawk][infohawk] |
| Second CDN file altered | 2026-12-14 07:43 UTC | InfoHawk says the altered `load-chat-invite.min.js` was uploaded then and loaded the same checkout loader. It observed the file from the home page at 15:03 UTC that day. [InfoHawk][infohawk] |
| CDN file modified | 2026-12-15 09:53:27 UTC | `Last-Modified` value on Lowe's CDN file. [Report URI][report-uri] |
| Second CDN file last observed altered | 2026-12-15 08:45 UTC | InfoHawk saw the altered `load-chat-invite.min.js` on the home page; it says a reload 13 seconds later received the new clean build. [InfoHawk][infohawk] |
| InfoHawk first notice to Lowe's | 2026-12-15 10:15 UTC | Reported `load-chat-invite.min.js`, according to InfoHawk. [InfoHawk][infohawk] |
| InfoHawk follow-up to Lowe's | 2026-12-15 11:22 UTC | Reported `react@18.3.1.js` and the checkout connection, according to InfoHawk. [InfoHawk][infohawk] |
| Researcher notified Lowe's and Akamai | 2026-12-15 18:46 UTC | Report URI's disclosure timeline. [Report URI][report-uri] |
| Test checkout confirms sending | 2026-12-15 19:14 UTC | Researcher observed its test card data sent when the order button was used. [Report URI][report-uri] |
| Clean file restored | 2026-12-15 19:29:34 UTC | File matched the December 7 copy byte-for-byte. [Report URI][report-uri] |
| Last affected CDN-edge observation | 2026-12-16 01:25 UTC | Some edge responses still served the altered file; every subsequent check from 01:48 UTC was clean. [Report URI][report-uri] |
| **Public report** | **2026-12-16; time unknown** | Report URI published its forensic account and indicators. [Report URI][report-uri] |

## Detection

### Customers

Treat a purchase as potentially in scope if card data was entered at `lowes.com` during either researcher-observed asset window. For `react@18.3.1.js`, that is 2026-12-15 09:53 UTC through the early UTC hours of December 16. For `load-chat-invite.min.js`, InfoHawk says the altered file was uploaded on December 14 at 07:43 UTC, may have been altered any time after its last clean observation on December 12 at 02:25 UTC, and the page changed to a clean build between 06:04 and 08:45 UTC on December 15. It also says the altered object remained at its old URL until December 16 06:54 UTC while page references changed, and says the window may therefore run to that time. This is not a precise per-visitor exposure window. The observed periods are not proof that every visitor was served a modified file, and a cached browser response can extend them. A declined order is not a clearance: Report URI observed its `react@18.3.1.js`-delivered skimmer collect fields before payment authorization. [Report URI][report-uri] [InfoHawk][infohawk]

Review card-account alerts and issuer statements for unfamiliar activity. Be suspicious of unsolicited Lowe's, delivery, refund, or bank messages that cite real contact or order details. This identifies possible follow-on fraud; it cannot determine whether the skimmer captured a particular checkout.

### Site operators and incident responders

Preserve CDN, deployment, web-server, browser-integrity-monitoring, CSP-report and payment-page telemetry before changing retention. Search historical static-file copies and page data for the following Report URI indicators:

- The tampered file `https://www.lowescdn.com/mfe/frw_comm_deps/latest/react@18.3.1.js`, SHA-256 `71f3f0c3e7648675194fefa1f02818e4568cbdca6d7542138a7c8174b1a0bbbf`; the reported clean SHA-256 is `e51ff17f8f924c283d2c95280f9213c76f738ed131d30649a7d1a073a0e38d48`.
- `load-chat-invite.min.js`, which InfoHawk reports was also altered on Lowe's CDN to load `topadi[.]com`; its report does not publish a full path or hash, so do not infer either from the React asset. [InfoHawk][infohawk]
- `topadi[.]com`, `bigbullmarketing[.]com`, `liveghotbfg[.]top`, `libgyjka[.]top`, `mhVendorsSearchInit`, `window.quickfetch`, `window.KghRtc`, `window.__azCardMonitor`, and `form-encrypted-sent`.
- The loader hash `cf72cd591d8985588e4657aea80655a356fa4d9f09ffbe14db951fa1164bb354` and delivered-skimmer hash `df3b83beb00c798b5015a2518327c7b2d56da3b06bb2c14808897b50a44e1aef`.
- A WebRTC data channel named `json` or `iceTransportPolicy: "relay"` on a checkout page. `chrome://webrtc-internals` can show browser-local WebRTC state, but only while it remains available.

Do not block `turn.cloudflare.com` only because it is named in this research: Report URI identifies it as shared legitimate TURN infrastructure. A lack of these indicators is not proof no checkout data was exposed: WebRTC delivery and browser/CDN caching reduce visibility, and this indicator set is specific to the observed campaign. [Report URI][report-uri]

## Remediation

1. **Customers should contact the issuer using the number on the card or an established banking channel** if they entered card data in the observed window. Ask whether card replacement is appropriate, enable transaction alerts, and promptly report unrecognized transactions. Do not give card data, one-time codes, or wallet credentials to an inbound caller.
2. **For a currently affected payment page, preserve evidence, remove the malicious change, purge every CDN edge, and change the URL loaded by pages.** Reverting the file alone is insufficient when `Cache-Control` lets browsers reuse it for a year. [Report URI][report-uri]
3. Rotate and investigate the CDN/deployment credentials and systems that could have changed the first-party asset. The research does not establish how the file was changed, so do not assume a single credential or pipeline stage was the whole entry point.
4. Review all payment-page scripts, including first-party static assets, against known-good build output; alert on unexpected content hash, script host, WebRTC connection, or redaction/monitoring-control change. Use a restrictive, reported `script-src` and `connect-src`; remove `'unsafe-eval'` where compatible. Add SRI plus `crossorigin="anonymous"` to static versioned scripts where the page and asset-hosting architecture support it. Test CSP/SRI changes before enforcement so checkout is not silently broken.

## Verification

- Fetch the replacement URL through representative CDN regions and verify its expected content hash; inspect the page HTML to confirm it no longer references the old immutable URL.
- Check that the CDN purge completed and that browser clients are directed to the versioned replacement. A clean origin does not prove cached browsers stopped using the old URL.
- Confirm payment pages neither load the listed loader/control domains nor create unexpected checkout WebRTC sessions. This is an integrity and telemetry check, not proof that no historic card data was captured.
- Confirm issuer-side replacement or monitoring actions through the issuer; a successful Lowe's login or a corrected order does not establish that a prior card number was not captured.

## Compromise response

- Preserve the original asset, hashes, HTTP headers, CDN logs, checkout/browser telemetry, deployment audit records, payment-processor notifications, and the researcher timeline. Scope access to build, CDN, DNS, and static-asset publication paths.
- Work with the acquirer, payment processor, counsel, and applicable breach-notification authorities to determine required customer communication and card-account response. The public research does not establish a victim count, card-account count, or a full infrastructure scope.
- Hunt for the attacker indicators and other unauthorized JavaScript changes across all web properties. Report URI says it linked this actor to more than 80 loader domains and other delivery paths; the Lowe's list alone must not be treated as exhaustive.

## Sources

- [Report URI, “Magecart Hits the Fortune 100: Lowe's Infected With a Payment Card Skimmer”][report-uri] — primary researcher evidence: affected React asset, timestamps, live test checkout, payload behavior, caching caveat, remediation guidance, and indicators.
- [InfoHawk, “Update: Card-skimming code also found on Lowe’s, Spectrum, and VEVOR”][infohawk] — primary researcher report for the second Lowe's CDN file, its observations, uncertainty bounds, and notification times. No Lowe's public incident notice was located during this review.

[report-uri]: https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/
[infohawk]: https://www.infohawk.com/news/2026-12-17-update-skimmers
