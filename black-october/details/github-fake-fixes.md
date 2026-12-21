# GitHub: fake-fix malware comments targeted Codex and Claude Code issues

**Last updated:** 2026-12-21 (America/New_York)

[Main GitHub fake-fixes summary](../black-october-2026.md#github-fake-fix-malware-comments-targeted-codex-and-claude-code-issues) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

In December 2026, malicious GitHub comments posed as tailored fixes for bug reports, including issues in OpenAI's Codex and Anthropic's Claude Code repositories. The comments instructed readers to execute a PowerShell download-and-run payload. This is **not a product vulnerability or a vendor compromise**: the cited issues and comments are a social-engineering delivery channel, not evidence that Codex, Claude Code, OpenAI, Anthropic, or GitHub was compromised.

**Only users who executed a malicious comment's payload are at risk from this campaign.** Reading, filing, or moderating an affected issue, and using Codex or Claude Code without executing the comment, does not execute malware. The public record does not establish the final payload's capabilities or a count of compromised hosts.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. This is a malicious-comment social-engineering campaign, not a product vulnerability or vendor compromise. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Codex issue #69275 opened | 2026-12-19 01:06:55 UTC | The issue concerns allowance consumption on Windows. A later public comment warns that the preceding reply contained malware; the removed reply itself is not used here as a source for its contents. [OpenAI Codex #69275][codex-69275] |
| Claude Code issue #118635 opened and a user reports execution | 2026-12-19 02:04:13 UTC; user reply 02:56:35 UTC | The reporter says task lists appeared after running the purported fix and restarting Claude. That is evidence that this user executed it, not evidence that the restart fixed the reported product problem or that malware infection was confirmed. [Anthropic Claude Code #118635][claude-118635] |
| Participant warning and thread restriction | 2026-12-19 18:16:25 UTC | A participant says the comments were hidden because they ran a program from an unknown site and advised scanning the computer and changing important passwords and API keys from another device. The issue is locked. [Anthropic Claude Code #118635][claude-118635] |
| Codex issue #69355 warns of the prior fake fix | 2026-12-19 15:35:05 UTC | A commenter warns that a preceding reply was malware, links ThreatFox IOC 2109388, and tells anyone who ran it to disconnect the PC. The issue had been closed by its author before that warning; closure is not validation of the command. [OpenAI Codex #69355][codex-69355] |
| Anthropic repository moderation workflow reviewed | 2026-12-21; time/TZ unknown | The public `hide-malware-comments.yml` workflow minimizes new or edited non-contributor comments containing both download and execution patterns, while excluding documented Claude installers. It is a moderation control, not proof that every malicious comment is found or that a host is clean. [Workflow][workflow] |

**Campaign scale is unconfirmed.** BleepingComputer reports an unnamed researcher's claim of 50 malicious comments from 36 accounts across 45 repositories. That is a **secondary, unverified scale claim**, not a vendor or GitHub confirmation and not a count of executions or compromises. The cited GitHub issues establish individual moderation warnings and the one self-reported execution above; they do not establish campaign-wide victim count or scope. [BleepingComputer][bleepingcomputer]

ThreatFox IOC 2109388 classifies the observed delivery as an **Unknown Loader** and describes an encoded loader that retrieves and launches a file named `runtime.exe`. The public sources reviewed do not establish the final payload or its post-execution behavior. Do not visit an attacker endpoint or reproduce the command to investigate it. [ThreatFox][threatfox]

## Detection

1. **Establish scope first.** This campaign affects a machine only when a user executed a command from a malicious issue comment. An issue subscription, a GitHub notification, a comment view, a copied-but-not-executed command, or use of Codex or Claude Code alone is not evidence of host exposure.
2. **Identify execution reports.** Ask developers whether they opened PowerShell or another shell and ran an unsolicited issue-comment “fix” on or after 2026-12-19. Preserve the issue URL, comment notification, shell history, PowerShell operational logs, EDR telemetry, browser download history, and endpoint events before cleanup. Comments can be minimized or removed, so their present absence does not prove that no command was executed.
3. **Hunt on scoped hosts.** Review process trees and network telemetry for unexpected shell-launched downloads, archive extraction, and execution of a program represented as `runtime.exe`; correlate them with the user and the time of the issue interaction. These are leads, not unique campaign identifiers. ThreatFox's classification leaves the final payload and its persistence behavior unconfirmed.
4. **Review GitHub-side moderation separately.** Repository maintainers should inspect recently created and edited issue and pull-request comments from unfamiliar accounts, particularly replies that combine a download instruction with an execution instruction. Anthropic's workflow shows one filtering approach, but it can neither retroactively protect a host nor prove that other obfuscations were blocked.

The absence of these records cannot establish a clean host: logs may be missing, comments may have been removed, and the public reporting does not supply a complete indicator set or a confirmed final payload.

## Remediation

1. Do not run commands offered in issue comments. Obtain support and installers from the vendor's authenticated documentation or support channels, not from a comment that claims a workaround.
2. For repositories, minimize or remove suspicious comments, preserve their URL and metadata for moderation and incident-response records, and enable an appropriate interaction limit or reviewed automation. Test any filtering rule against legitimate vendor installation instructions before relying on it.
3. If no one executed a malicious comment, no endpoint remediation is required for this campaign. Continue normal issue moderation and educate contributors not to paste commands from strangers.
4. If execution occurred, isolate the affected device and use a different, trusted device to revoke and replace credentials that were usable from it. At minimum consider source-control tokens, API keys, cloud credentials, SSH keys, package-registry tokens, browser sessions, and credentials stored in development tools. Coordinate account-specific resets with the relevant provider.

There is no Codex or Claude Code version to install as a fix for this campaign. Updating either product does not undo execution of an untrusted command, and an uninstall or update is not a substitute for endpoint investigation and credential recovery.

## Verification

- For a user who did **not** execute a malicious comment, document that conclusion from the user's account and available shell/EDR records; no malware command should be run as a test.
- For a scoped host, verify containment, evidence collection, removal or rebuild under the incident-response plan, and replacement of the credentials reachable from the host.
- Verify that replacement credentials work only where intended and that revoked sessions, tokens, and keys no longer authenticate.
- Verify repository moderation controls with harmless test text in a controlled repository or through code review; do not post a real malicious command to test a filter.

A clean scan or a removed comment does not prove that no credential was copied before containment. Treat verification as confirmation of recovery actions, not proof that the unknown final payload did nothing.

## Compromise response

For a device on which a malicious comment was executed, preserve volatile and endpoint evidence if feasible, isolate it, and engage the organization's incident-response process. Review identity, source-control, cloud, package-registry, and CI activity for use of credentials available to that device. Revoke credentials from a separate trusted device, assess persistence and lateral movement with EDR or forensic support, and rebuild the endpoint when the investigation cannot establish a trustworthy state.

Do not report a product vulnerability or vendor compromise on the basis of these comments. The available evidence identifies a social-engineering campaign and one self-reported execution; it does not show that the Codex or Claude Code products, their vendors, GitHub, or every commenter/reader was compromised.

## Sources

- [Anthropic Claude Code issue #118635][claude-118635] — primary GitHub record: issue and comment timestamps, the self-reported execution, the warning, and locked state.
- [Anthropic `hide-malware-comments.yml` workflow][workflow] — primary repository workflow: moderation conditions and minimization action.
- [OpenAI Codex issue #69275][codex-69275] — primary GitHub record: a public warning that the preceding reply contained malware.
- [OpenAI Codex issue #69355][codex-69355] — primary GitHub record: warning, execution-response advice, and link to ThreatFox IOC 2109388.
- [ThreatFox IOC 2109388][threatfox] — threat-intelligence record for the observed unknown loader; it does not identify the final payload.
- [BleepingComputer, “Fake fixes in OpenAI Codex, Claude Code GitHub issues push malware”][bleepingcomputer] — **secondary reporting**. Its 50-comment, 36-account, 45-repository figures are attributed to an unnamed researcher and are not independently confirmed here.

[claude-118635]: https://github.com/anthropics/claude-code/issues/118635
[workflow]: https://github.com/anthropics/claude-code/blob/main/.github/workflows/hide-malware-comments.yml
[codex-69275]: https://github.com/openai/codex/issues/69275
[codex-69355]: https://github.com/openai/codex/issues/69355
[threatfox]: https://threatfox.abuse.ch/ioc/2109388/
[bleepingcomputer]: https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/
