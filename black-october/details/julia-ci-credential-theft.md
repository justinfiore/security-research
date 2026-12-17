# Julia: CI-secrets compromise and signing-key revocation

**Last updated:** 2026-12-17 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

The Julia security team reported a compromise of secrets protected by its `cryptic` CI infrastructure. The attacker obtained four AWS IAM access keys, two PyPI publishing tokens, an SSH deploy key, a Cloudflare R2 access key and a package-server HLL key, among other already-revoked secrets. Julia revoked the listed live secrets and reports no direct user action is generally required. It also revoked a GPG key and requested revocation of an Apple code-signing certificate, so operating systems may reject older Julia binaries. **Use a current supported Julia point release if an older binary no longer passes signature/trust checks.** [Julia advisory][julia]

This is a distinct software supply-chain/CI credential incident, not a Julia runtime vulnerability. Julia found malicious GitHub Actions branch activity in `SciML/SciMLBenchmarksOutput`, including successful exfiltration of that repository's Codecov upload token, but says narrowly scoped AWS permissions prevented the observed escalation. It found no use of either live PyPI token, no difference between R2 artifacts and their S3 upstream, and no evidence that `docs.sciml.ai` was changed. The investigation cannot definitively exclude access to package-server access logs. [Julia advisory][julia]

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Julia confirms malicious use of compromised credentials and remediation; it does not report a compromised Julia release. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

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
| Earlier `cryptic` key compromise | 2026-05; exact date not established here | Julia says a different key was compromised in a prior CI incident and that the reused base sealing key was mistakenly considered separate. [Julia advisory][julia] |
| External report and investigation | 2026-12-16 before 02:15 UTC | turbopuffer reported suspicious attempted access by a Julia IAM user; Julia found accidentally committed/reused sealing-key material and exposed credentials. [Julia advisory][julia] |
| **Public advisory** | **2026-12-16 02:15:11 UTC** | Julia published its incident account. [Julia advisory][julia] |
| Remediation reported | 2026-12-16; time unknown | Live listed secrets revoked; GPG key revoked; Apple-certificate revocation requested; affected GitHub access keys rotated. [Julia advisory][julia] |

## Detection

### Julia users

There is no published malicious Julia package, binary, or version range to inventory. Julia says users may see operating-system signature/trust failures for older Julia versions because it revoked signing credentials. A signature failure therefore requires an ordinary supported upgrade rather than bypassing the operating system’s trust check. It does **not** establish that a downloaded Julia binary was malicious. [Julia advisory][julia]

If your organization operates a Julia-related CI integration, compare your own access logs with the advisory’s scope: the attacker attempted AWS API calls, created GitHub Actions branches in `SciML/SciMLBenchmarksOutput`, and accessed that repository's Codecov upload token. The Julia team links to the repository activity page, but it does not publish a complete IOC set or a broadly reusable branch pattern. Absence of a matching branch or API call is not proof a separate credential was not exposed. [Julia advisory][julia]

### Operators of affected Julia infrastructure

Julia reports the following evidence limits and should be read literally:

- CloudTrail showed 154–205 attempted API calls per exposed AWS key; almost all failed because the roles were narrowly scoped.
- Package-server access logs may have been reachable through one S3 key. Julia has no evidence they were read, but its logging cannot establish that conclusively. Those logs contain request IP addresses and 30 days of statistical data, not other user data according to the advisory.
- The two PyPI tokens (`enzyme-ad` and `enzyme-jax`) were live but Julia says logs show no use. The advisory's follow-up says Enzyme-JAX had already moved away from the long-lived token.
- R2 artifact access could theoretically have overwritten served artifacts, but Julia compared R2 content to S3 upstream and found no difference.

## Remediation

1. **Update Julia to the latest supported point release when an older binary fails an operating-system signature/trust check.** Obtain it through Julia's normal official release path; do not disable code-signature enforcement to run an old binary. [Julia advisory][julia]
2. Julia says ordinary users need no other incident-specific action. Do not reset unrelated account credentials or discard package caches merely because this advisory exists; the source does not report a malicious Julia package or release.
3. Owners of credentials or services named directly by Julia should complete their own credential-response process: revoke/replace affected secrets at the issuer, inspect IAM, PyPI, GitHub, Cloudflare/R2 and Codecov audit trails, and redeploy only from reviewed artifacts. Julia reports the central listed secrets already revoked, but a credential copied into another deployment or cache must be handled by its owner.
4. For CI designs, replace long-lived credentials with OIDC workload federation or public-key mechanisms where available. Julia also recommends vendor revocation endpoints and revocation-only credentials. Test identity changes before relying on them for production releases. [Julia advisory][julia]

## Verification

- Confirm an affected host runs a current supported Julia point release and that its normal signature/trust verification succeeds. This verifies local replacement, not Julia's global incident scope.
- For a credential you own, confirm the old identifier is revoked at its issuer, replacement consumers work, and issuer audit logs have been reviewed. A changed CI secret name is not revocation evidence.
- For maintained artifacts, independently compare the fetched artifact/tree hash with the authoritative release metadata. Julia states its downloader checks artifact tree hashes before extraction; that control does not prove an independently distributed binary is trusted.

## Compromise response

- Preserve CloudTrail, GitHub audit/activity, CI run logs, Codecov, artifact-store, PyPI and Cloudflare/R2 records before retention expires. Follow activity from at least 2026-12-16, and extend it using local evidence.
- Treat any credential actually exposed by a workflow or repository you control as compromised even if the Julia investigation reports a different credential unused. Revoke sessions and inspect downstream systems; rotating one secret does not undo a copied artifact, a published log, or a created cloud session.
- Do not infer that package-server access logs were read, or that a release was tampered with: Julia expressly leaves the former unresolved and reports no R2/S3 differences for the latter.

## Sources

- [JuliaLang security advisory, “No user action required: Wide-scale compromise of CI secrets”][julia] — first-party disclosure, published 2026-12-16 02:15:11 UTC; credentials, observed attacker activity, revocations, evidence limits, and user guidance.
- [Julia advisory follow-up][julia-followup] — first-party clarification that `enzyme-ad` had moved away from the long-lived token and PyPI logs showed no suspicious activity.
- [SciMLBenchmarksOutput activity][sciml-activity] — repository activity Julia identifies as evidence of malicious deploy-key use; review with authorized GitHub access and preserve audit logs separately.

[julia]: https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871
[julia-followup]: https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871/2
[sciml-activity]: https://github.com/SciML/SciMLBenchmarksOutput/activity
