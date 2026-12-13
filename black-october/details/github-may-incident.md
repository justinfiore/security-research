# GitHub: May internal-repository security incident

**Last updated:** 2026-12-13 (America/New_York)

[Main guide TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

GitHub says a malicious Nx Console Visual Studio Code extension release stole an employee's GitHub CLI OAuth token on 2026-05-18. The attacker used it and subsequently obtained credentials to copy about 4,300 GitHub-private internal repositories and run secret-extraction workflows in 11 internal repositories. GitHub says it found no evidence of access to customer enterprises, organizations, repositories, or the data in them. Its completed review found a limited amount of customer-provided operational and administrative information in GitHub-owned internal repositories, in some cases including personal information such as names and business contact details; GitHub notified affected enterprise customers on 2026-12-10.

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (UTC) | Notes and source |
|---|---|---|
| Token theft and first workflows | 2026-05-18 15:21 | Nx Console `nrwl.angular-console` 18.95.0 harvested an employee's GitHub CLI OAuth token. [GitHub update][update] |
| Automated detection | 2026-05-18 16:45 | Workflow-run deletions and archive downloads triggered detection, about 85 minutes after compromise. |
| Internal repository download | 2026-05-18 16:48–17:47 | Initial archive downloads; later activity brought the count to about 4,300 internal repositories. |
| Incident response engaged | 2026-05-18 17:58 | GitHub says the incident opened at 18:03. |
| Containment | 2026-05-23; time unknown | GitHub says the incident was contained; it also began rotating the GitHub Enterprise Server update-package signing key. |
| GHES administrator guidance | 2026-05-26; time unknown | GitHub published the instruction to rotate GPG public keys. [GitHub May update][may] |
| **Completed-review update and customer notification** | **2026-12-10; time unknown** | GitHub revised the repository count from about 3,800 to about 4,300 and says affected enterprise customers were notified. [GitHub update][update] |
| **Last updated** | **2026-12-13 (America/New_York)** | Added GitHub's names-and-business-contact-details qualification from its completed review. |

## Detection

1. An enterprise organization whose designated security contact received GitHub's direct notice is in the set where GitHub's review found customer-provided information associated with that account. GitHub says a contact that did not receive a notice was not identified in that review.
2. Administrators should inventory developer machines for Nx Console version 18.95.0. GitHub says this is the malicious release implicated in the initial token theft.
3. Review local development and identity-provider logs for use of credentials that were available on a machine with that release. GitHub's update does not publish customer-specific indicators or a way to inspect GitHub's copied internal data.
4. No notification and no local indicator do not prove that an organization was unaffected by unrelated phishing or another compromise.

## Remediation

1. Most customers need no action, according to GitHub. Follow the directions in a direct GitHub notification if one arrived.
2. GitHub Enterprise Server administrators should follow GitHub's May 26 guidance to rotate their instance's GPG public keys. GitHub rotated the corresponding update-package signing key.
3. If Nx Console 18.95.0 was installed, follow the Nx advisory and rotate credentials available to that machine. Removing the extension alone does not invalidate a copied token.
4. Do not use a customer repository, organization, or enterprise as a test target. GitHub says no customer-hosted data was accessed in this incident.

## Verification

- Verify that Nx Console 18.95.0 is absent from developer machines and that credentials reachable from a machine where it was installed have been rotated under the Nx advisory.
- For GitHub Enterprise Server, verify the replacement GPG public key is installed using GitHub's published procedure before retiring the prior key.
- An organization that received no GitHub notification should not treat that as a general clean bill of health; it is the result of GitHub's review of customer-provided information in its own internal repositories.

## Compromise response

An organization that finds Nx Console 18.95.0 on a developer endpoint should preserve relevant endpoint evidence, revoke credentials available to that endpoint, review their use, and reimage the endpoint as appropriate. For a direct GitHub notification, preserve it and work through the named support or security channel. GitHub's conclusion about customer-hosted data does not rule out a separate compromise of a customer endpoint that installed the malicious extension.

## Sources

- [GitHub, Update on the May 2026 GitHub security incident, 2026-12-10][update] — root cause, detailed UTC timeline, revised repository count, detection, containment, and affected-customer notification.
- [GitHub, Investigating unauthorized access to GitHub's internal repositories, updated 2026-05-26][may] — original public guidance for GitHub Enterprise Server administrators.
- [Nx Console advisory for version 18.95.0][nx] — remediation for installations of the malicious extension.

[update]: https://github.blog/security/update-on-the-may-2026-github-security-incident/
[may]: https://github.blog/security/investigating-unauthorized-access-to-githubs-internal-repositories/
[nx]: https://github.com/nrwl/nx-console/security/advisories/GHSA-c9j4-9m59-847w
