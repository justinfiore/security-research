# HyperSpy: opening a data file runs Python

**Last updated:** 2026-12-12 (America/New_York)

[Main HyperSpy summary](../black-october-2026.md#hyperspy-opening-a-data-file-runs-python) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**The HyperSpy project rates three flaws CVSS 3.1 7.8 High, and the file reader it depends on a fourth at the same score.** All four run Python as the person who opens the file. A sixth, [GHSA-mrrq-95vq-f2hv][xss], is higher: the project rates it **CVSS 3.1 8.6**, and GitHub's score on the same advisory is **CVSS 4.0 8.4**. A component name or a signal title stored in the file is written into the notebook page as HTML. Displaying that file in a Jupyter notebook that renders the current session's HTML as live markup runs the script, and the advisory says that script can then run Python on the kernel. JupyterLab sanitizes the same output and shows it as text. No CVE is assigned. [GHSA-632c-gw75-99r3][expr] evaluates a mathematical expression stored in an `.hspy` or `.zspy` file with `sympy.sympify()`, which uses Python `eval()`. Opening the file with `hs.load()` is enough, including with lazy loading. [GHSA-j975-x368-3hrr][pickle] unpickles a stored model with `cloudpickle` when that model is restored. [GHSA-9wjw-mpmw-qph4][npz] loads a learning-results `.npz` with NumPy pickle support on. [GHSA-98rv-6jxj-5fxr][zspy], in RosettaSciIO, runs a Pickle codec declared inside a ZSPY file during an ordinary `file_reader()` call. A fifth advisory, [GHSA-5p52-6h39-38rr][dos], is Medium, CVSS 3.1 5.5: a crafted file can replace an attribute method and break the process until it restarts. That one does not run code.

**2.6.0 is on PyPI.** The project published it at 15:18 UTC on November 27, and PyPI lists 2.6.0 as the current release. The code-execution advisories, including the HTML display flaw, say 2.6.0 is the patched release. RosettaSciIO **0.16.0**, published November 26, is the reader fix, and the expression advisory says upgrading HyperSpy alone does not close that path. HyperSpy 1.x is end of life and gets no backport.

**CISA SSVC / KEV:** CISA's coordinator assessment for **CVE-2026-138117** is **Exploitation: PoC; Automatable: no; Technical Impact: total** (recorded December 1). This is an assessment of a public proof of concept, not evidence of in-the-wild exploitation. CISA has not published an SSVC assessment in the CVE record for **CVE-2026-138118**. Neither CVE is in CISA's current KEV catalog. The HTML display advisory still has no CVE. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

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
| Expression reported privately | 2026-11-10; time/TZ unknown | Stored model expressions. [GHSA-632c-gw75-99r3][expr] |
| Functional-axis route reported | 2026-11-13; time/TZ unknown | Public issue 3699. Same advisory. |
| Cloudpickle sinks reported | 2026-11-13 and 2026-11-18; time/TZ unknown | [GHSA-j975-x368-3hrr][pickle] |
| RosettaSciIO advisory | 2026-11-25 16:59:43 UTC | ZSPY Pickle codec. Fixed in 0.16.0. [GHSA-98rv-6jxj-5fxr][zspy] |
| HTML display reported privately | 2026-11-26; time/TZ unknown | Component name and signal title. [GHSA-mrrq-95vq-f2hv][xss] |
| HTML display advisory | 2026-11-27 11:50:29 UTC | CVSS 3.1 8.6, GitHub CVSS 4.0 8.4. No CVE. Same advisory. |
| Four HyperSpy advisories | 2026-11-27 16:31 UTC | Three High, one Medium. [Expression][expr], [cloudpickle][pickle], [NPZ][npz], [attribute pollution][dos] |
| HyperSpy 2.6.0 | 2026-11-27 15:18:53 UTC | GitHub release. PyPI lists 2.6.0 as current. [Release][rel] |
| CVE records | 2026-11-28 | VulnCheck published CVE-2026-138117 and CVE-2026-138118. The project's advisories still say no CVE. |
| CISA SSVC | 2026-12-01 21:52 UTC | CISA assessed CVE-2026-138117 as Exploitation: PoC, Automatable: no, Technical Impact: total. CVE-2026-138118 has no CISA SSVC assessment in its CVE record. Neither CVE is in the current KEV catalog. |
| **Last updated** | **2026-12-12 (America/New_York)** | CISA SSVC and KEV status added. |

## Detection

1. Find every environment that installed `hyperspy` or `rosettasciio`, including notebooks, analysis images, and shared lab machines. Read the version without importing the package: `python3 python-package-inventory.py` from `black-october/`, or `pip show hyperspy rosettasciio` in the environment that actually runs. **HyperSpy 1.2.0 through 1.7.6 and 2.0.0 through 2.5.0** are inside at least one of the High ranges. **2.6.0** is the fix. **RosettaSciIO through 0.15.0** is inside the ZSPY range. **0.16.0** is the fix.
2. The trigger is opening a file. `hs.load()` of an `.hspy` or `.zspy` file reaches the expression flaw and, through RosettaSciIO, the ZSPY codec. Restoring a stored model reaches the cloudpickle flaw. `LearningResults.load()` of an `.npz` reaches the third. A deployment that never opens a file it did not write is outside the path the advisories describe. Sharing files between researchers is the normal use of these formats, so that exception is narrow.
3. None of the advisories publishes an indicator of compromise. A successful call runs as the user who opened the file. Unexpected files written at the time a dataset was opened are worth investigating. Their absence does not prove the file was clean.

## Remediation

1. Upgrade `hyperspy` to **2.6.0 or later** and `rosettasciio` to **0.16.0 or later**, then restart every notebook kernel and worker that imported them. Installing HyperSpy alone leaves the ZSPY reader on the old release.
2. HyperSpy 1.x gets no fix. Move it to 2.6.0. 2.6.0 requires Python 3.11 or newer and RosettaSciIO 0.16.0 or newer.
3. Until that restart, do not open `.hspy`, `.zspy`, or learning-results `.npz` files, and do not restore stored models, unless you wrote the file yourself. Lazy loading is not a workaround: the expression advisory says axis construction still runs. Displaying the file is a separate path: [GHSA-mrrq-95vq-f2hv][xss] runs when a notebook renders the stored title or component name as HTML. JupyterLab sanitizes that output. The classic notebook does not.
4. [GHSA-5p52-6h39-38rr][dos] is fixed in the same 2.6.0 release. It is Medium and does not run code. The HTML display flaw is fixed in that same release. HyperSpy 1.7.0 and later are inside its lazy-signal range, and 1.x still gets no backport.

## Verification

- The running environment reports `hyperspy` 2.6.0 or later and `rosettasciio` 0.16.0 or later, and the kernel or worker was started after that install.
- On 2.6.0, a file whose expression is not a bounded formula raises `ValueError` instead of running. Do not use the advisory's proof of concept against a machine you care about to confirm that.
- The same release refuses pickled custom classes during model restoration unless the caller passes `trusted=True`. Do not pass `trusted=True` for a file you did not write.

## Compromise response

- Anyone who opened an untrusted `.hspy`, `.zspy`, or learning-results file on an affected release ran that file's code as their own user. Treat credentials and tokens that user could read as exposed.
- Reinstalling the packages does not remove a file the payload wrote, or a change it made to the environment. If you cannot account for what ran, rebuild the environment.
- The advisories do not report exploitation. That is not a reason to skip the upgrade on a machine that exchanges these files.

## Sources

- [GHSA-632c-gw75-99r3][expr] — HyperSpy, published 2026-11-27 16:31:53 UTC. CVSS 3.1 7.8. Expression evaluation. 2.x through 2.5.0, and 1.2.0 through 1.7.6. Fixed in 2.6.0.
- [GHSA-j975-x368-3hrr][pickle] — HyperSpy, published 2026-11-27 16:31:35 UTC. CVSS 3.1 7.8. Cloudpickle during model restoration. 2.x through 2.5.0, and 1.4.0 through 1.7.6.
- [GHSA-9wjw-mpmw-qph4][npz] — HyperSpy, published 2026-11-27 16:31:08 UTC. CVSS 3.1 7.8. Learning-results NPZ. 1.4.2 through 2.5.0.
- [GHSA-5p52-6h39-38rr][dos] — HyperSpy, published 2026-11-27 16:31:23 UTC. CVSS 3.1 5.5 Medium. Attribute pollution. Not code execution.
- [GHSA-98rv-6jxj-5fxr][zspy] — RosettaSciIO, published 2026-11-25 16:59:43 UTC. CVSS 3.1 7.8. ZSPY Pickle codec, through 0.15.0, fixed in 0.16.0.
- [HyperSpy 2.6.0][rel] — published 2026-11-27 15:18:53 UTC. [PyPI][pypi] lists 2.6.0 as current.
- [RosettaSciIO 0.16.0 on PyPI][rspypi] — uploaded 2026-11-26 12:44:42 UTC.
- [GHSA-mrrq-95vq-f2hv][xss] — HyperSpy, published 2026-11-27 11:50:29 UTC. CVSS 3.1 8.6 (the advisory's own score) and CVSS 4.0 8.4 (GitHub's). Stored HTML in a component name or signal title. 1.7.0 through 2.5.0. Fixed in 2.6.0. No CVE.
- [CVE-2026-138117](https://www.cve.org/CVERecord?id=CVE-2026-138117) and [CVE-2026-138118](https://www.cve.org/CVERecord?id=CVE-2026-138118) — VulnCheck, published 2026-11-28. The CISA-ADP entry for CVE-2026-138117, recorded 2026-12-01 21:52 UTC, assesses Exploitation: PoC, Automatable: no, and Technical Impact: total; CVE-2026-138118 has no CISA-ADP SSVC entry. The project's own advisories still say no CVE is assigned.
- [CISA KEV catalog][kev] — catalog version 2026.12.09, checked 2026-12-12; neither CVE is listed.

[expr]: https://github.com/hyperspy/hyperspy/security/advisories/GHSA-632c-gw75-99r3
[xss]: https://github.com/hyperspy/hyperspy/security/advisories/GHSA-mrrq-95vq-f2hv
[pickle]: https://github.com/hyperspy/hyperspy/security/advisories/GHSA-j975-x368-3hrr
[npz]: https://github.com/hyperspy/hyperspy/security/advisories/GHSA-9wjw-mpmw-qph4
[dos]: https://github.com/hyperspy/hyperspy/security/advisories/GHSA-5p52-6h39-38rr
[zspy]: https://github.com/hyperspy/rosettasciio/security/advisories/GHSA-98rv-6jxj-5fxr
[rel]: https://github.com/hyperspy/hyperspy/releases/tag/v2.6.0
[pypi]: https://pypi.org/project/hyperspy/
[rspypi]: https://pypi.org/project/rosettasciio/0.16.0/
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
