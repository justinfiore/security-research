# Cisco Secure Email Gateway: Anti-Spam engine command injection

[Main guide](../black-october-2026.md#cisco-secure-email-gateway-anti-spam-engine-command-injection)

**Last updated:** 2026-12-10 (America/New_York)

[CVE-2026-131530](https://www.cve.org/CVERecord?id=CVE-2026-131530) affects the Anti-Spam engine in Cisco AsyncOS Software for Secure Email Gateway. A remote, unauthenticated attacker can send a crafted email with code in certain SMTP headers through an affected device, potentially executing commands as root. Cisco reports active exploitation.

**Severity:** Cisco rates the advisory **Critical** although its CVSS 3.1 base score is **6.5** (Medium), vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N`. Cisco explains that the overall impact results from a chain of individually at-most-Medium weaknesses that can lead to root privileges; the fix blocks the whole chain.

**CISA KEV:** Listed — [CVE-2026-131530](https://www.cve.org/CVERecord?id=CVE-2026-131530) added 2026-12-09, federal due date 2026-12-12. Ransomware use is Unknown; forensic triage is required. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date | Details |
|---|---|---|
| Discovery | Unknown | Cisco says it found the vulnerability during internal security scanning; it does not give a discovery date. |
| Active exploitation | 2026-12, exact day unknown | Cisco PSIRT became aware of active exploitation in December; this is not necessarily the start date. |
| Public advisory and fix | 2026-12-09 16:00 GMT | Cisco published its [advisory](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW), documenting Anti-Spam engine 3.13.3-118 and later as fixed. The exact release time of the component update is not stated. |
| CISA KEV addition | 2026-12-09, time/TZ unknown | [CISA's catalog](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) lists the flaw; the federal due date is 2026-12-12. The listing date is not the date exploitation began. |

## Detection

Inventory physical and virtual Cisco Secure Email Gateway appliances and cluster members, their mail flows and Anti-Spam engine versions. Cisco says versions **earlier than 3.13.3-118** are affected regardless of device configuration. Exposure is through crafted mail passing through the device, not just access to its management interface. Cisco confirms Secure Email and Web Manager and Secure Web Appliance are not affected.

On each appliance, use the command corresponding to the engine in use:

```text
antispamstatus ironport
antispamstatus multiscan
```

Check the reported component versions against 3.13.3-118; an unavailable or ambiguous version is unknown, not evidence of safety. Cisco's vulnerable example reports CASE Core Files and CASE Utilities at `3.13.3-107_1`.

Review each cluster member's logs using Cisco's CLI command:

```text
grep "System Security" system_logs
```

- `Suspected compromise indicator was found. Contact TAC for further recommendations.`: Cisco says compromise was detected; follow [compromise response](#compromise-response).
- `Security scan did not complete. Contact TAC for further recommendations.`: contact Cisco TAC; the scan result is inconclusive.
- `No compromise indicator was found.`: Cisco says no compromise was detected; update the engine. This is not proof that compromise did not occur.

Root access may allow an attacker to remove or hide evidence. Cross-check external network and firewall logs, including unexpected uploads from the appliance to external IP addresses or downloads from malicious IP addresses. Missing logs or indicators do not rule out compromise. Cisco says cloud customers without CLI access may not be able to check these indicators independently; it directly contacted customers whose cloud devices showed malicious activity.

## Remediation

Update the Anti-Spam engine to **3.13.3-118 or later** on every affected appliance. Cisco distributes the fixed engine to licensed and supported AsyncOS releases. No AsyncOS software upgrade or product restart is required for this component update. Automatic updates apply it without customer action, but verify the installed version rather than assuming success. If automatic updates are disabled, use the appropriate appliance CLI command:

```text
antispamupdate ironport force
antispamupdate multiscan force
```

To enable automatic updates, use **Security Services > Service Updates > Edit Update Settings**, select **Automatic Updates**, submit and commit the changes. Cisco says its Secure Email Cloud Gateway infrastructure is protected and the fixed engine is already deployed; cloud customers need no action to apply the fix.

There is **no workaround**. Restricting management access and separating mail and management interfaces are defense in depth, not a substitute for the engine update. If compromise is suspected, preserve forensic evidence before updating, rebooting or rebuilding as described below; coordinate urgent containment and recovery with incident responders and Cisco TAC. Do not roll back to an affected engine.

CISA's KEV action calls for vendor mitigation in accordance with [BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) and its [forensics triage requirements](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk), applicable cloud guidance, or discontinuing use if mitigations are unavailable. Asset owners must evaluate internet exposure. The due date binds U.S. federal civilian agencies; it is an urgency signal for other organizations.

## Verification

1. Re-run the applicable `antispamstatus` command on each appliance and confirm the running Anti-Spam component version is **3.13.3-118 or later**. Investigate failed or missing updates with Cisco TAC.
2. Check that expected service updates and ordinary mail delivery and scanning still work using benign test messages. Do not send exploit payloads to production.
3. Verify each cluster member separately and retain version and update evidence. A fixed version prevents this attack chain but does not establish that an earlier compromise has been removed.

## Compromise response

Preserve logs and forensic information according to incident policy before updating, rebooting or reloading a suspected device: these actions can destroy evidence. Investigate independent network and firewall records alongside appliance logs and involve Cisco TAC.

- **Physical appliance:** Cisco recommends contacting [TAC](https://www.cisco.com/c/en/us/support/index.html); enable remote access to expedite its investigation as appropriate under your security policies.
- **Virtual appliance:** Cisco recommends preserving evidence, deploying a new VM, updating its Anti-Spam engine, rebuilding configuration, renewing installed credentials and cryptographic materials, and monitoring for anomalies. Contact TAC if restoration is not possible.
- **Cluster:** Cisco warns that private SSH keys used between members may be exposed. Restore every member of a cluster containing a compromised appliance to a secure configuration.
- **Cloud:** Cisco says it has contacted customers with possible compromise indicators and is engaged in recovery. Contacted customers should renew installed credentials and cryptographic material where possible, restrict appliance access, and implement robust access controls.

## Sources

- [Cisco Secure Email Gateway Code Injection Vulnerability advisory](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW) — applicability, detection, fix, active exploitation and response.
- [CISA KEV JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — listing, due date, required action, ransomware and forensic-triage status.
- [CISA BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) and [implementation guidance](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk).
