# FreeIPA: four flaws in the directory and in Samba

**Last updated:** 2026-12-02 (America/New_York)

[Main FreeIPA summary](../black-october-2026.md#freeipa-four-flaws-in-the-directory-and-in-samba) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

On 2026-11-30 Red Hat published four flaws in FreeIPA and the 389 Directory Server it ships. Red Hat is the CNA for each. None of the four CVE pages names a fixed FreeIPA package. Red Hat Enterprise Linux 8, 9, and 10 are listed Affected, with no erratum, except where a page says otherwise.

[CVE-2026-115422](https://www.cve.org/CVERecord?id=CVE-2026-115422) is the one Red Hat rates **CVSS 3.1 9.8 Critical** for an Identity Management deployment. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. Virtual List View builds its candidate list without checking who may read the attributes in the filter, then returns the count. On Identity Management, a Solaris-compatibility access rule lets an anonymous client use that count to recover Kerberos realm and principal key material and authenticate as the realm administrator. On a standalone 389 Directory Server, Red Hat says VLV is limited to authenticated users by default and scores that configuration **6.5 Medium**. RHSA-2026:105342, issued 2026-11-30 and rated Critical, fixes this CVE only on Red Hat Enterprise Linux 7 Extended Lifecycle Support, in `389-ds-base-1.3.11.1-16.el7_9`. The same advisory also fixes CVE-2026-78701, a connection-stall flaw Red Hat does not score on this page.

[CVE-2026-108122](https://www.cve.org/CVERecord?id=CVE-2026-108122) is **CVSS 3.1 9.8 Critical**, with the same vector. It applies only when NT hash generation was turned off, for example with `ipa config-mod --delattr='ipaconfigstring=AllowNThash'`, and Active Directory trust is installed on the same server. The next password change then stores an all-zero NT hash, and Samba accepts it. Someone who knows a username can authenticate over SMB with no password. A default deployment, and a deployment in FIPS mode, are outside it. Red Hat says the score is preliminary.

[CVE-2026-90958](https://www.cve.org/CVERecord?id=CVE-2026-90958) is **CVSS 3.1 9.1 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N`. SMB authentication does not increment the Kerberos lockout counter, so password guessing over SMB never locks the account. Active Directory trust has to be installed. It is not the default. Red Hat says the score is preliminary.

[CVE-2026-107934](https://www.cve.org/CVERecord?id=CVE-2026-107934) is **CVSS 3.1 9.1 Critical**. The vector is `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:H/A:H`. A host that can already change Kerberos principal attributes can add a name that differs from `admin@REALM` only by spaces. Uniqueness allows it. The KDC treats the spaces as insignificant and issues a ticket for the real administrator. Red Hat says there is no mitigation that meets its standards, and that the score is preliminary.

[CVE-2026-109159](https://www.cve.org/CVERecord?id=CVE-2026-109159) is **CVSS 3.1 8.2 High**, not Critical. The vector is `CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:C/C:H/I:H/A:N`. A principal that can add directory entries can create a service with unconstrained delegation outside the container the restriction was meant to cover, then collect another user's ticket. Red Hat Enterprise Linux 8, 9, and 10 are Affected with no erratum. Red Hat marks it Important, not Critical.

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
| **Public announcement** | **2026-11-30; time/TZ unknown** | Red Hat published the five CVE pages. No FreeIPA erratum is named. |

## Detection

There is no upstream version floor on these pages. Read the deployment, not a package version:

- Identity Management with the Solaris-compatibility VLV rule still granted to `ldap:///anyone` is the configuration Red Hat scores 9.8 for CVE-2026-115422. A standalone 389 Directory Server that already limits VLV to authenticated users is the 6.5 configuration.
- `ipa config-show` reports whether `AllowNThash` is set. CVE-2026-108122 needs that attribute removed and `ipa-adtrust-install` on the same server.
- CVE-2026-90958 needs Active Directory trust installed. A server without it has no SMB path for this flaw.
- CVE-2026-107934 needs an attacker who already controls a service principal. Red Hat says the default configuration is exploitable once that principal exists.
- RHEL 7 Extended Lifecycle Support is fixed for CVE-2026-115422 at `389-ds-base-1.3.11.1-16.el7_9`. That package does not fix the FreeIPA flaws.

## Remediation

1. On RHEL 10, install `ipa-4.13.4-1.el10_3.2` from [RHSA-2026:105882](https://access.redhat.com/errata/RHSA-2026:105882), issued 2026-12-01. It fixes CVE-2026-107934, CVE-2026-108122, CVE-2026-90958, and CVE-2026-109159. It does not fix CVE-2026-115422. RHEL 8 and RHEL 9 still have no `ipa` erratum for these.
2. For CVE-2026-115422, Red Hat says to change the VLV feature ACI from `ldap:///anyone` to `ldap:///all` until the backend fix exists, and to restrict LDAP reachability. On RHEL 7 Extended Lifecycle Support only, install `389-ds-base-1.3.11.1-16.el7_9` from RHSA-2026:105342.
3. For CVE-2026-108122, turn NT hashes back on with `ipa config-mod --setattr='ipaconfigstring=AllowNThash'` and force a password reset. Re-enabling the setting does not correct a hash that is already zero. Until then, limit TCP 139 and 445 to hosts that need the trust. A default deployment, and FIPS mode, are outside it.
4. For CVE-2026-90958, remove Active Directory trust if the server does not need it. Restricting SMB to trusted hosts reduces exposure and does not close the lockout gap.
5. For CVE-2026-107934, Red Hat says no mitigation meets its standards.
6. For CVE-2026-109159, review who can add directory entries, and restrict unconstrained delegation on computer accounts.

## Verification

- The VLV ACI no longer grants anonymous clients, or the RHEL 7 package is `389-ds-base-1.3.11.1-16.el7_9` or later.
- `AllowNThash` is set again on a server that also has Active Directory trust, and affected accounts have a new password.
- Do not send a VLV search or an SMB authentication to test these.

## Compromise response

Closing the VLV count does not revoke a key already recovered. Red Hat says to plan key rotation if exploitation of CVE-2026-115422 cannot be ruled out. A zeroed NT hash stays until that account's password changes. These pages name no indicator of either.

## Sources

- [CVE-2026-115422](https://access.redhat.com/security/cve/CVE-2026-115422) — Red Hat, CVSS 3.1 9.8 on Identity Management, 6.5 on standalone 389-ds. Dave Aitel (OpenAI) reported it. VLV ACI mitigation.
- [RHSA-2026:105342](https://access.redhat.com/errata/RHSA-2026:105342) — issued 2026-11-30, Critical. RHEL 7 ELS only. `389-ds-base-1.3.11.1-16.el7_9`. Also CVE-2026-78701.
- [CVE-2026-108122](https://access.redhat.com/security/cve/CVE-2026-108122) — Red Hat, CVSS 3.1 9.8, score preliminary. NT hash generation disabled and AD trust on the same server. François Cami (Red Hat).
- [CVE-2026-90958](https://access.redhat.com/security/cve/CVE-2026-90958) — Red Hat, CVSS 3.1 9.1, score preliminary. SMB lockout bypass when AD trust is installed. Vladislav Plyatsok (rd01f).
- [CVE-2026-107934](https://access.redhat.com/security/cve/CVE-2026-107934) — Red Hat, CVSS 3.1 9.1, score preliminary. Whitespace in a principal name. No mitigation.
- [CVE-2026-109159](https://access.redhat.com/security/cve/CVE-2026-109159) — Red Hat, CVSS 3.1 8.2, Important. Unconstrained delegation. RHEL 8, 9, and 10 Affected with no erratum. Public 2026-11-30.
- [CISA KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) — catalog 2026.11.30, checked 2026-12-01. None of the five is listed.
