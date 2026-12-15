# AOMEI Backupper and EaseUS Todo Backup: ephemeral update-configuration tampering

**Last updated:** 2026-12-15 (America/New_York)

[Main AOMEI and EaseUS summary](../black-october-2026.md#aomei-backupper-and-easeus-todo-backup-update-channel-tampering) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Google Threat Intelligence Group (GTIG) and Mandiant confirmed a software supply-chain compromise attributed to UNC7017 in which short-lived changes to vendor update and notification configuration directed polling clients to malware. The observed AOMEI Backupper activity ran from April through July 2026; corroborated telemetry places matching EaseUS Todo Backup update-infrastructure activity between mid-September and mid-October 2026. This is an incident involving tampered distribution configuration, **not a CVE vulnerability**, and neither primary source assigns a severity.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. GTIG/Mandiant confirmed the supply-chain compromise and attribute it to UNC7017. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
| --- | --- | --- |
| AOMEI campaign observed | 2026-04 through 2026-07 | GTIG/Mandiant investigated repeated configuration tampering of AOMEI update infrastructure during this period. Malware samples were seen in the wild from late April; that does not establish a complete client-impact list. [GTIG][gtig] |
| AOMEI tampering window | 2026-05-28 05:40–05:50 UTC | Ten-minute observed window. |
| AOMEI tampering window | 2026-07-16 08:33–08:39 UTC | Six-minute observed window. |
| Mandiant notified AOMEI | 2026-07-17; time/TZ unknown | GTIG says Mandiant provided AOMEI with relevant indicators. |
| AOMEI corrective action reported | By 2026-07-29; time/TZ unknown | AOMEI says it had hardened the relevant update servers by this date; GTIG says AOMEI reported corrective action on July 29. |
| AOMEI migrated update infrastructure | 2026-08-05; time/TZ unknown | AOMEI says it migrated the relevant update server to a new server with additional controls. |
| EaseUS tampering observed | 2026-09-14 about 08:56 UTC | One of GTIG's corroborated short-window incident times; duration is not published. |
| EaseUS tampering observed | 2026-10-11 about 09:45 UTC and about 12:48 UTC | Two observed incident times; duration is not published. |
| GTIG published initial AOMEI research | 2026-10-15; time/TZ unknown | GTIG's original report describes the AOMEI activity. |
| EaseUS tampering observed | 2026-10-16 about 04:07 UTC and about 05:32 UTC | Two observed incident times; duration is not published. |
| AOMEI Backupper 8.5.1 released | 2026-10-19; time/TZ unknown | AOMEI says this release addresses the related issues identified to date and adds safeguards. It is AOMEI guidance, not an EaseUS fix. [AOMEI][aomei] |
| AOMEI statement published | 2026-10-19; last updated 2026-10-30 | The statement records the vendor's actions and user guidance. |
| EaseUS activity added to GTIG report | 2026-11-30; time/TZ unknown | GTIG says it added the corroborated EaseUS Todo Backup activity and EaseUS-specific indicators. |

The exact client population is unknown. For AOMEI, GTIG observed three five-to-ten-minute configuration windows and says further activity may have been outside its visibility. For EaseUS, GTIG publishes approximate active times, not complete window durations, affected versions, or an affected-user count.

## Detection

1. Inventory current and historical installations of AOMEI Backupper and EaseUS Todo Backup, including endpoints that were active at the times above. An installed product alone is not evidence of compromise, and a current clean response from an update server cannot exclude an earlier response during a brief tampering window.
2. For AOMEI, preserve before cleanup the endpoint-cached configuration files in `%PROGRAMFILES(X86)%\AOMEI\*\Tmphtml\` and correlate them with proxy, DNS, firewall, and endpoint telemetry at the exact alert or update-check time. GTIG notes that the attacker restored authentic server configuration after each observed window, so point-in-time server checks are insufficient.
3. Hunt on either product's endpoints for the documented Radmin staging pattern: `%LOCALAPPDATA%\Radmin\FamItrf2.exe`, `BlkScrDl.dll`, `csvc\RuntimeComponent.dll`, and `csvc\config.zip`; a scheduled task named `\RadminComponentRuntime` whose action includes `FamItrf2.exe --runtimechk`; and unusual 32-bit `dllhost.exe` activity associated with that COM-loaded component. Signed Radmin executables are not, by themselves, proof of safety because GTIG describes their use in DLL search-order hijacking.
4. For EaseUS, also review updater-process telemetry for `AdvertisingPopup.exe` or `TBConsoleUI.exe` retrieving `tb-en.ini`, temporary ZIP files with eight uppercase hexadecimal characters in `%TEMP%`, extraction by `7za.exe` into `%LOCALAPPDATA%\Radmin\`, and outbound `dllhost.exe` traffic to the defanged GTIG C2 indicator `8.218.65[.]184:41397`. Look for the `PocketPy-Requests/*` HTTP User-Agent where proxy records retain it. These are investigation leads, not standalone confirmation.
5. Compare suspect files to GTIG's published SHA-256 indicators: `RuntimeComponent.dll` (`f953ede39cdbb0bf2375925ac920be8854d80c8d3aae1cafb1fa58d185731d6e`), `Radmin.zip` (`edd95de8873aa4d22530e4374e87ca46ceefc3c0c01cca413bdb74d023bab589`), `config.zip` (`4c0a75e0f62ddc0bb350c224fe996f3b2ab08dcb0d288231c61ffe9406c7045b`), and `BlkScrDl.dll` (`5837bc26a73cfb46ffd466cf889f03ce2f6a48f1f3fd42ec8be22189d51cab1e`). Hash matches are strong evidence for the documented artifacts; no match, missing telemetry, or a self-deleted temporary file does not clear a host.

GTIG also provides its detection rules and additional indicators in the report. Apply them only through the organization's normal testing and detection-engineering process; do not fetch samples or contact suspected infrastructure to test a host.

## Remediation

### AOMEI Backupper

1. Follow AOMEI's published sequence: run the current [AOMEI Security Scanner][scanner], update AOMEI Backupper to the latest available version, and run current endpoint security software. The statement identifies Backupper 8.5.1, released 2026-10-19, as including the related safeguards, but still says updating does not replace an indicator scan.
2. Obtain the scanner only through AOMEI's statement or download path. AOMEI publishes the then-current scanner signer and SHA-256 there and warns that both the file and hash can change; validate against the current statement rather than treating the hash in this guide as permanent.
3. AOMEI reports that it disabled the affected in-app update channels, discontinued `www2.aomeisoftware.com`, added asymmetric protection and signature verification for remote `.ini` configuration, separated update and marketing resources in 8.5.1, and added source allowlisting and monitoring. These are vendor-reported mitigations on AOMEI's side; they do not disinfect a previously compromised endpoint.
4. AOMEI says some devices may have been at risk of exposing Windows authentication-related information and recommends changing the Windows or domain-account password used on a potentially affected device, including reused credentials. A Windows Hello PIN change alone is not the stated substitute for changing the account password.

### EaseUS Todo Backup — vendor guidance not established by the supplied primary sources

GTIG confirms the EaseUS activity and provides detection indicators, but it does **not** describe an EaseUS product update, a vendor notification, a remediation statement, affected versions, or a clean-version claim. The supplied AOMEI statement applies to AOMEI Backupper and must not be represented as EaseUS guidance or as a fix for EaseUS Todo Backup. Preserve evidence and use normal incident-response containment for suspected EaseUS artifacts; obtain any product-specific update or recovery direction directly from authenticated EaseUS channels before claiming an EaseUS remediation is available.

For both products, do not treat removal of an updater artifact, an updater restart, or a server-side change as proof that persistence or secondary payloads are gone. Preserve evidence first where feasible, then remediate confirmed or strongly suspected hosts under the organization's incident-response process.

## Verification

- For AOMEI, verify the scanner's publisher and the hash published in the current AOMEI statement, run it, and record its result. Confirm that Backupper is on the current vendor download and that the running application was restarted as required by the supported installation path. A successful scanner result or newer version does not prove a historical compromise did not occur.
- Verify endpoint controls and detections can identify the Radmin path, scheduled-task name, loader DLL, and suspicious updater-child process behavior in benign test data or a detection laboratory. Do not retrieve malware, query the identified C2 address, or reproduce the update redirection on production systems.
- For a suspected EaseUS system, verify that the evidence-preservation and case-tracking steps completed, then use only authenticated EaseUS documentation for a product-version or update claim. At the time of these sources, there is no primary-source EaseUS clean-version or remediation target to verify.
- Confirm any scheduled-task removal, recovery, reimage, credential rotation, or network-control change through the system of record. Absence of the published artifacts after cleanup does not establish that data was not accessed or credentials were not exposed.

## Compromise response

1. Isolate a host with a matching hash, staging layout, scheduled task, or corroborating telemetry as appropriate for the environment. Preserve volatile data, relevant updater/configuration caches, task definitions, process trees, and DNS/proxy/firewall/EDR records before rebuilding or deleting artifacts.
2. Investigate the earliest observed updater activity and expand the hunt to other endpoints that polled during the documented windows. Review persistence, child processes, COM registrations, local-account and privilege changes, remote-access tooling, and lateral movement; GTIG describes a SHINYROAD backdoor chain using a Radmin component and `dllhost.exe`.
3. Treat a credible AOMEI exposure to the documented WebDAV/NTLM coercion mechanism as a possible Windows or domain credential event. Follow AOMEI's password-change guidance and investigate authentication activity, sessions, and reuse across affected systems. GTIG does not state that this credential-coercion mechanism occurred in the EaseUS activity, so do not infer it from an EaseUS installation alone.
4. Rebuild or recover confirmed-compromised systems from trusted media as the investigation warrants, remove attacker-created persistence, and rotate credentials that could have been accessible to the host. Updating AOMEI Backupper or cleaning a file does not revoke a credential or remove an established backdoor.
5. Engage AOMEI at its published incident contact for AOMEI-specific support. For EaseUS, preserve the distinction between GTIG's confirmed telemetry and the absence of EaseUS vendor guidance in these sources; seek product-specific assistance only through verified EaseUS support channels.

## Sources

- [Google Threat Intelligence Group and Mandiant, “Investigating Ephemeral Supply Chain Tampering,” published 2026-10-15 and updated 2026-11-30][gtig] — UNC7017 attribution, AOMEI and EaseUS timelines, artifact and behavioral indicators, and AOMEI vendor-notification context.
- [AOMEI, “Statement on Ephemeral Tampering with the AOMEI Backupper Update Server,” published 2026-10-19 and last updated 2026-10-30][aomei] — AOMEI's reported controls, Backupper 8.5.1, scanner, and user guidance.

[gtig]: https://cloud.google.com/blog/topics/threat-intelligence/investigating-ephemeral-supply-chain-tampering
[aomei]: https://www.aomeitech.com/company/investigating-ephemeral-tampering.html
[scanner]: https://go.aomeitech.com/dl/sec/AOMEI_Security_Scanner.exe
