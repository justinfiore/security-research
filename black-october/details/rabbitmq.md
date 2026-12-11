# RabbitMQ: the management login mints a token for anyone who asks

**Last updated:** 2026-12-11 (America/New_York)

[Main guide](../black-october-2026.md#rabbitmq-the-management-login-mints-a-token-for-anyone-who-asks)

The RabbitMQ project rates [GHSA-cfvg-5q96-8mhm][ghsa] **Critical, CVSS 4.0 9.1**. The vector is `CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`. Attack requirements are Present. [CVE-2026-144233][cve], published 2026-12-03, has CVSS 3.1 7.4. The weakness is CWE-306, missing authentication for a critical function.

The management plugin proxies the OAuth 2 token request for the management login. On the affected releases that proxy answers a caller who never authenticated, appends the broker's stored client secret when the caller did not send one, and forwards the requested scope unchanged. A request with no credentials can therefore come back with a token signed by the identity provider. What that token can do is what the provider grants the broker's own client. The project's reference setups grant that client administrator scopes, and the advisory treats that as the documented setup, not a misconfiguration.

The same token is accepted by the management API and, placed in the SASL PLAIN password, by the AMQP 0-9-1 listener. Audience checks resolve a resource server and are not bound to the port the token arrived on, so a token minted against the management port reaches queues and messages on every virtual host.

A deployment is exposed only when OAuth 2 is enabled for the management plugin, `management.oauth_client_secret` is set, and an untrusted client can reach the management port. A broker with no client secret, or whose management port is not reachable, is outside it. RabbitMQ 4.1 and earlier do not contain this proxy. The proxy arrived in 4.3.3 and was also released on the 4.2 line from 4.2.9.

The project does not report exploitation. The reporter, shanz0ng, demonstrated it on the official `rabbitmq:4.4.0-management` image: a token with no credentials, an administrator tag on `/api/whoami`, a new administrator user, and AMQP operations with the same token.

The same day's release also fixes [GHSA-c22p-g5xq-x5jm](https://github.com/rabbitmq/rabbitmq-server/security/advisories/GHSA-c22p-g5xq-x5jm), which the project rates CVSS 4.0 7.6 High. The management API accepts a `text/plain` body on a state-changing request that the browser will send cross-origin, authenticated with cached HTTP Basic credentials. A page the operator opens can publish or consume within that operator's permissions. That one reaches 4.1 and 3.13 as well. Four more advisories published the same minute are below 7.0 and are named in the sources.

**CISA KEV:** CVE-2026-144233 is not listed. The project does not report exploitation. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Fix merged | 2026-10-22 00:16:03 UTC | PR [#17937](https://github.com/rabbitmq/rabbitmq-server/pull/17937). The proxy then accepts only `authorization_code` and `refresh_token`. |
| **Fix released** | **2026-11-16** | [4.4.1](https://github.com/rabbitmq/rabbitmq-server/releases/tag/v4.4.1) at 20:08:31 UTC and [4.3.8](https://github.com/rabbitmq/rabbitmq-server/releases/tag/v4.3.8) at 19:45 UTC. The release notes do not name the advisory. |
| **Public announcement** | **2026-11-27 07:04:01 UTC** | [GHSA-cfvg-5q96-8mhm][ghsa]. CVSS 4.0 9.1. The other five advisories are the same minute. |
| **CVE published** | **2026-12-03** | [CVE-2026-144233][cve], CVSS 3.1 7.4. |
| **Last updated** | **2026-12-11 (America/New_York)** | Added the CVE and confirmed KEV does not list it. |

## Detection

Read `rabbitmqctl version`, or the image tag, on every broker. A cluster can mix versions; check each node.

| Line | Token proxy | Fixed release | Community support |
|---|---|---|---|
| 4.4 | 4.4.0 | 4.4.1 | Through 2027-07-31 |
| 4.3 | 4.3.3 through 4.3.7 | 4.3.8 | Through 2027-01-31 |
| 4.2 | 4.2.9 | 4.2.13, not a community release | Ended 2026-07-31 |
| 4.1 and earlier | Not present | Not affected by this flaw | 4.1 ended 2026-01-31 |

The proxy is reachable only when `management.oauth_enabled` is true and `management.oauth_client_secret` is set. A broker that authenticates the management UI with the internal database is outside this flaw. The CSRF flaw is not: it applies wherever the management API is enabled, including 4.1 and 3.13, and those community lines ended on 2026-01-31 and 2024-09-30.

A version you cannot read is unknown, not safe. Reading the version changes no state.

## Remediation

1. On 4.4, upgrade to **4.4.1 or later** and restart the node. On 4.3, upgrade to **4.3.8 or later**. The [release table](https://www.rabbitmq.com/release-information) is the vendor's list.
2. On 4.2, community support ended 2026-07-31 and the newest community tag is 4.2.9, which is affected. The advisory names **4.2.13** as the fix, and that build is not in the community repository. Move the broker to 4.3.8 or 4.4.1. A commercial support contract is the other path to 4.2.13; this guide did not read the Broadcom portal.
3. A broker that cannot move yet removes `management.oauth_client_secret`, or puts authentication in front of the management port (15672 by default). The project says some identity providers need that secret for login or token refresh, so removing it can break those flows. Restart after the change. Neither step fixes the CSRF flaw.
4. The CSRF fix is in the same 4.4.1 and 4.3.8 builds, and the advisory also names 4.2.13, 4.1.18, and 3.13.22. The release table's newest community builds on 4.1 and 3.13 are 4.1.8 and 3.13.7, so those two lines have no community build that contains it. Move them.

Tanzu RabbitMQ and Tanzu RabbitMQ on Kubernetes carry the same proxy in 4.2.9 through 4.2.12, 4.3.3 through 4.3.7, and 4.4.0, including the `+hotfix.1` builds. [TNZ-2026-1245](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39853) lists 4.2.13, 4.3.8, and 4.4.1.

The upgrade does not delete an administrator the old proxy already created.

## Verification

- `rabbitmqctl version` on every node is 4.4.1 or later, or 4.3.8 or later, and the node was restarted after the install.
- Do not POST to the token proxy to test it.

## Compromise response

The project does not report exploitation. On a broker that was exposed, list users created or retagged after 2026-07-20, when 4.3.3 and 4.2.9 shipped, and remove any that the operator did not create. A token minted before the upgrade keeps working until it expires, so restarting is not enough on its own if the identity provider's tokens are long-lived: revoke them at the provider. Messages published in that window are not distinguishable from legitimate ones by the broker.

## Sources

- [GHSA-cfvg-5q96-8mhm][ghsa] — RabbitMQ project, published 2026-11-27 07:04:01 UTC. CVSS 4.0 9.1. Affected: 4.4.0, 4.3.3 through 4.3.7, 4.2.9 through 4.2.12. Fixed in 4.4.1, 4.3.8, and 4.2.13. No exploitation statement.
- [CVE-2026-144233][cve] — published 2026-12-03. CVSS 3.1 7.4.
- [GHSA-c22p-g5xq-x5jm](https://github.com/rabbitmq/rabbitmq-server/security/advisories/GHSA-c22p-g5xq-x5jm) — same publisher, 2026-11-27 07:04:04 UTC. CVSS 4.0 7.6. Fixed in 4.4.1, 4.3.8, 4.2.13, 4.1.18, and 3.13.22.
- [PR #17937](https://github.com/rabbitmq/rabbitmq-server/pull/17937) — merged 2026-10-22 00:16:03 UTC.
- [RabbitMQ 4.4.1](https://github.com/rabbitmq/rabbitmq-server/releases/tag/v4.4.1) — published 2026-11-16 20:08:31 UTC. [4.3.8](https://github.com/rabbitmq/rabbitmq-server/releases/tag/v4.3.8) is 19:45 UTC the same day. The community tag list has no 4.2.13, 4.1.18, or 3.13.22.
- [Release information](https://www.rabbitmq.com/release-information) — community support for 4.2 ended 2026-07-31, for 4.1 on 2026-01-31, and for 3.13 on 2024-09-30. The newest community builds listed there are 4.2.9, 4.1.8, and 3.13.7.
- [TNZ-2026-1245](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39853) — Broadcom, issued 2026-11-27. Critical, CVSS 4.0 9.1, the project's score. Tanzu RabbitMQ fixed in 4.2.13, 4.3.8, and 4.4.1.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — checked 2026-12-11. CVE-2026-144233 is not listed.

[ghsa]: https://github.com/rabbitmq/rabbitmq-server/security/advisories/GHSA-cfvg-5q96-8mhm
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-144233
