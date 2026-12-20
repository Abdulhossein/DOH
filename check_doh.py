#!/usr/bin/env python3
"""Check public DoH providers and regenerate README.md.

Method (in order, first success wins):
  1. RFC 8484 wireformat GET over HTTP/2 (httpx, if installed)
  2. RFC 8484 wireformat GET   (?dns=<base64url>)
  3. RFC 8484 wireformat POST  (application/dns-message)
  4. dns-json GET              (?name=example.com&type=A)

Some providers (Quad9 since Dec 2025, CIRA, ...) switched off
HTTP/1.1 for DoH and answer 505 to it, so the HTTP/2 attempt matters.

The old checker only used method 3, which many providers (AdGuard,
AliDNS, ...) reject with HTTP 400, so they were wrongly marked dead.

History: data/status-history.json tracks consecutive monthly failures
per URL. A provider is removed from the active list only after
MAX_CONSECUTIVE_FAILURES failed monthly runs (20 runs = 20 months),
and is then recorded in data/archived-providers.json instead of being
deleted silently. One success resets the counter to zero.

Usage:
  python3 check_doh.py              # full check, update history + README
  python3 check_doh.py --dry-run    # check only, write nothing
"""

import base64
import json
import re
import struct
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

try:
    import httpx
except ImportError:  # HTTP/2 attempt is skipped without httpx
    httpx = None

ROOT = Path(__file__).resolve().parent
PROVIDERS_FILE = ROOT / "DoH provider URLs.txt"
CURATED_FILE = ROOT / "data" / "curated.json"
HISTORY_FILE = ROOT / "data" / "status-history.json"
ARCHIVE_FILE = ROOT / "data" / "archived-providers.json"
README_FILE = ROOT / "README.md"

MAX_CONSECUTIVE_FAILURES = 20  # monthly runs => 20 months of failure
TIMEOUT = 8
WORKERS = 40


def build_query(name="example.com"):
    q = struct.pack(">HHHHHH", 0x1234, 0x0100, 1, 0, 0, 0)
    for part in name.encode().split(b"."):
        q += bytes([len(part)]) + part
    q += b"\x00" + struct.pack(">HH", 1, 1)  # A, IN
    return q


QUERY = build_query()
QUERY_B64 = base64.urlsafe_b64encode(QUERY).rstrip(b"=").decode()


def valid_wireformat(content):
    """True if content is a DNS response with at least one answer."""
    if len(content) < 12:
        return False
    _id, flags, _qd, ancount = struct.unpack(">HHHH", content[:8])
    return bool(flags & 0x8000) and ancount > 0  # QR bit set


def failure_reason(exc):
    if isinstance(exc, requests.exceptions.ConnectTimeout):
        return "timeout"
    if isinstance(exc, requests.exceptions.ReadTimeout):
        return "timeout"
    if isinstance(exc, requests.exceptions.SSLError):
        return "tls"
    if isinstance(exc, requests.exceptions.ConnectionError):
        msg = str(exc).lower()
        if "name or service not known" in msg or "nodename" in msg \
                or "temporary failure in name resolution" in msg \
                or "getaddrinfo" in msg:
            return "dns"
        return "connect"
    return "error"


def check_http2(base):
    """One RFC 8484 GET over HTTP/2. Returns (ok, latency, reason)."""
    start = time.monotonic()
    try:
        with httpx.Client(http2=True, timeout=TIMEOUT) as client:
            resp = client.get(f"{base}?dns={QUERY_B64}",
                              headers={"Accept": "application/dns-message"})
    except Exception as exc:  # httpx raises many transport types
        name = type(exc).__name__.lower()
        if "timeout" in name:
            return False, None, "timeout"
        if "ssl" in str(exc).lower() or "certificate" in str(exc).lower():
            return False, None, "tls"
        return False, None, "connect"
    latency = round((time.monotonic() - start) * 1000)
    if resp.status_code == 200 and valid_wireformat(resp.content):
        return True, latency, "ok"
    return False, None, f"http_{resp.status_code}"


def check_provider(url):
    """Return (ok, latency_ms_or_None, reason)."""
    base = url.rstrip("/")
    if httpx is not None:
        ok, latency, reason = check_http2(base)
        if ok:
            return ok, latency, reason
    attempts = [
        ("get", f"{base}?dns={QUERY_B64}",
         {"headers": {"Accept": "application/dns-message"}}),
        ("post", base,
         {"data": QUERY,
          "headers": {"Content-Type": "application/dns-message",
                      "Accept": "application/dns-message"}}),
        ("get", f"{base}?name=example.com&type=A",
         {"headers": {"Accept": "application/dns-json"}}),
    ]
    last_reason = "error"
    for method, target, kwargs in attempts:
        start = time.monotonic()
        try:
            resp = requests.request(method, target, timeout=TIMEOUT, **kwargs)
        except requests.exceptions.RequestException as exc:
            last_reason = failure_reason(exc)
            continue
        latency = round((time.monotonic() - start) * 1000)
        if resp.status_code != 200:
            last_reason = f"http_{resp.status_code}"
            continue
        ctype = resp.headers.get("Content-Type", "")
        if "dns-message" in ctype and valid_wireformat(resp.content):
            return True, latency, "ok"
        if "json" in ctype:
            try:
                if resp.json().get("Answer"):
                    return True, latency, "ok"
            except ValueError:
                pass
            last_reason = "bad_response"
            continue
        # Some servers omit/mislabel Content-Type; trust the payload.
        if valid_wireformat(resp.content):
            return True, latency, "ok"
        last_reason = "bad_response"
    return False, None, last_reason


HOSTNAME_RE = re.compile(
    r"^(?=.{1,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$")


def is_plausible_url(url):
    """Reject placeholder junk like https://dns.traditional/dns-query."""
    try:
        parsed = urlparse(url)
    except ValueError:
        return False
    if parsed.scheme != "https" or not parsed.hostname:
        return False
    host = parsed.hostname.lower()
    if host.endswith((".local", ".internal", ".example", ".test",
                      ".invalid", ".onion")):
        return False
    return bool(HOSTNAME_RE.match(host))


def load_providers():
    lines = [l.strip() for l in
             PROVIDERS_FILE.read_text(encoding="utf-8").splitlines()
             if l.strip()]
    seen, providers, junk = set(), [], []
    for url in lines:
        if url in seen:
            continue
        seen.add(url)
        (providers if is_plausible_url(url) else junk).append(url)
    return providers, junk


def load_json(path, default):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def host_of(url):
    return urlparse(url).hostname or url


def generate_readme(curated, results, history, checked_at, archived_count):
    working = [u for u, r in results.items() if r[0]]
    failing = [u for u, r in results.items() if not r[0]]
    out = []
    out.append("# DoH — DNS over HTTPS providers\n")
    out.append(
        "A maintained list of public DNS-over-HTTPS (DoH) resolvers, "
        "checked monthly with the standard RFC 8484 wireformat. "
        "Providers are only removed after **20 consecutive failed "
        "monthly checks** (20 months), and removed providers are kept "
        "in [`data/archived-providers.json`](data/archived-providers.json).\n")
    out.append(f"**Last checked:** {checked_at} · "
               f"**Working:** {len(working)} · "
               f"**Failing:** {len(failing)} · "
               f"**Archived:** {archived_count}\n")
    out.append("## Recommended providers\n")
    out.append("Well-known operators, verified live at each check. "
               "`DoT` is the hostname for Android Private DNS / "
               "DNS-over-TLS.\n")
    out.append("| Provider | DoH URL | DoT hostname | Filtering | "
               "Logging | Operator | Status |")
    out.append("|:---|:---|:---|:---|:---|:---|:---:|")
    for c in curated:
        ok, latency, _reason = results.get(c["doh"], (False, None, "?"))
        status = f"✅ {latency} ms" if ok else "❌"
        dot = f"`{c['dot']}`" if c.get("dot") else "—"
        out.append(f"| {c['name']} | {c['doh']} | {dot} | "
                   f"{c['filtering']} | {c['logging']} | "
                   f"{c['operator']} | {status} |")
    out.append("\n## Quick setup\n")
    out.append("- **Android:** Settings → Network → Private DNS → "
               "enter a DoT hostname from the table above "
               "(e.g. `dns.adguard-dns.com` for ad blocking, "
               "`one.one.one.one` for no filtering).")
    out.append("- **Firefox:** Settings → Privacy & Security → "
               "DNS over HTTPS → Custom → paste a DoH URL.")
    out.append("- **Chrome/Edge:** Settings → Privacy → Security → "
               "Use secure DNS → Custom → paste a DoH URL.")
    out.append("- **Windows 11:** Settings → Network → DNS server "
               "assignment → Manual → enter the provider's IP and "
               "its DoH URL as the template.\n")
    out.append("## All providers\n")
    out.append(f"<details><summary>{len(results)} endpoints "
               f"({len(working)} working)</summary>\n")
    out.append("| Host | Base URL | Status | Latency | "
               "Consecutive failures |")
    out.append("|:---|:---|:---:|---:|---:|")
    for url in sorted(results, key=lambda u: (not results[u][0], u)):
        ok, latency, _reason = results[url]
        fails = history.get(url, {}).get("consecutive_failures", 0)
        out.append(f"| {host_of(url)} | {url} | "
                   f"{'✅' if ok else '❌'} | "
                   f"{str(latency) + ' ms' if ok else '—'} | {fails} |")
    out.append("\n</details>\n")
    out.append("## How this list is maintained\n")
    out.append("- [`check_doh.py`](check_doh.py) tests every endpoint "
               "monthly (RFC 8484 GET, then POST, then dns-json) and "
               "regenerates this README.")
    out.append("- [`data/status-history.json`](data/status-history.json) "
               "tracks consecutive failures; 20 in a row (20 months) "
               "moves a provider to the archive.")
    out.append("- [`data/curated.json`](data/curated.json) is the "
               "recommended table above; "
               "[`DoH provider URLs.txt`](DoH%20provider%20URLs.txt) "
               "is the full machine-readable list.")
    out.append("- Spec: [RFC 8484](https://tools.ietf.org/html/rfc8484). "
               "Contributions welcome — see "
               "[CONTRIBUTING.md](CONTRIBUTING.md).\n")
    return "\n".join(out)


def main():
    dry_run = "--dry-run" in sys.argv
    providers, junk = load_providers()
    curated = load_json(CURATED_FILE, [])
    history = load_json(HISTORY_FILE, {})
    archive = load_json(ARCHIVE_FILE, [])
    checked_at = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    targets = list(dict.fromkeys(providers + [c["doh"] for c in curated]))
    print(f"Checking {len(targets)} endpoints "
          f"({len(junk)} junk entries skipped)...")
    results = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(check_provider, u): u for u in targets}
        for fut in as_completed(futures):
            results[futures[fut]] = fut.result()
    working = sum(1 for r in results.values() if r[0])
    print(f"Working: {working}/{len(results)}")

    if dry_run:
        for c in curated:
            ok, latency, reason = results[c["doh"]]
            print(f"  {'OK ' if ok else 'FAIL'} {c['name']}: "
                  f"{latency} ms {reason}")
        return

    newly_archived = []
    for url, (ok, _latency, reason) in results.items():
        entry = history.setdefault(url, {"consecutive_failures": 0})
        entry["last_checked"] = checked_at
        entry["last_reason"] = reason
        if ok:
            entry["consecutive_failures"] = 0
            entry["last_ok"] = checked_at
        else:
            entry["consecutive_failures"] = \
                entry.get("consecutive_failures", 0) + 1
            if entry["consecutive_failures"] >= MAX_CONSECUTIVE_FAILURES:
                newly_archived.append(url)
    for url in newly_archived:
        archive.append({"url": url, "archived_at": checked_at,
                        "reason": history[url]["last_reason"],
                        "consecutive_failures":
                            history[url]["consecutive_failures"]})
        del history[url]
        results.pop(url, None)
    if newly_archived:
        print(f"Archived after {MAX_CONSECUTIVE_FAILURES} failures: "
              f"{newly_archived}")

    active = [u for u in providers if u not in newly_archived]
    PROVIDERS_FILE.write_text("\n".join(sorted(active)) + "\n",
                              encoding="utf-8")
    HISTORY_FILE.write_text(json.dumps(history, indent=1, sort_keys=True),
                            encoding="utf-8")
    ARCHIVE_FILE.write_text(json.dumps(archive, indent=1),
                            encoding="utf-8")
    README_FILE.write_text(
        generate_readme(curated, results, history, checked_at,
                        len(archive)), encoding="utf-8")
    print("README, history and provider list updated.")


if __name__ == "__main__":
    main()
