# Arista CloudVision Portal and Sensor: TLS certificate validation permits a machine-in-the-middle attack

**Last updated:** 2026-12-16 (America/New_York)

[Main Arista CloudVision summary](../black-october-2026.md#arista-cloudvision-portal-and-sensor-tls-certificate-validation-permits-a-machine-in-the-middle-attack) · [Main TOC](../black-october-2026.md#table-of-contents) · [Changelog](../../CHANGELOG.md)

Arista rates [CVE-2026-136809](https://www.cve.org/CVERecord?id=CVE-2026-136809) **CVSS 3.1 9.0 Critical**, vector `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H`. The same CNA record carries CVSS 4.0 7.1 High. In affected on-premises CloudVision Portal (CVP) and CloudVision Sensor releases, TLS server-certificate verification may not be enforced for some connections. An unauthenticated attacker positioned on the network path can then impersonate an endpoint and intercept or modify HTTPS traffic. Every multi-node on-premises CVP deployment is on the affected inter-node path. Arista calls this CWE-295, improper certificate validation.

Arista's advisory says CloudVision as-a-Service, CloudVision CUE cloud service delivery, and CV-CUE on-premises are not affected. It says it discovered the issue internally and is not aware of malicious use in customer networks. CISA's ADP assessment in the CVE record records `Exploitation: none`; that is an assessment, not proof that a deployment was never intercepted.

**CISA KEV:** Not listed (catalog 2026.12.15, checked 2026-12-16). Arista is not aware of malicious use in customer networks, and CISA's ADP assessment records exploitation as `none`. Absence from KEV is not evidence that exploitation has not occurred. [What KEV means](../black-october-2026.md#what-cisa-kev-means).

## Table of contents

- [Timeline](#timeline)
- [Detection](#detection)
  - [Inventory and affected paths](#inventory-and-affected-paths)
  - [Certificate-validation checks](#certificate-validation-checks)
- [Remediation](#remediation)
- [Verification](#verification)
- [Compromise response](#compromise-response)
- [Sources](#sources)

## Timeline

| Event | Date and time (timezone) | Notes and source |
|---|---|---|
| Private discovery or report | Unknown | Arista says it discovered the issue internally but gives no discovery date. [Advisory][advisory] |
| Public advisory and remediated-release guidance | 2026-12-08; time/TZ unknown | Arista Security Advisory 0232 revision 1.0. It names CVP 2026.2.3 and Sensor 1.4.3 as the remediated floors, with the manual toggle enabled. [Advisory][advisory] |
| CVE record published | 2026-12-08 20:29:49 UTC | Arista is the CNA. [CVE record][cve] |
| CISA ADP assessment | 2026-12-08 21:00:49 UTC | `Exploitation: none`, `Automatable: no`, and `Technical Impact: partial`. [CVE record][cve] |
| Last updated | 2026-12-16 (America/New_York) | New guide. |

## Detection

### Inventory and affected paths

1. Inventory every on-premises CVP node, including cluster members, standby nodes, and disaster-recovery deployments, and every CloudVision Sensor. Record the running release from the product's supported inventory or upgrade interface. A package or image staged for upgrade is not the running release.
2. Compare each running release with Arista's affected trains and its stated fixed floors:

   | Component | Affected releases | Remediated release named by Arista |
   |---|---|---|
   | CloudVision Portal (on premises) | 2026.3.0.1 and below in 2026.3.x; 2026.2.2 and below in 2026.2.x; all prior releases | **2026.2.3 or later in 2026.2.x**, with the manual toggle enabled |
   | CloudVision Sensor | 1.4.2 and below in 1.4.x; every 1.3.x, 1.2.x, and 1.1.x release | **1.4.3 or later in 1.4.x**, with the manual toggle enabled |

   The advisory names no remediated 2026.3.x CVP release. Do not treat the 2026.2.3 floor as a fix for a CVP node that remains on 2026.3.x; use the named fixed train or obtain supported release guidance from Arista. CloudVision as-a-Service, CloudVision CUE cloud service delivery, and CV-CUE on-premises are outside the advisory's affected-platform list.
3. Map whether the affected connections exist. Arista lists inter-CVP node traffic, BugAlerts downloads for CloudVision Compliance Dashboard, external data sources (including CV-AGNI, DMF, Clearpass, Infoblox, and Netbox), CloudVision-to-EOS HTTPS transport, CloudVision-driven Recorder Nodes, and Sensor-to-CloudVision traffic. CloudVision-to-EOS HTTPS is not the default EOS-to-CloudVision connection, but it is affected when used.
4. Record the source and destination IP address, port, DNS name, and expected certificate authority for each configured connection. A multi-node CVP deployment has affected inter-node communication even if it does not use external data sources.

### Certificate-validation checks

Arista provides certificate verification as an indicator for some affected connections. From each relevant CVP node, verify each configured destination using its actual DNS name and port:

```sh
openssl s_client -connect <domain:port> < /dev/null
```

For a service that uses a trusted private or self-signed CA, supply that CA explicitly:

```sh
openssl s_client -connect <domain:port> -CAfile <trustedca.crt> < /dev/null
```

`Verification: OK` means the presented server certificate was trusted for that test. An error such as `unable to verify the first certificate` may indicate an active machine-in-the-middle attack, an untrusted self-signed certificate, or a CA configuration problem. A successful check does not establish that a connection was never intercepted, and checks only the connections explicitly tested. Do not replace the supplied host, port, or CA with an untrusted value while investigating.

## Remediation

1. Upgrade CVP to **2026.2.3 or later in the 2026.2.x train** and CloudVision Sensor to **1.4.3 or later in the 1.4.x train**. These are the remediated releases Arista names, and both require the manual toggle to be enabled. Arista names no hotfix and says there is no mitigation for an affected release.
2. For **sensor data source users**, after upgrading to a release that requires the manual toggle, apply Arista's commands across the impacted deployment:

   ```sh
   kubectl patch configmap sensor-toggles --patch '{"data": {"BUG1172538":"true"}}'
   cvpi stop sensor --is-local-action
   cvpi start sensor --is-local-action
   ```

   These commands change a ConfigMap and restart the local Sensor. Follow the vendor's supported upgrade procedure, preserve a rollback plan, and schedule the restart so that data-source disruption does not surprise dependent operators.
3. The toggle restores certificate checks and can expose a data source with an untrusted or incorrectly configured certificate. Test every data source after the change. If it fails with `tls: failed to verify certificate: x509` or `x509: certificate signed by unknown authority`, add the correct CA certificate to that data source's configuration and retry; do not disable validation to restore connectivity.
4. After applying and validating the fix, invalidate and recreate CV Sensor access tokens and data sources, and rotate the CloudVision CA certificate. Arista says to perform that credential rotation once—either when enabling the toggle or after upgrading to a release where the toggle is absent.

## Verification

- Confirm the running artifact on every CVP node is **2026.2.3 or later on 2026.2.x**, and every Sensor is **1.4.3 or later on 1.4.x**. A planned upgrade, a downloaded image, or an older node left in a cluster does not meet that condition.
- For a deployment using the manual toggle, confirm that the ConfigMap patch and Sensor restart completed, then check the vendor-specified log signal:

  ```sh
  kubectl logs -l 'app=sensor' | grep 'BUG1172538'
  ```

- Confirm that every Sensor data source connects normally and that CVP node-to-node and other required HTTPS functions operate with the intended certificates. Use the benign certificate-validation checks above; do not attempt a machine-in-the-middle attack or use a crafted certificate to test production.
- Confirm that recreated access tokens, data-source credentials, and the CloudVision CA certificate are in use where Arista's post-remediation rotation applies.

## Compromise response

Arista does not report known malicious use or publish attack indicators. If an affected deployment shows an unexpected certificate, a failed verification, anomalous DNS or network-path change, or unexplained change to an affected external connection, preserve the CVP/Sensor, proxy, DNS, and network telemetry before changing it. Identify which connections could have been intercepted and what credentials, API tokens, data-source data, or commands they carried.

Repair the certificate trust configuration, deploy the fix and toggle, and rotate the Sensor access tokens, data-source credentials, and CloudVision CA certificate as Arista recommends. Review affected nodes and connected systems for unauthorized configuration changes. A clean current certificate check or the absence of known malicious use does not establish that earlier HTTPS traffic was not intercepted.

## Sources

- [Arista Security Advisory 0232][advisory] — CVSS scores and vectors, affected and unaffected products/releases, affected connection paths, certificate checks, fixed releases, manual-toggle commands, credential-rotation guidance, and Arista's statement that it is not aware of malicious use in customer networks.
- [CVE-2026-136809][cve] — Arista CNA record, publication metadata, product ranges, CVSS data, and CISA ADP SSVC assessment.
- [CISA KEV JSON feed][kev] — catalog 2026.12.15, checked 2026-12-16; the CVE is not listed.

[advisory]: https://www.arista.com/en/support/advisories-notices/security-advisory/25279-security-advisory-0232
[cve]: https://www.cve.org/CVERecord?id=CVE-2026-136809
[kev]: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
