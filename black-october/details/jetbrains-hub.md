# JetBrains Hub: Java4Shell in the bundled Java runtime

**Last updated:** 2026-12-12 (America/New_York)

[Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

**[CVE-2026-114938](https://www.cve.org/CVERecord?id=CVE-2026-114938) (Java4Shell): Oracle, the CNA, rates it CVSS 3.1 8.1 High. JetBrains rates the Hub issue High and fixes it in Hub 2026.2.52586.** The CVSS vector is `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`. This is an out-of-bounds write ([CWE-787](https://cwe.mitre.org/data/definitions/787.html)) in the HotSpot JVM's hardware-accelerated Base64 decoder, not a defect in Hub application code. A malformed Base64 value can corrupt JVM memory, crash Hub, and may allow remote code execution in an application that passes attacker-controlled Base64 to that decoder.

Hub runs a bundled Java runtime. JetBrains' fixed-security index says the runtime was updated for Java4Shell in **Hub 2026.2.52586** ([HUB-13759](https://youtrack.jetbrains.com/issue/HUB-13759)). Upgrade self-hosted Hub to that build or later. Do not assume that an operating-system Java update protects Hub's bundled runtime; inspect and update the Hub distribution or container image itself.

Exposure requires all of these conditions:

1. Hub is running an affected OpenJDK-derived runtime. Java4Shell affects OpenJDK 17 from 17.0.6 and the 21, 25, and 27 release lines before their vendor fixes; standard Java 8 and Java 11 are not affected.
2. The server uses an x86-64 CPU with `avx512f`, `avx512bw`, `avx512vbmi`, and `bmi2`. Intel Xeon Ice Lake or later and AMD Zen 4 or later are examples. ARM64 is not affected.
3. Attacker-controlled Base64 reaches the vulnerable decoder after the JVM has selected the intrinsic. A server being private or requiring Hub authentication reduces reachable inputs but does not remove the runtime flaw.

Oracle published the CVE and OpenJDK published fixes on 2026-11-17. CISA urges immediate patching, with priority for internet-facing systems. JetBrains' Java4Shell post says it was not aware of exploitation against its IDEs when that post was published; that is not an assertion about Hub or all Java applications.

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
| **Public disclosure and upstream fixes** | **2026-11-17; time varies by publisher** | Oracle published CVE-2026-114938 and OpenJDK published its advisory. [CVE][cve] [OpenJDK][openjdk] |
| CISA alert | 2026-11-17 | CISA urged immediate patching and calls out runtimes bundled in third-party products and container images. [CISA][cisa] |
| **Hub vendor remediation** | Date not stated on the fixed-security index | JetBrains lists Java4Shell as High and resolved in **2026.2.52586**. [JetBrains fixed issues][fixed] |
| **Last updated** | **2026-12-12 (America/New_York)** | Hub remediation baseline verified against the JetBrains fixed-security index. |

## Detection

1. Inventory every self-hosted Hub server and its actual container image or installed distribution. Read the Hub build from the running server, not merely an image that was downloaded or a package repository setting.
2. Treat **2026.2.52586 or later** as the vendor remediation baseline. A lower build needs an upgrade or the temporary mitigation below while the runtime and hardware are assessed.
3. On Linux, test the host or container's CPU flags with `lscpu` or `grep -m1 '^flags' /proc/cpuinfo`; Java4Shell needs `avx512f`, `avx512bw`, `avx512vbmi`, and `bmi2`. Missing any one means this hardware-specific decoder path is unavailable. ARM64 is outside this condition.
4. Check the Java version used by Hub rather than `java` on the host `PATH`. The vulnerability is in the Hub process's bundled runtime. A running Hub on qualifying hardware remains a priority if it accepts Base64-bearing data from an untrusted network peer.

Hardware screening does not prove that a particular Hub request reaches the decoder. Conversely, lack of a public proof of reachability is not a reason to defer the vendor update.

## Remediation

1. **Upgrade every self-hosted Hub instance to 2026.2.52586 or later.** Back up Hub according to JetBrains' upgrade guidance, replace the deployed distribution or image, and restart the service. Prioritize externally reachable instances and management planes.
2. **Until the upgrade is complete, disable the vulnerable intrinsic.** Add `-XX:-UseBASE64Intrinsics` as a line in Hub's persistent `hub.jvmoptions` file, then gracefully restart Hub. Hub reads this file at startup; for Docker installations it is in the host `conf` directory mapped to `/opt/hub/conf`. Preserve existing options. This is a temporary mitigation, not a substitute for the vendor build, and can reduce Base64 performance.
3. **Do not use `-XX:UseAVX=2` as a general Hub workaround.** JetBrains says that option prevents JBR 25 from starting on ARM64. The Base64-intrinsic option is the portable temporary control.
4. **Constrain exposure while work is in progress.** Restrict Hub to trusted management networks, limit unauthenticated access, validate and size-limit Base64-bearing input at application boundaries where those controls exist, and review reverse-proxy and integration paths that deliver such input. These are compensating controls, not fixes.
5. **Patch other Java processes separately.** Hub's update does not update project JDKs, build agents, integration services, or unrelated containers. Update their JDK vendor builds or apply their documented mitigation and restart each JVM.

## Verification

- Confirm each running Hub instance reports **2026.2.52586 or later** after the rollout, including each node behind a load balancer.
- Confirm the service restarted and normal authentication, connected-service, and email flows still work.
- If using the temporary mitigation, confirm the Hub startup configuration contains exactly `-XX:-UseBASE64Intrinsics` and that the process started successfully. Remove the emergency flag only under change control after the vendor-supported build is installed and verified.
- Re-scan container registries, deployment manifests, and installed distributions for older Hub images or rollback paths.

## Compromise response

No Hub-specific indicator of compromise is published. If an unpatched Hub instance ran on qualifying hardware and received untrusted Base64 input:

- Preserve Hub, reverse-proxy, authentication, and host logs before replacing the instance.
- Investigate unexpected JVM crashes, heap dumps, suspicious Java child processes or runtimes, and unexpected Hub administrator, group, token, OAuth, or service-account changes.
- Rotate credentials and tokens with Hub authority if there is evidence of server compromise; assess connected YouTrack and other integrated services separately.
- Rebuild a suspected compromised host or container from a fixed image rather than treating the Hub upgrade as evidence that earlier execution was removed.

## Sources

- [CVE-2026-114938][cve] — Oracle CNA. Published and updated 2026-11-17. CVSS 3.1 8.1 High, `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`.
- [JetBrains fixed security issues][fixed] — Hub: “The bundled Java runtime was updated to fix Java4Shell” (HUB-13759), High, resolved in 2026.2.52586, CWE-787.
- [OpenJDK advisory][openjdk] — CVE-2026-114938 affects the 17, 21, 25, and 27 lines; released 2026-11-17.
- [JetBrains Java4Shell guidance][jetbrains] — mechanism, CPU condition, temporary `-XX:-UseBASE64Intrinsics` mitigation, and warning against `-XX:UseAVX=2` on ARM64.
- [Hub JVM-options documentation][jvm-options] — `hub.jvmoptions`, persistent option configuration, and Docker `conf` location.
- [CISA alert][cisa] — immediate-patching recommendation, third-party bundled-runtime inventory, compensating controls, and monitoring guidance.

[cve]: https://www.cve.org/CVERecord?id=CVE-2026-114938
[fixed]: https://www.jetbrains.com/privacy-security/issues-fixed/
[openjdk]: https://openjdk.org/groups/vulnerability/advisories/2026-11-17
[jetbrains]: https://blog.jetbrains.com/security/2026/11/java4shell-vulnerability
[jvm-options]: https://www.jetbrains.com/help/hub/configure-jvm-options.html
[cisa]: https://www.cisa.gov/news-events/alerts/2026/11/17/critical-java-vulnerability-requires-immediate-patching
