# kaniko: layer digests are not verified on extraction

**Last updated:** 2026-12-12 (America/New_York)

[Main kaniko summary](../black-october-2026.md#kaniko-azure-token-sent-to-a-lookalike-registry) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Chainguard's kaniko fork through **1.25.24** extracts image layers without verifying that their bytes match the layer digest. A malicious or compromised registry, mirror, pull-through cache, proxy, or blob-serving CDN can substitute a layer and kaniko builds on it without an error, including when the image reference is pinned by digest. The substituted files enter the build root filesystem and `RUN` instructions execute them with the build's access. The output image still names the genuine base-layer digests, so later digest checks do not reveal the substituted files. Chainguard rates [GHSA-9jq3-36jq-7mh4][ghsa] **CVSS 3.1 7.4 High** (`AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N`; CWE-354). No CVE is assigned.

This affects layers from `FROM`, `COPY --from=<image>`, and cache layers pulled from `--cache-repo`. Image-digest pinning protects the manifest kaniko receives, not the layers named by that manifest. A corrupt layer that still decompresses can also be accepted.

**CISA KEV:** Not listed (catalog 2026.12.09, checked 2026-12-12). The advisory does not report in-the-wild use. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Private report | Unknown | Martin Zihlmann (osscontainertools). [Advisory][ghsa] |
| Fix released | 2026-11-30 23:30 UTC | Tag v1.25.25 makes a digest mismatch fail the build. [Release][rel] |
| Public advisory | 2026-12-01 21:51 UTC | GHSA-9jq3-36jq-7mh4, High 7.4. [Advisory][ghsa] |

## Detection

1. Read the version of the executor and warmer that actually run. `executor version`, the image tag and digest, or the Go module `github.com/chainguard-dev/kaniko` can establish it. **1.25.24 or earlier** is affected. A build that vendors an older executor remains affected even if a module line appears newer.
2. Inventory each source that can provide a layer: `FROM` images, external images in `COPY --from`, and `--cache-repo`. Record registry mirrors and mappings, pull-through caches, HTTP proxies, and registries that redirect blob downloads to object storage or a CDN.
3. Prioritize builds where a source on that path could return different bytes: an untrusted or shared cache or mirror, a registry account or CDN that could be compromised, or a path using an insecure registry or TLS-verification bypass. A digest-pinned base image is still in scope.

## Remediation

1. Rebuild the executor and warmer from **v1.25.25 or later**. If you import the module, set `github.com/chainguard-dev/kaniko` to v1.25.25 or later. This repository publishes no binaries or images for the fix. [Release][rel]
2. Until the rebuilt components are deployed, pull base, multi-stage, and cache images directly over HTTPS from registries you trust. Do not use untrusted mirrors, pull-through caches, or proxies, and do not use `--insecure`, `--insecure-pull`, `--insecure-registry`, `--skip-tls-verify`, `--skip-tls-verify-pull`, or `--skip-tls-verify-registry` for a layer source. These steps narrow exposure; they do not close the flaw.
3. Do not set `--image-fs-extract-retry` when running kaniko directly on a host. The fix cleans the root filesystem before retrying an extraction; if kaniko mistakes that host for a container, a failed extraction can delete host-root files that are not mounts or ignored paths. [Fix][fix]

## Verification

- The running executor and warmer report **1.25.25 or later**.
- Build a known-good Dockerfile with a trusted base image and confirm it completes. Do not deliberately corrupt a layer in a production build to test the failure path.
- Confirm cache, mirror, and registry configuration uses the approved direct HTTPS paths and has no insecure or TLS-skip pull option.

## Compromise response

Treat every image produced by an affected build that used an untrusted layer path as potentially modified. The advisory does not provide an indicator that distinguishes a substituted layer from a genuine one after the fact.

- Preserve build logs, image manifests, registry and cache access logs, and CI job metadata before rebuilding or deleting artifacts.
- Rebuild suspect images from verified source and trusted registries after upgrading. Replace deployed images rather than retagging the old output.
- Investigate the build runner, CI credentials, and systems reachable from the build for the period in scope. Rotate credentials or secrets available to a potentially compromised build according to incident-response findings.

## Sources

- [GHSA-9jq3-36jq-7mh4][ghsa] — Chainguard, CVSS 3.1 7.4 High, published 2026-12-01. Affected through 1.25.24; fixed in 1.25.25.
- [v1.25.25][rel] — published 2026-11-30 23:30 UTC; release note says a layer whose bytes do not match its digest now fails the build.
- [Fix #572][fix] — reads each layer to the end so the layer size, digest, and compression checks execute; documents behaviour changes and retry cleanup.
- [CISA KEV JSON feed][kev] — catalog 2026.12.09, released 2026-12-09T20:16:27.4496Z, checked 2026-12-12. Not listed.

[ghsa]: https://github.com/chainguard-forks/kaniko/security/advisories/GHSA-9jq3-36jq-7mh4
[rel]: https://github.com/chainguard-forks/kaniko/releases/tag/v1.25.25
[fix]: https://github.com/chainguard-forks/kaniko/pull/572
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
