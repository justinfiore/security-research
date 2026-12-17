# Redis: compromised GitHub tokens ran unauthorized CI workflows

**Last updated:** 2026-12-17 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Redis reports that an attacker used compromised GitHub tokens on 2026-12-14 to add malicious workflows to public and internal repositories and run unauthorized code on build and test systems. Redis confirms that internal workflows exposed a limited number of credentials and that the attacker retrieved **8.4 MB of backup data from 26 entry-level Redis databases** in Redis-managed third-party storage. Redis has contacted those database owners. This is a software supply-chain/credential incident, not a Redis-server CVE. [Redis][redis]

Redis says it found **no confirmed tampering** of packages or container images in the distribution and Docker Hub records it reviewed, but release review continues. It replaced the previous Redis Open Source signing key, created separate APT and RPM signing keys, and re-signed current `packages.redis.io` APT metadata and RPM packages. Anyone who installs or updates from `packages.redis.io` must remove the old key and configure the replacement before the next install or update. [Redis][redis]

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. Redis confirms active unauthorized CI execution and credential exposure; it does not report a confirmed modified package or container image. [What KEV means](../black-october-2026.md#what-cisa-kev-means)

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
| Test-result service accessed | 2026-12-13; time unknown | Redis says the attacker gained access to a service used to manage software test results, then read stored credentials with a compromised access key. [Redis][redis] |
| Unauthorized workflows | 2026-12-14; time unknown | Compromised GitHub tokens added malicious workflows to public and internal repositories; Redis revoked the tokens that day. [Redis][redis] |
| Containment status | By 2026-12-15; time unknown | GitHub Actions disabled across 208 repositories in Redis's incident inventory; affected development/test systems isolated and automated deployments restricted. [Redis][redis] |
| **Public incident notice** | **2026-12-16 16:14 UTC** | Redis's original incident post. [Redis][redis] |
| Signing-key update | 2026-12-16 18:00 UTC | Redis replaced the old key, created APT/RPM keys, and re-signed the current repository material. [Redis][redis] |

## Detection

### Are you in scope?

Inventory Redis software and delivery channel separately: OS packages from `packages.redis.io`, containers, Helm charts, the Redis Cloud Terraform provider, and source builds have different evidence. Redis says none of its **official client libraries** was affected. The incident notice asks customers that installed or updated Redis Software on or after December 14 to follow its guidance, but it does not identify a malicious released version. A current version number alone cannot prove what artifact a host installed during the incident. [Redis][redis]

For `packages.redis.io`, record the configured repository file, package source, installed package version, and trusted-key fingerprint using your normal package-manager read-only queries. Retain package-manager history, CI logs, artifact cache metadata, image digests, Terraform lock files, and deployment records. Do not download packages merely to compare them on a production host.

The vendor's public-repository list includes projects providing Redis Search, RedisJSON and Redis Time Series features in Redis 8 and Redis Stack, but the notice does not publish the complete nine-repository list, workflow names, secret names, or artifact hashes. Treat a missing public indicator as **unknown**, not proof of absence.

### Redis Cloud backups

The confirmed backup exposure is limited by Redis to 26 entry-level databases purchased through third-party services in Redis-managed storage. Redis says it contacted every identified owner. If you have not received a notice but need account-specific confirmation, contact Redis Support with subscription and database IDs; do not send passwords, keys, or database contents. [Redis][redis]

## Remediation

1. **If you use `packages.redis.io`, replace its old signing key before your next install or update, using Redis's current APT or RPM instructions.** Keep signature verification enabled. Do not disable verification to work around a key-transition error. [APT instructions][apt] [RPM instructions][rpm]
2. Pause automatic Redis changes long enough to inventory what channel and artifact your deployment will consume, then follow Redis Support's guidance for a planned upgrade or version pin. Give Support the package, container image, Helm chart, or Terraform provider and current/target version, as Redis requests. The notice does not direct every user to roll back to a particular version. [Redis][redis]
3. If you maintain one of the affected Redis repositories or a fork with copied workflow secrets, disable unneeded Actions, revoke the GitHub tokens and CI secrets available to unauthorized runs, inspect deleted-run/audit records, then restore automation only with narrowed workflow permissions and reviewed secrets. Redis says it has already rotated credentials at risk in the public repositories it identified; do not assume that covers a derivative repository or external deployment.
4. Owners of one of the 26 notified databases should rotate database credentials and relevant application secrets, inspect database/audit logs for export or use, and work with Redis Support on the account-specific scope. A backup exposure cannot be undone by a password change.

## Verification

- Confirm the package manager trusts the **replacement** Redis key, verifies metadata/signatures normally, and can perform a dry-run/ordinary supported transaction without accepting the old key. Use the vendor's APT/RPM documentation for the exact distribution-specific key configuration.
- Verify the digest of a deployed container/image and the source/tag/provenance of a package or build against the deployment record and authoritative release metadata. Redis says its review found no confirmed tampering, not that every historical artifact is independently cleared.
- Confirm revoked CI credentials no longer authenticate at their issuers, replacements are deployed to all authorized consumers, and Actions remain disabled or restricted as intended. Do not run suspect workflows to test them.
- For a notified Redis Cloud database, record support confirmation and complete issuer-side secret rotation plus log review. A normal Redis connection does not establish that backup data was not read.

## Compromise response

- Preserve GitHub audit logs, deleted workflow-run evidence, build/test logs, artifact-store access logs, Docker Hub records, deployment records, package-manager history, and relevant cloud logs. Redis's notice distinguishes confirmed credential exposure from the still-unfinished release review.
- Investigate every credential provided to an affected workflow, including GitHub App keys, cloud keys, AI-service credentials, and publishing credentials, at the issuer. Redis reports it replaced three GitHub App keys for Redis JSON, Redis Time Series, and Redis Bloom and is reviewing other secret classes; downstream owners must still assess their own copies and sessions.
- Do not assert that Redis packages, images, or Terraform provider 2.21.0 were malicious. Redis says the malicious workflow was not pushed to the provider repository, but source/build-record verification for 2.21.0 was still pending in the notice.

## Sources

- [Redis, “Security Incident: Update on Redis development systems and software releases”][redis] — first-party incident notice, last updated 2026-12-16 18:00 UTC; timeline, confirmed backup exposure, release-review status, repository containment, and key transition.
- [Redis APT installation instructions][apt] and [Redis RPM installation instructions][rpm] — current supported key-configuration paths for `packages.redis.io` users.

[redis]: https://redis.io/blog/security-incident-redis-development-systems-122026
[apt]: https://redis.io/docs/latest/operate/oss_and_stack/install/install-stack/apt/
[rpm]: https://redis.io/docs/latest/operate/oss_and_stack/install/install-stack/rpm/
