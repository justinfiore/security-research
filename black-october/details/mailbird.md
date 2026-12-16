# Mailbird Next for Windows: tampered 4.38.2 packages delivered malware

**Last updated:** 2026-12-16 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Mailbird confirms that a limited number of **Mailbird Next for Windows x64** installation and in-app update packages distributed as **4.38.2** were modified to include malware. Clean and tampered packages used the same version number, so 4.38.2 alone does not establish infection. Mailbird says Mac and mobile users were not affected and that it informed potentially impacted customers. It describes the malware as broad access malware, not malware specifically targeting Mailbird email or data, and cannot confirm whether potential access was used on any individual computer. [Security notice][notice]

No CVE is assigned in Mailbird's notice or release notes, and no CVSS score is published. This is a malicious-distribution incident, not a disclosed product vulnerability.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Mailbird confirms a limited number of users received malware through its Windows distribution channels, but does not confirm use of the malware's potential access on any individual computer. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Affected scope](#affected-scope)
  - [Indicators and telemetry](#indicators-and-telemetry)
  - [Vendor detection result](#vendor-detection-result)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| 4.38.2 released | 2026-11-19; time/TZ unknown | Mailbird's release notes list the affected Windows release. [Release notes][releases] |
| 4.39.1 released | 2026-12-13; time/TZ unknown | Mailbird labels this release an important security update. The security notice says 4.39.1 detects the identified malware, informs affected users, and removes components it finds. [Release notes][releases] [Security notice][notice] |
| Security notice published/updated | 2026-12-14 00:08; timezone unknown | Mailbird states that Windows x64 4.38.2 installers and in-app updates were modified, but does not establish when tampering began or was found. [Security notice][notice] |
| 4.39.2 released | 2026-12-15; time/TZ unknown | Release notes add an on-demand security check alongside the startup scan. [Release notes][releases] |

## Detection

### Affected scope

1. Inventory endpoints that installed Mailbird Next for Windows x64 **4.38.2**, whether from a direct download or the in-app updater. Original and altered packages share the version, so inventory identifies systems for investigation, not confirmed compromise. [Security notice][notice]
2. Treat Mailbird Next for Mac, mobile clients, and Windows systems that never received a 4.38.2 package as outside the incident scope stated by Mailbird. The notice does not make a claim about other Mailbird products.
3. Preserve the installer and acquisition/update records if available. Mailbird identifies this SHA-256 as a tampered Windows x64 installer: `67d9798210bc4cd697856a794d58589d9a2209254bf036e773c282ab328ce91a`. A match identifies that installer; a non-match does not clear an endpoint, especially one updated in-app. [Security notice][notice]

### Indicators and telemetry

- Block and search endpoint, DNS, and proxy telemetry for outbound access to `bleakmidnight[.]com`, which Mailbird identifies as the primary malware domain. Apply the block to all applications, not only browsers. [Security notice][notice]
- Monitor `addwfdf[.]jkiuy[.]shop` separately. Mailbird says it was embedded in the malware but its use is unconfirmed; a match is an investigation lead, not proof of communication or data exposure. [Security notice][notice]
- For any relevant domain event, preserve the host, process, user, time, destination, and available connection or transfer records before cleanup. A matching event does not by itself prove that information was accessed or transferred, and missing or incomplete telemetry cannot clear a host.

### Vendor detection result

Mailbird's supported detection is to update Windows Mailbird Next to **4.39.1 or later**. The patch reports an in-app security alert if it detects the identified malware and removes components it finds. No alert means that this specific malware was not detected; it is not proof that the computer is free of malware or that information was never accessed. [Security notice][notice]

The newer 4.39.2 release notes say the startup scan remains available and add **Settings → Advanced → Security → Check this computer** for an on-demand validation and report to provide to Mailbird support. [Release notes][releases]

## Remediation

1. **Follow Mailbird's exact update instruction: update Mailbird Next for Windows to 4.39.1 or later.** The vendor says this patch automatically detects, informs impacted users, and removes malware components it finds. Do not reinstall 4.38.2 or reuse an old installer. [Security notice][notice]
2. Update antivirus software, security updates, and threat definitions, then run a full scan. Do not disable antivirus protection or bypass Windows security warnings. Mailbird cautions that a clean scan does not guarantee the computer is malware-free. [Security notice][notice]
3. Block `bleakmidnight[.]com` across applications and investigate applicable endpoint, DNS, and proxy events. Monitor the secondary domain without treating it as confirmed use or exposure. [Security notice][notice]
4. If the Mailbird alert detects malware, preserve security alerts and logs before cleanup. Mailbird recommends a clean Windows reinstall from trusted installation media as an additional precaution, coordinating backups and recovery with IT or security staff. Its targeted removal cannot rule out every additional change to an affected computer. [Security notice][notice]

## Verification

- Confirm each in-scope Windows endpoint is running Mailbird Next **4.39.1 or later**, rather than relying on 4.38.2's version label or a saved installer. Record the version and whether the in-app security alert appeared.
- On 4.39.2, run the vendor-provided **Settings → Advanced → Security → Check this computer** check where appropriate; retain its report with the incident record. The release notes say the same check also runs automatically at startup. [Release notes][releases]
- Use `Get-FileHash` or equivalent offline file hashing to compare retained installers with the vendor-listed SHA-256. A match is the identified tampered installer; do not execute it. A different hash does not rule out an affected in-app update or another change to an endpoint.
- Confirm that the primary-domain block is enforced for non-browser as well as browser traffic, and retain the results of log review and antivirus scanning. Neither absent indicators nor a clean scan proves that a host was unaffected.

## Compromise response

If Mailbird detects malware, the tampered-installer hash matches, or relevant telemetry is found, preserve evidence before wiping or deleting it and engage the organization's incident-response process. From a separate trusted device, change passwords for email and other sensitive accounts used on the computer; revoke active sessions and app passwords where possible; review account activity and connected applications; and enable multifactor authentication. These are Mailbird's precautions because it cannot determine whether the malware's potential access was used for a particular computer. [Security notice][notice]

Treat Mailbird's removal as targeted cleanup, not a complete forensic conclusion. Investigate the endpoint and its accessible accounts for the exposure period, coordinate recovery and backups with IT or security staff, and use clean Windows installation media if rebuilding the affected computer. Preserve the Mailbird alert, antivirus results, installer hash result, and relevant DNS, proxy, and endpoint logs for correlation and any support engagement.

## Sources

- [Mailbird security notice: Mailbird Next for Windows 4.38.2][notice] — confirmed malicious Windows x64 distribution, scope, indicators, vendor detection/remediation, account actions, and recovery cautions.
- [Mailbird Next release notes][releases] — 4.38.2, 4.39.1, and 4.39.2 release dates and the 4.39.2 on-demand security check.

[notice]: https://nextsupport.getmailbird.com/hc/en-us/articles/45749954894359-Security-notice-Mailbird-Next-for-Windows-4-38-2
[releases]: https://getmailbird.com/mailbird-next-release-notes/
