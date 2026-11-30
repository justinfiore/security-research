# RubyGems.org: a gem push compiles a pattern the publisher chose

**Last updated:** 2026-11-30 (America/New_York)

[Main guide](../black-october-2026.md#rubygemsorg-a-gem-push-compiles-a-pattern-the-publisher-chose)

The RubyGems.org maintainers rate [GHSA-7h7w-m82c-x2xg][ghsa] **Critical, CVSS 4.0 9.0**. The vector is `CVSS:4.0/AV:N/AC:H/AT:P/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`. Attack complexity is High and attack requirements are Present. No CVE is assigned. The weakness is CWE-502, deserialization of untrusted data.

Pushing a gem sends its gemspec as YAML. The validator treated a field tagged `!ruby/regexp` as ordinary text, and `Psych` then built a real regular expression from it and compiled the pattern. That happened before the registry checked whether the account owned the gem name, so any account with a push-capable API key could reach it. The account does not need a gem of its own.

On Ruby 4.0.9 the maintainers chained this with a memory-corruption bug in Ruby's regexp compiler and reached code execution in the upload worker, in local testing, not against the live service. The advisory does not say which of the regexp bugs the chain used. Those bugs are a separate Ruby release, fixed on 2026-11-18. On a Ruby build that is not vulnerable to that, compiling the pattern can still crash the worker or exhaust its memory.

The maintainers reviewed production telemetry and 29,100 gems published from 2026-10-05 through 2026-11-04 and found no direct evidence of exploitation. They also say the logs were not kept long enough, and upload payloads were not recorded, so an earlier attempt cannot be ruled out.

The hosted registry is already fixed. Gem users have nothing to install. A self-hosted checkout of the RubyGems.org software is fixed at commit `8b6fbba`, which landed on master on 2026-11-04, with the restricted loader in commit `465734ba` on 2026-11-15.

**CISA KEV:** Not applicable — no CVE is assigned, and KEV lists only CVEs. The maintainers report no direct evidence of exploitation. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Validator fix on master | 2026-11-04 13:09:35 UTC | Commit [`8b6fbba`](https://github.com/rubygems/rubygems.org/commit/8b6fbba682ee). Removes `!ruby/regexp` from the ignored tags. |
| Restricted loader on master | 2026-11-15 00:13:04 UTC | Commit [`465734ba`](https://github.com/rubygems/rubygems.org/commit/465734ba4bfa972d11711502092290786a015fe9). `safe_to_ruby`, and the 255-character cap on OIDC patterns. |
| **Public announcement** | **2026-11-26 04:20:43 UTC** | [GHSA-7h7w-m82c-x2xg][ghsa]. CVSS 4.0 9.0. No CVE. |
| **Last updated** | **2026-11-30 (America/New_York)** | New item. The hosted registry was already fixed when the advisory was published. |

## Detection

There is no version number to read on rubygems.org. The advisory says the hosted service is fixed, and gem users do not need to act.

A self-hosted deployment is the RubyGems.org application itself, not a gem you installed. `git merge-base --is-ancestor 8b6fbba682ee HEAD` answers whether the validator fix is in the checkout. The restricted loader is `465734ba4bfa`. A checkout you cannot read is unknown, not safe. The command changes no state.

The Ruby runtime flaw the chain depends on is fixed in **4.0.10, 3.4.13, and 3.3.14**, released 2026-11-18. Ruby 3.2 and older get no patch. That is a separate update, and it does not fix a registry that still accepts the tag.

## Remediation

1. On rubygems.org, do nothing to the registry. The maintainers say it is fixed.
2. A self-hosted deployment updates to a commit that contains `8b6fbba` and restarts the upload workers. Take `465734ba` as well: it is the restricted loader and the OIDC cap, and master has contained both since 2026-11-15.
3. Separately, move a Ruby runtime off 4.0.0 through 4.0.9, 3.4.0 through 3.4.12, and 3.3.13 and earlier on the 3.3 line, to **4.0.10, 3.4.13, or 3.3.14**. That closes the memory-corruption bugs. It is not a fix for this registry flaw.

The advisory names no rotation of API keys.

## Verification

- A self-hosted checkout contains commit `8b6fbba`, and the upload workers were restarted after the deploy.
- Do not push a gemspec carrying `!ruby/regexp` to test it.

## Compromise response

The maintainers found no direct evidence of exploitation in the window they could review, and they say an earlier attempt cannot be ruled out. A self-hosted registry that was running the old validator should treat a gem published by an account that should not have been able to publish it as untrusted, and should review the upload worker's host for a process the worker started. The advisory does not say an attacker who reached code execution could read published gems or publishing credentials.

## Sources

- [GHSA-7h7w-m82c-x2xg][ghsa] — RubyGems.org maintainers, published 2026-11-26 04:20:43 UTC. CVSS 4.0 9.0. No CVE. Hosted service fixed; self-hosted deployments update. No direct evidence of exploitation in 29,100 gems from 2026-10-05 through 2026-11-04.
- [Commit 8b6fbba](https://github.com/rubygems/rubygems.org/commit/8b6fbba682ee) — 2026-11-04 13:09:35 UTC. Drops `!ruby/regexp` from the ignored tags.
- [Commit 465734ba](https://github.com/rubygems/rubygems.org/commit/465734ba4bfa972d11711502092290786a015fe9) — 2026-11-15 00:13:04 UTC. Restricted YAML loader and the OIDC pattern cap. Master is ahead of it.
- [Ruby security advisory](https://www.ruby-lang.org/en/news/2026/11/18/multiple-vulnerabilities-in-regexp-and-string) — posted 2026-11-18. Seven regexp and string flaws, fixed in 4.0.10, 3.4.13, and 3.3.14. The RubyGems.org advisory does not name which one the chain used.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.27, checked 2026-11-30. This flaw has no CVE to list.

[ghsa]: https://github.com/rubygems/rubygems.org/security/advisories/GHSA-7h7w-m82c-x2xg
