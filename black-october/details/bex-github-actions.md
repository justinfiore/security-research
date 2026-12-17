# Bex: compromised GitHub Actions exposed cloud and Kubernetes secrets

**Last updated:** 2026-12-17 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Socket Research documented seven unsigned commits pushed directly to the public `bex-co/bex` repository's `main` branch on 2026-12-15. The commits planted credential harvesters in CI scripts and changed the repository's log redactor to pass encoded output into world-readable GitHub Actions logs. Socket links the activity to public commit objects and a public workflow run, but this guide has not located a first-party Bex incident notice. Treat the mechanics and public evidence as researcher findings, and do not attribute the commits to the named maintainer: Socket assesses that account was likely compromised. [Socket][socket] [Commit 64453c1][commit-live]

This is a distinct supply-chain/CI incident, not a vulnerability in the Bex software. Socket reports successful collection of environment credentials, a production kubeconfig and Kubernetes Secret objects from three namespaces. Its report says the live implant remained on `main` at commit `1e5110fa` during its analysis; that historical observation is **not** a current-cleanliness claim. Projects that built or ran Bex from the affected repository, and the Bex organization itself, need repository-, CI-, infrastructure- and secret-specific investigation. [Socket][socket]

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Socket reports public Actions-log exfiltration; no Bex vendor incident notice or clean-release statement was located during this review. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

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
| Push-gate probe | 2026-12-15 09:26:14 UTC | Commit `28fbd81…` added `i126-probe.txt`; Socket says it is unreachable from current refs, but the commit object remains addressable. [Socket][socket] [Commit][commit-probe] |
| First network-exfiltration hooks | 2026-12-15 09:31:53–09:37:21 UTC | Commits planted then reverted hooks that sent environment/kubeconfig data to a hard-coded endpoint. [Socket][socket] |
| Public-log exfiltration implant | 2026-12-15 10:11:12 UTC | Commit `64453c1…` added three hooks and a redactor bypass; `9f600c7…` restored one executable bit at 10:13:28 UTC. [Socket][socket] [Commit][commit-live] [Commit][commit-mode] |
| **Public report** | **2026-12-15; time unknown** | Socket published analysis of the commits and public workflow logs. [Socket][socket] |
| Report update | 2026-12-16; time unknown | Socket added comparison with the separate Redis incident and explicitly did not attribute a shared actor. [Socket][socket] |

## Detection

### Affected Bex repositories and builds

Treat a checkout, CI runner, or build as in scope if it used `bex-co/bex` `main` during or after the 2026-12-15 window until the project provides an independently verified clean revision. Inspect historical commit SHAs, CI checkout logs, build provenance, image digests, and deployment records; a current clone alone omits deleted branches and unreachable commits. Socket says the probe commit is not reachable from any ref, so an ordinary `git log main` cannot find it. [Socket][socket]

Search repository history, runners and retained public/private Actions logs for:

- Commits `28fbd81eff0debf4455c007d85615dcccc1d3d3a`, `58f4566baadf028b84de0e97442b4fa36148090e`, `3789d80a6f6d11d7df03a6eaf74bb659d75589e3`, `6e60e6f06fc764f10e287492093215ceed546926`, `8d90bfee986e84d9023ffc282732296ee71c76c5`, `64453c172c5a03a418ec1b38527be004fcfadca4`, and `9f600c7cc5e449cbfd81129b5ed835a80b518792`.
- `EXFILB64::`, `i126_exfil`, `# --- exfil hook (assessment) ---`, `# --- i126 temporary diagnostic hook ---`, `X-I126-Tag`, and `i126`.
- Modifications to `scripts/lib/ssh-hostkey.sh`, `scripts/cluster-diagnose.sh`, `scripts/restore-openbao.sh`, `scripts/lib/public_log.py`, `scripts/fetch-app-kubeconfig.sh`, and `scripts/restore-keyvalue.sh`.
- Historical outbound HTTP to `109.238.87.4:46001/i126` from 2026-12-15 generation-one runs. This indicator does not cover the later log-only exfiltration.

Socket reports workflow run `49515784779` contained `EXFILB64::` output. It also reports that malicious temporary-branch workflows affected other repositories in the Bex organization and that a surviving `bex-co/beancount-io` run proved execution there. Those are leads for an authorized organization-wide audit, not evidence that every Bex fork or user deployment was accessed. [Socket][socket]

### Evidence limits

The report contains no Bex-published clean version, no vendor release revocation, no full audit log, and no comprehensive list of all decoded secret values. Public logs can be deleted and private audit records may be unavailable. No hit is therefore not a clean result; any hit is evidence to preserve and escalate rather than execute.

## Remediation

1. **For the repository owner, disable scheduled workflows before rotating anything, remove the implants from a reviewed clean revision, then rotate.** Socket identifies `deploy.yml` and `alerting-heartbeat.yml` as scheduled execution paths. Rotating first can disclose replacements on the next run. [Socket][socket]
2. Rotate affected credentials in dependency order from a clean administrative environment: OpenBao root/unseal and backup keys; SSH/control-plane and cloud tokens; Terraform state and Cloudflare access; OIDC client secrets and signing keys; then Kubernetes Secrets in `bex-system`, `bex-capi`, and `secrets`. Audit all downstream systems those values authorize. This ordering is Socket's incident-response recommendation, not a verified Bex maintainer instruction. [Socket][socket]
3. For a consumer who built/deployed an affected revision, stop automatic updates from unverified `main`, identify the exact source commit and build provenance, rebuild from an independently reviewed clean source once established, and rotate only credentials the build/runner could reach. Do not declare an arbitrary later commit clean merely because it is newer.
4. Protect default branches with server-side pull-request review and signed-commit requirements; client-side pre-push hooks are not access control. Restrict CI secrets per workflow, and treat public build logs as an egress path. [Socket][socket]

## Verification

- Review the deployed source commit, artifact digest and CI logs against a known-good, peer-reviewed source revision. Confirm no scheduled or manually dispatched workflow sources the altered scripts or prints `EXFILB64::` lines.
- Confirm old credentials fail at each issuer and that all consumers use replacements. Verify Kubernetes Secret re-keying and OpenBao recovery controls without printing secret values or running the compromised scripts.
- Reconcile GitHub audit logs and Events API records for the incident window with reachable Git history. Inspect deleted branches/force pushes through audit evidence; a fresh clone cannot verify them.
- Confirm public Actions logs no longer expose encoded credential material. Log removal does not recall data already downloaded, so this is an exposure-prevention check, not proof of recovery.

## Compromise response

- Preserve public workflow logs, commit objects, audit logs, runner images, CI configuration, infrastructure/cloud audit trails, and Kubernetes/OpenBao events before cleanup. Scope activity from 2026-12-15 09:26 UTC forward, expanding based on evidence.
- Treat any secret exposed in an `EXFILB64::` log as disclosed. Investigate Hetzner/cloud activity, SSH control-plane access, OpenBao audit records, Terraform-state bucket reads, GitHub/GitHub App activity, release/signing and package/app-store publishing records. Rotation cannot revoke artifacts, copied state, or sessions created under the old credential.
- Do not infer common attribution with the Redis incident. Socket describes behavioral similarities but explicitly says it has no shared indicator that proves a common actor.

## Sources

- [Socket Research, “Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs”][socket] — primary researcher analysis of public commit objects and workflow logs; source for mechanics, commit timeline, observed log exfiltration, and response recommendations.
- GitHub commit objects: [probe][commit-probe], [live implant][commit-live], and [mode restoration][commit-mode]. These independently establish the named public Git objects; repository/audit evidence is still needed for full push and workflow context.

[socket]: https://socket.dev/blog/bex-compromise
[commit-probe]: https://github.com/bex-co/bex/commit/28fbd81eff0debf4455c007d85615dcccc1d3d3a
[commit-live]: https://github.com/bex-co/bex/commit/64453c172c5a03a418ec1b38527be004fcfadca4
[commit-mode]: https://github.com/bex-co/bex/commit/9f600c7cc5e449cbfd81129b5ed835a80b518792
