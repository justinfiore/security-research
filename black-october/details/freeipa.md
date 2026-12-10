# FreeIPA: four flaws in the directory and in Samba

**Last updated:** 2026-12-10 (America/New_York)

[Main FreeIPA summary](../black-october-2026.md#freeipa-four-flaws-in-the-directory-and-in-samba) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-30 Red Hat published flaws in FreeIPA and the 389 Directory Server it ships. Red Hat is the CNA. Separate `ipa` and `389-ds-base` updates address different flaws; match the package to the RHEL release and support stream.

[CVE-2026-115422](https://www.cve.org/CVERecord?id=CVE-2026-115422) is the one Red Hat rates **CVSS 3.1 9.8 Critical** for an Identity Management deployment. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. Virtual List View builds its candidate list without checking who may read the attributes in the filter, then returns the count. On Identity Management, a Solaris-compatibility access rule lets an anonymous client use that count to recover Kerberos realm and principal key material and authenticate as the realm administrator. On a standalone 389 Directory Server, Red Hat says VLV is limited to authenticated users by default and scores that configuration **6.5 Medium**. Red Hat issued separate `389-ds-base` fixes on 2026-11-30 for RHEL 7 ELS, 8, 9 and 10; see Remediation for the branch-specific packages. These are not the `ipa` fixes below.

[CVE-2026-108122](https://www.cve.org/CVERecord?id=CVE-2026-108122) is **CVSS 3.1 9.8 Critical**, with the same vector. It applies only when NT hash generation was turned off, for example with `ipa config-mod --delattr='ipaconfigstring=AllowNThash'`, and Active Directory trust is installed on the same server. The next password change then stores an all-zero NT hash, and Samba accepts it. Someone who knows a username can authenticate over SMB with no password. A default deployment, and a deployment in FIPS mode, are outside it. Red Hat says the score is preliminary.

[CVE-2026-90958](https://www.cve.org/CVERecord?id=CVE-2026-90958) is **CVSS 3.1 9.1 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N`. SMB authentication does not increment the Kerberos lockout counter, so password guessing over SMB never locks the account. Active Directory trust has to be installed. It is not the default. Red Hat says the score is preliminary.

[CVE-2026-107934](https://www.cve.org/CVERecord?id=CVE-2026-107934) is **CVSS 3.1 9.1 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:H/A:H`. A host that can already change Kerberos principal attributes can add a name that differs from `admin@REALM` only by spaces. Uniqueness allows it. The KDC treats the spaces as insignificant and issues a ticket for the real administrator. Red Hat says there is no mitigation that meets its standards, and that the score is preliminary.

[CVE-2026-109159](https://www.cve.org/CVERecord?id=CVE-2026-109159) is **CVSS 3.1 8.2 High**, not Critical. The vector is `CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:C/C:H/I:H/A:N`. A principal that can add directory entries can create a service with unconstrained delegation outside the container the restriction was meant to cover, then collect another user's ticket. Red Hat marks it Important, not Critical. RHEL 9 and 10 `ipa` fixes are listed below; RHEL 8 `ipa` fix availability is unconfirmed.

**CISA KEV:** Not listed (catalog 2026.11.30, checked 2026-12-01) for CVE-2026-115422, CVE-2026-108122, CVE-2026-90958, CVE-2026-107934, or CVE-2026-109159. Red Hat does not report exploitation. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| RHEL 7 erratum | 2026-11-30; time unknown | RHSA-2026:105342. `389-ds-base-1.3.11.1-16.el7_9`. CVE-2026-115422 and CVE-2026-78701. [Erratum](https://access.redhat.com/errata/RHSA-2026:105342) |
| **Public announcement** | **2026-11-30; time/TZ unknown** | Red Hat published the five CVE pages. |
| 389-ds fixes | 2026-11-30; time/TZ unknown | CVE-2026-115422: RHEL 8 [RHSA-2026:105341](https://access.redhat.com/errata/RHSA-2026:105341), RHEL 9 [RHSA-2026:105344](https://access.redhat.com/errata/RHSA-2026:105344), RHEL 10 [RHSA-2026:105345](https://access.redhat.com/errata/RHSA-2026:105345). |
| `ipa` fixes | 2026-12-01; time/TZ unknown | CVE-2026-107934, CVE-2026-108122, CVE-2026-90958 and CVE-2026-109159: RHEL 9 [RHSA-2026:105881](https://access.redhat.com/errata/RHSA-2026:105881), 9.8 EUS [RHSA-2026:105883](https://access.redhat.com/errata/RHSA-2026:105883), RHEL 10 [RHSA-2026:105882](https://access.redhat.com/errata/RHSA-2026:105882), 10.2 EUS [RHSA-2026:105884](https://access.redhat.com/errata/RHSA-2026:105884). |

## Detection

Inventory the RHEL branch and installed packages as well as the deployment conditions:

- Identity Management with the Solaris-compatibility VLV rule still granted to `ldap:///anyone` is the configuration Red Hat scores 9.8 for CVE-2026-115422. A standalone 389 Directory Server that already limits VLV to authenticated users is the 6.5 configuration.
- `ipa config-show` reports whether `AllowNThash` is set. CVE-2026-108122 needs that attribute removed and `ipa-adtrust-install` on the same server.
- CVE-2026-90958 needs Active Directory trust installed. A server without it has no SMB path for this flaw.
- CVE-2026-107934 needs an attacker who already controls a service principal. Red Hat says the default configuration is exploitable once that principal exists.
- Compare `ipa-server` and `389-ds-base` versions with the appropriate branch-specific errata below; a fix for one component does not establish a fix for the other.

## Remediation

1. For CVE-2026-107934, CVE-2026-108122, CVE-2026-90958 and CVE-2026-109159, install the applicable `ipa` update issued 2026-12-01: RHEL 9 `ipa-4.13.4-1.el9_9.2` ([RHSA-2026:105881](https://access.redhat.com/errata/RHSA-2026:105881)); RHEL 9.8 EUS `ipa-4.13.4-1.el9_8.2` ([RHSA-2026:105883](https://access.redhat.com/errata/RHSA-2026:105883)); RHEL 10 `ipa-4.13.4-1.el10_3.2` ([RHSA-2026:105882](https://access.redhat.com/errata/RHSA-2026:105882)); or RHEL 10.2 EUS `ipa-4.13.4-1.el10_2.2` ([RHSA-2026:105884](https://access.redhat.com/errata/RHSA-2026:105884)). These advisories do not list CVE-2026-115422. RHEL 8 `ipa` fix availability is unconfirmed; do not infer it from the 389-ds update.
2. For CVE-2026-115422, install the applicable 2026-11-30 `389-ds-base` update: RHEL 7 ELS `1.3.11.1-16.el7_9` ([RHSA-2026:105342](https://access.redhat.com/errata/RHSA-2026:105342)); RHEL 8 `389-ds:1.4` module `1.4.3.39-30.module+el8.10.0+25337+b5e4500a` ([RHSA-2026:105341](https://access.redhat.com/errata/RHSA-2026:105341)); RHEL 9 `2.9.0-6.el9_9` ([RHSA-2026:105344](https://access.redhat.com/errata/RHSA-2026:105344)); or RHEL 10 `3.3.0-6.el10_3` ([RHSA-2026:105345](https://access.redhat.com/errata/RHSA-2026:105345)). Other support-stream fixes are unconfirmed here. Red Hat recommends restricting LDAP reachability and, after compatibility review, changing the VLV feature ACI from `ldap:///anyone` to `ldap:///all` pending a backend fix.
3. For CVE-2026-108122, turn NT hashes back on with `ipa config-mod --setattr='ipaconfigstring=AllowNThash'` and force a password reset. Re-enabling the setting does not correct a hash that is already zero. Until then, limit TCP 139 and 445 to hosts that need the trust. A default deployment, and FIPS mode, are outside it.
4. For CVE-2026-90958, remove Active Directory trust if the server does not need it. Restricting SMB to trusted hosts reduces exposure and does not close the lockout gap.
5. For CVE-2026-107934, Red Hat says no mitigation meets its standards.
6. For CVE-2026-109159, review who can add directory entries, and restrict unconstrained delegation on computer accounts.

## Verification

- Check `rpm -q ipa-server 389-ds-base` against the advisory for the installed RHEL branch and support stream; do not compare versions across streams. Verify the running services have picked up the updates.
- If using the VLV mitigation, verify that the ACI no longer grants anonymous clients.
- `AllowNThash` is set again on a server that also has Active Directory trust, and affected accounts have a new password.
- Do not send a VLV search or an SMB authentication to test these.

## Compromise response

Closing the VLV count does not revoke a key already recovered. Red Hat says to plan key rotation if exploitation of CVE-2026-115422 cannot be ruled out. A zeroed NT hash stays until that account's password changes. These pages name no indicator of either.

## Sources

- [CVE-2026-115422](https://access.redhat.com/security/cve/CVE-2026-115422) — Red Hat, CVSS 3.1 9.8 on Identity Management, 6.5 on standalone 389-ds. Dave Aitel (OpenAI) reported it. VLV ACI mitigation.
- [RHSA-2026:105342](https://access.redhat.com/errata/RHSA-2026:105342) — issued 2026-11-30, Critical. RHEL 7 ELS only. `389-ds-base-1.3.11.1-16.el7_9`. Also CVE-2026-78701.
- [RHSA-2026:105341](https://access.redhat.com/errata/RHSA-2026:105341), [105344](https://access.redhat.com/errata/RHSA-2026:105344), [105345](https://access.redhat.com/errata/RHSA-2026:105345) — issued 2026-11-30; RHEL 8, 9 and 10 `389-ds-base` fixes for CVE-2026-115422, respectively.
- [RHSA-2026:105881](https://access.redhat.com/errata/RHSA-2026:105881) and [105883](https://access.redhat.com/errata/RHSA-2026:105883) — issued 2026-12-01; RHEL 9 and 9.8 EUS `ipa` updates, respectively.
- [RHSA-2026:105882](https://access.redhat.com/errata/RHSA-2026:105882) and [105884](https://access.redhat.com/errata/RHSA-2026:105884) — issued 2026-12-01; RHEL 10 and 10.2 EUS `ipa` updates, respectively.
- [CVE-2026-108122](https://access.redhat.com/security/cve/CVE-2026-108122) — Red Hat, CVSS 3.1 9.8, score preliminary. NT hash generation disabled and AD trust on the same server. François Cami (Red Hat).
- [CVE-2026-90958](https://access.redhat.com/security/cve/CVE-2026-90958) — Red Hat, CVSS 3.1 9.1, score preliminary. SMB lockout bypass when AD trust is installed. Vladislav Plyatsok (rd01f).
- [CVE-2026-107934](https://access.redhat.com/security/cve/CVE-2026-107934) — Red Hat, CVSS 3.1 9.1, score preliminary. Whitespace in a principal name. No mitigation.
- [CVE-2026-109159](https://access.redhat.com/security/cve/CVE-2026-109159) — Red Hat, CVSS 3.1 8.2, Important. Unconstrained delegation. Public 2026-11-30.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, checked 2026-12-01. None of the five is listed.
