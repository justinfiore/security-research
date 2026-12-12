# Optimizely: a flaw in Experimentation served malware to customer sites

**Last updated:** 2026-11-25 (America/New_York)

[Main Optimizely summary](../black-october-2026.md#optimizely-a-flaw-in-experimentation-served-malware-to-customer-sites) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Optimizely Web Experimentation is a script that customer sites load from Optimizely's CDN. On November 16 an attacker used a flaw in a legacy free-trial sign-up flow to impersonate customer users and add JavaScript to some customer projects, and the sites then served it to visitors. **Only Web Experimentation was affected:** Feature Experimentation, its SDKs, and legacy Full Stack were not affected.

**MITRE rates [CVE-2026-132224](https://www.cve.org/CVERecord?id=CVE-2026-132224) CVSS 4.0 7.1 High.** The vector is `CVSS:4.0/AV:N/AC:H/AT:N/PR:L/UI:N/VC:N/VI:H/VA:N/SC:H/SI:H/SA:N`. The record, published 2026-11-18, says Web Experimentation before 2026-11-17 mishandles the account signup flow, and that attacker-controlled code ends up in the Project JavaScript of some `cdn.optimizely.com` assets. Scott Helme of Report URI counted 188 infected scripts across 178 organizations, including Zoom, the BBC, CNN, Salesforce, and GitLab. The script replaced cryptocurrency wallet addresses, captured card numbers, and on iPhones and iPads loaded the Coruna and DarkSword exploit kits. Optimizely's November 25 report says it ended every attacker session at 16:52 UTC on November 16, with no malicious writes since, and removed malicious code from every affected project by 22:24 UTC.

**CISA KEV:** Listed — [CVE-2026-132224](https://www.cve.org/CVERecord?id=CVE-2026-132224) added 2026-11-24, federal due date 2026-11-27. Ransomware use Unknown. Forensic triage is required. Catalog 2026.11.24, released 2026-11-24T17:47:46.199Z. CISA's required action is the vendor's mitigation for a cloud service, or to stop using the product if that mitigation is not available. The listing date is not when the scripts were served. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Early malicious code in a production project | 2026-11-16 03:54 UTC | Optimizely says early test code was placed in a small number of projects at 01:20 UTC; one was in production at 03:54 UTC. [Nov. 25 report][report] |
| Main attack begins | 2026-11-16 07:51 UTC | Optimizely. [Nov. 25 report][report] |
| Optimizely detects the attack | 2026-11-16 13:34 UTC | A customer reported a malicious script. [Nov. 25 report][report] |
| Card-skimming version appears | 2026-11-16 13:43 UTC | Optimizely. [Nov. 25 report][report] |
| Last malicious write | 2026-11-16 16:52 UTC | Optimizely ended every attacker session; it says no malicious code has been written to a customer project since. [Nov. 25 report][report] |
| All affected projects cleaned | 2026-11-16 22:24 UTC | Optimizely says each affected project was cleaned by this time at the latest. [Nov. 25 report][report] |
| **Optimizely statement** | **2026-11-17 01:02 UTC** | Status page: vulnerability fixed, code removed, accounts secured. [Status][status] |
| Optimizely update | 2026-11-18 14:49 UTC | The flaw was in the Web Experimentation account signup flow. Optimizely says it was detected and closed within three hours, that fewer than 5% of customers were affected, and that it contacted every Web Experimentation customer. [Status][status] |
| CVE record | 2026-11-18 | MITRE published CVE-2026-132224. CVSS 4.0 7.1 High. Affected before 2026-11-17. [CVE](https://www.cve.org/CVERecord?id=CVE-2026-132224) |
| **CISA KEV** | **2026-11-24; catalog released 17:47:46 UTC** | Added. Federal due date 2026-11-27. Ransomware use Unknown. Forensic triage required. [KEV][kev] |
| Optimizely detailed report | 2026-11-25 | Confirms cleanup, current-snippet status, and customer guidance. [Nov. 25 report][report] |
| **Last updated** | **2026-11-25 (America/New_York)** | Optimizely's detailed incident report. |

## Detection

1. A site that loads a script from `cdn.optimizely.com` uses the product. The snippet name is a number, such as `cdn.optimizely.com/js/6395285578973184.js`.
2. Optimizely's confirmed attacker domains are `1688360[.]cc` (including `track.js` and captured-data collection), `webshell[.]lol` (early testing), and `5vobauua3ojpklx[.]icu` (the iPhone/iPad second stage). Helme's copies loaded `https://1688360[.]cc/track.js`, sometimes after a Base64 decode, and one variant carried the payload inline. A saved copy of the page from November 16 that contains `1688360` or `track.js` loaded the kit.
3. Optimizely says it contacted every affected customer. It retained project history, so customers can check for changes in the attack window; no changes in the window means the project was not affected. A page with an obsolete snippet from `cdn.optimizely.com` or `cdn-pci.optimizely.com` could also have served the code; send its project ID to Optimizely for confirmation.

## Remediation

1. There is no customer-side patch. Optimizely says it permanently disabled the flawed sign-up path, removed the legacy impersonation feature, ended the attacker sessions, and restored affected projects to their last clean version.
2. Optimizely confirms that all current snippets are clean. Customers do **not** need a new snippet or to reset passwords or API tokens.
3. If Optimizely contacted you, follow that notice and use its project-history and exposure-time information for your investigation.
4. A visitor who entered a card number directly into a page form or copied or entered a wallet address on an affected site while the code was live should check the statement and the transaction. The reported script could not access cards entered in payment-provider iFrames or cookies marked `HttpOnly`.

## Verification

- Optimizely confirms that all current snippets are clean. A clean live snippet does not establish what the same URL served during that project's exposure window on November 16.
- Do not request the malicious host to confirm the payload.

## Compromise response

Helme reports verified cryptocurrency transactions to the attacker's wallets on November 16: 0.08298 BTC to `19g9rZcPeiz8rUvyWpTRyXXhPnjsWrc3kW`, 17.02 LTC to `ltc1q3wp7g6ds0ggg6fl6kncpa4sepn0q3qfacgred5`, and 662.9 USDT plus 184 TRX to `THvs6p56XkUiMkJeSc51cAP64u2RsTYqxa`. BleepingComputer also lists 0.074 ETH to `0xC4026b06D82b0F0B363eda0642D61CfbDc17884e`.

A site that served the script should assess card data entered directly into its page forms and follow its own breach process. Payment-provider iFrame card fields and `HttpOnly` cookies were out of the script's reach, according to Optimizely. Removing the script does not undo a transaction or card data that already left a browser.

## Sources

- [Optimizely, Web Experimentation security incident update][report] — November 25. Authoritative timeline, scope, remediation, confirmed current-snippet status, confirmed attacker domains, and browser-data limits.
- [Optimizely status, Web Experimentation Security Incident][status] — posted 2026-11-17 01:02 UTC. Vulnerability fixed, injected code removed, accounts secured. Affects Web Experimentation snippet delivery.
- [Report URI, Scott Helme][helme] — November 16. 188 scripts, 178 organizations. Payload behavior and the wallet addresses.
- [BleepingComputer][bc] — Lawrence Abrams, November 16, 09:12 PM. Confirms the script on Zoom, CNN, BBC, Salesforce, GitLab, and others, and lists the wallet totals.
- [CVE-2026-132224](https://www.cve.org/CVERecord?id=CVE-2026-132224) — MITRE, published 2026-11-18. CVSS 4.0 7.1 High. Web Experimentation before 2026-11-17. The record links Optimizely's incident report and the status page.
- [CISA KEV JSON][kev] — catalog 2026.11.24, released 2026-11-24T17:47:46.199Z, checked 2026-11-24. CVE-2026-132224 added 2026-11-24, due 2026-11-27. Ransomware use Unknown. Forensic triage Yes.

[report]: https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update
[status]: https://status.optimizely.com/incidents/ftw0fh9wx43z
[helme]: https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/
[bc]: https://www.bleepingcomputer.com/news/security/optimizely-supply-chain-attack-infects-major-brands-sites-with-malware/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
