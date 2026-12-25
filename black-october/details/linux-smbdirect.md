# Linux kernel: an SMB Direct connection is used after it is freed

**Last updated:** 2026-12-25 (America/New_York)

[Main summary](../black-october-2026.md#linux-kernel-an-smb-direct-connection-is-used-after-it-is-freed) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

kernel.org published [CVE-2026-146269](https://www.cve.org/CVERecord?id=CVE-2026-146269) on 2026-12-22 and scored it CVSS 3.1 9.8 Critical. The vector is `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`. NVD has not added a score of its own. An SMB client that mounts a share over SMB Direct, which is SMB over RDMA, uses the connection after another path has freed it. The record says the code is present from 7.1. A kernel older than that is outside it. The record does not report exploitation in the wild. This is not the [SMB reply flaw scored on December 19](linux-scored-december-19.md).

**CISA KEV:** Not listed (catalog 2026.12.23, checked 2026-12-25). Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [What it needs](#what-it-needs)
- [Timeline](#timeline)
- [Detection](#detection)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## What it needs

kernel.org is the CNA. Red Hat scores the same flaw lower, and that score is in [Remediation](#remediation).

The client registers a memory region, reads the SMB Direct parameters, or prints the debug proc file, and it does that through `server->smbd_conn` with no lock and no reference. At the same time `cifs_abort_connection()` can destroy that connection and free the socket. The CNA says the registration path now takes a reference under `server->srv_lock`.

The record marks 7.1 affected and names one fixed release, 7.3.10. It names no 6.12, 6.6, or 6.1 tag. A distribution can still backport the code, so the version number is not a verdict on its own.

## Timeline

| Event | Date and time (timezone) | Notes |
|---|---|---|
| **Record published** | **2026-12-22 13:44:48 UTC** | kernel.org CNA. Scored 9.8 at publication. Updated 2026-12-23. |
| Upstream fixed tag | 7.3.10 | The CNA's unaffected line. A tag is not a distribution package. |
| Debian | Tracker read 2026-12-25 | sid `linux` 7.3.11-1 is fixed. forky 7.3.9-1 is vulnerable. bookworm and trixie are marked not affected. |
| **Last updated** | **2026-12-25 (America/New_York)** | New item. |

## Detection

1. Record the running kernel with `uname -r`. An installed package that is not the booted kernel is not the fix.
2. A stock kernel older than 7.1 never contained the code. Confirm that with the vendor page, because a backported SMB Direct stack would change the answer.
3. The flaw fires only when the client mounts SMB over RDMA. `mount` showing `cifs` with `rdma`, or `lsmod` showing `cifs_rdma` or `smbdirect`, is that path. An SMB mount over TCP is outside it.
4. A kernel changelog that names a different SMB CVE does not prove this one is present.

No public proof of concept was found. Do not send SMB traffic to test it.

## Remediation

Install a distribution kernel that names CVE-2026-146269 and reboot into it. Installing the package does not fix a running host.

| Distribution | Status checked 2026-12-25 | What to install |
|---|---|---|
| Debian | sid `linux` 7.3.11-1 is fixed. forky 7.3.9-1 is vulnerable. bookworm, bookworm security 6.1.195-1, trixie 6.12.117-1, and trixie security 6.12.122-1 are marked fixed because the vulnerable code is not present. | sid: 7.3.11-1, then reboot. forky: no package yet. |
| Ubuntu | Not opened. | Unknown. |
| Red Hat | No erratum. Red Hat scores it CVSS 3.1 7.5 Important. RHEL 10 is Fix deferred. RHEL 6, 7, 8, and 9 are Not affected. Fix deferred is not a fix. | No package. |
| SUSE | Not opened. | Unknown. |
| Amazon Linux | Not opened. | Unknown. |

## Verification

- After reboot, `uname -r` matches the build named in the advisory.
- A forky host still on 7.3.9-1 has not picked up the fix.
- A bookworm or trixie host is outside the flaw only if its vendor page still says the code is not present.
- Do not use a proof of concept as the check.

## Compromise response

No compromise indicators were published. A kernel oops that names `smbd_register_mr` or `smbd_get_parameters` is a reason to keep the crash dump, not proof of an attack. Rebooting into a fixed kernel does not remove persistence.

## Sources

- [CVE-2026-146269](https://www.cve.org/CVERecord?id=CVE-2026-146269), kernel.org CNA, published 2026-12-22 13:44:48 UTC, updated 2026-12-23. The score, the prerequisite, and the 7.1 and 7.3.10 version lines are taken from that record.
- [Debian security tracker](https://security-tracker.debian.org/tracker/CVE-2026-146269), read 2026-12-25.
- Red Hat security-data API, read 2026-12-25. Score 7.5. No erratum.
- [CISA KEV feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog 2026.12.23, checked 2026-12-25.
