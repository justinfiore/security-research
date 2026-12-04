#!/usr/bin/env python3
"""Probe TLS key exchange, not post-quantum certificate authentication.

Python 3.9+ and OpenSSL 3.5+ on PATH. One domain per input line; optional
host:port, blank lines and # comments supported. Connections are direct,
use SNI, and verify certificates unless --insecure is specified. No HTTP
requests are sent. Run only against endpoints you are authorized to probe.

Tests all ML-KEM groups available in the local OpenSSL. Classical groups
are tried in descending approximate security strength (not preference or
performance), using supported TLS versions, newest first. Legacy RSA key
transport is a last resort. Results apply to the reached endpoint at scan time, not all CDN
edges, origins, client profiles, or every possible TLS group. Old Kyber
drafts are not tested. Protocols TLS1.0 through TLS1.3 are enumerated;
protocols removed from local OpenSSL are reported as untestable, not absent.
This program does NOT test SSL2 or SSL3; OK does not establish their absence.
Legacy protocol probes deliberately lower the client security level.
Certificate signatures are not assessed. Timeout is per handshake,
including process/DNS time. Legacy-only key-exchange fallbacks also lower
the client security level; detecting them is not an endorsement.

OK requires a tested PQ group and confirmed rejection of every protocol
outside --allowed-tls-versions (default: TLS1.2,TLS1.3). Allowed versions
need not all be supported. Untestable/inconclusive disallowed protocols
produce WARNING, since their rejection cannot be confirmed.

Exit status: 0 = all endpoints report OK;
1 = warnings/errors/inconclusive results; 2 = input/tool configuration error.
"""

import argparse
import math
import re
import subprocess
import sys


# Approximate classical security ordering; not a complete TLS group registry.
CLASSICAL_GROUPS = (
    "secp521r1", "x448", "ffdhe8192", "secp384r1", "ffdhe6144",
    "ffdhe4096", "x25519", "secp256r1", "ffdhe3072", "ffdhe2048",
)
PROTOCOLS = (("tls1", "TLS1.0"),
             ("tls1_1", "TLS1.1"), ("tls1_2", "TLS1.2"), ("tls1_3", "TLS1.3"))


def endpoint(value):
    host, separator, port = value.partition(":")
    if not host or not re.fullmatch(r"[A-Za-z0-9._-]+", host):
        raise ValueError("expected an ASCII domain name, optionally followed by :port")
    if separator and (not port.isdigit() or not 1 <= int(port) <= 65535):
        raise ValueError("port must be between 1 and 65535")
    return host, port if separator else "443"


def handshake(args, host, port, group, version, protocol_only=False):
    command = [args.openssl, "s_client", "-connect", f"{host}:{port}",
               "-servername", host, "-brief", f"-{version}"]
    if group:
        command += ["-groups", group]
        if version != "tls1_3":
            cipher = "kDHE" if group.startswith("ffdhe") else "kECDHE"
            command += ["-cipher", cipher + (":@SECLEVEL=0" if version in ("tls1", "tls1_1") else "")]
    elif protocol_only:
        command += ["-cipher", "ALL:@SECLEVEL=0"]
    else:
        command += ["-cipher", "kRSA" + (":@SECLEVEL=0" if version in ("tls1", "tls1_1") else "")]
    if not args.insecure:
        command += ["-verify_return_error", "-verify_hostname", host]
        if args.ca_file:
            command += ["-CAfile", args.ca_file]
    try:
        result = subprocess.run(command, input="", capture_output=True,
                                text=True, timeout=args.timeout)
    except subprocess.TimeoutExpired:
        return None, "handshake timeout"
    output = result.stdout + result.stderr
    if result.returncode == 0 and "CONNECTION ESTABLISHED" in output:
        if protocol_only:
            return True, "supported"
        negotiated = re.search(r"(?:Negotiated TLS1\.3 group|Server Temp Key|Peer Temp Key):\s*(.+)", output)
        if group:
            if not negotiated:
                return None, "handshake completed without an identifiable key-exchange group"
            if version != "tls1_3" and group.startswith("ffdhe"):
                # TLS 1.2 servers can ignore offered FFDHE groups and use
                # custom DH parameters. Never label those as the offered group.
                bits = re.search(r"(\d+) bits", negotiated.group(1))
                if not bits or int(bits.group(1)) != int(group[5:]):
                    return None, f"server used different DH parameters: {negotiated.group(1)}"
            return True, negotiated.group(1).strip()
        cipher = re.search(r"Ciphersuite:\s*(\S+)", output)
        return True, "RSA key transport" + (f" ({cipher.group(1)})" if cipher else "")
    if "certificate verify failed" in output or "verify error" in output:
        return None, "certificate verification failed (use --ca-file or explicitly --insecure)"
    # Explicit protocol rejection is different from DNS/network/tool failure.
    if any(message in output for message in (
            "alert handshake failure", "alert protocol version",
            "no shared cipher", "no suitable key share")):
        return False, "rejected"
    return None, "TLS/network failure; " + " ".join(output.split())[-300:]


def check(args, name, pq_groups, classical_groups):
    try:
        host, port = endpoint(name)
    except ValueError as error:
        print(f"ERROR {name}: {error}", flush=True)
        return 1
    print(f"Testing domain: {name} …", file=sys.stderr, flush=True)
    versions = []
    supported_versions = []
    policy_issues = []
    for flag, label in PROTOCOLS:
        if not re.search(rf"(?m)^\s+-{flag}\s", args.client_help):
            versions.append(f"{label}=UNTESTABLE(local OpenSSL)")
            if label not in args.allowed_tls_versions:
                policy_issues.append(f"{label} denial unverified (untestable)")
            continue
        success, detail = handshake(args, host, port, None, flag, protocol_only=True)
        if success:
            supported_versions.append(flag)
        if label not in args.allowed_tls_versions and success is not False:
            policy_issues.append(f"{label} " + ("is supported but not allowed" if success
                                               else "denial unverified (inconclusive)"))
        versions.append(f"{label}=" + ("SUPPORTED" if success else
                                      "REJECTED" if success is False else "INCONCLUSIVE"))
        if success is None:
            print(f"{name}: {label}: {detail}", file=sys.stderr)
    protocol_summary = "; protocols: " + ", ".join(versions)
    policy_summary = "; protocol policy: " + ("; ".join(policy_issues) if policy_issues else "PASS")
    supported, uncertain = [], []
    for group in pq_groups:
        success, detail = handshake(args, host, port, group, "tls1_3")
        if success:
            supported.append(group)
        elif success is None:
            uncertain.append(f"{group}: {detail}")
    if supported:
        suffix = " (other probes inconclusive)" if uncertain else ""
        prefix = "WARNING" if policy_issues else "OK"
        print(f"{prefix} {name}: PQC key exchange = {', '.join(supported)}{suffix}"
              f"{protocol_summary}{policy_summary}", flush=True)
        if uncertain:
            print(f"{name}: {'; '.join(uncertain)}", file=sys.stderr)
        return int(bool(policy_issues))
    strongest = None
    classical_uncertain = []
    for group in classical_groups:
        for version in reversed(supported_versions):
            success, detail = handshake(args, host, port, group, version)
            if success:
                label = "DH (parameters not identified)" if group.startswith("ffdhe") and version != "tls1_3" else group
                strongest = f"{label} ({dict(PROTOCOLS)[version]}; {detail})"
                break
            if success is None:
                classical_uncertain.append(f"{group}/{version}: {detail}")
        if strongest:
            break
    if strongest is None:
        for version in reversed(supported_versions):
            if version == "tls1_3":
                continue
            success, detail = handshake(args, host, port, None, version)
            if success:
                strongest = f"{detail}; {dict(PROTOCOLS)[version]}; not forward-secret"
                break
            if success is None:
                classical_uncertain.append(detail)
    qualifier = "inconclusive" if uncertain else "not observed in tested groups"
    strength_label = "strongest observed" if classical_uncertain else "strongest tested"
    print(f"WARNING {name}: PQC {qualifier}; {strength_label} key exchange = "
          f"{strongest or 'unknown (no successful supported probe)'}"
          f"{protocol_summary}{policy_summary}", flush=True)
    if uncertain or classical_uncertain:
        print(f"{name}: {'; '.join(uncertain + classical_uncertain)}", file=sys.stderr)
    return 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="Domain list, or - for stdin")
    parser.add_argument("--openssl", default="openssl", help="OpenSSL 3.5+ executable")
    parser.add_argument("--timeout", type=float, default=5, help="Seconds per handshake (default: 5)")
    parser.add_argument("--ca-file", help="PEM trusted CA bundle for private PKI")
    parser.add_argument("--insecure", action="store_true", help="Skip certificate verification")
    parser.add_argument("--allowed-tls-versions", default="TLS1.2,TLS1.3",
                        help="CSV of permitted protocols: TLS1.0,TLS1.1,TLS1.2,TLS1.3 "
                             "(default: TLS1.2,TLS1.3); listed versions need not all be supported")
    args = parser.parse_args(argv)
    args.allowed_tls_versions = {value.strip().upper() for value in args.allowed_tls_versions.split(",")}
    if not args.allowed_tls_versions <= {label for _, label in PROTOCOLS}:
        parser.error("--allowed-tls-versions must be a nonempty CSV of "
                     + ",".join(label for _, label in PROTOCOLS))
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    try:
        help_result = subprocess.run([args.openssl, "s_client", "-help"],
                                     capture_output=True, text=True, timeout=10)
        args.client_help = help_result.stdout + help_result.stderr
        groups = subprocess.run([args.openssl, "list", "-tls-groups"],
                                capture_output=True, text=True, timeout=10, check=True)
        available = groups.stdout.strip().split(":")
        pq_groups = [group for group in available if "mlkem" in group.lower()]
        if not pq_groups:
            parser.error("OpenSSL must provide ML-KEM TLS groups (use OpenSSL 3.5+)")
        if args.file == "-":
            lines = sys.stdin.read().splitlines()
        else:
            with open(args.file, encoding="utf-8-sig") as source:
                lines = source.read().splitlines()
    except (OSError, UnicodeError, subprocess.SubprocessError) as error:
        parser.error(str(error))
    names = list(dict.fromkeys(line.strip() for line in lines
                              if line.strip() and not line.lstrip().startswith("#")))
    if not names:
        parser.error("input contains no domains")
    classical = [group for group in CLASSICAL_GROUPS if group in available]
    print(f"Testing PQ groups: {', '.join(pq_groups)}. "
          "Key exchange only; not PQ authentication.", file=sys.stderr)
    print("Testing TLS Versions: TLSv1.0, TLSv1.1, TLSv1.2, TLSv1.3 (not SSLv2 or SSLv3)",
          file=sys.stderr)
    status = 0
    for index, name in enumerate(names):
        if index:
            print("—————————————", file=sys.stderr, flush=True)
        status |= check(args, name, pq_groups, classical)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
