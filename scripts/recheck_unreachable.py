#!/usr/bin/env python3
"""Look again at brokers written off as unreachable or failed.

A bounced address is often the only reason a broker was given up on. Sites get
rebuilt, and many now publish an address or form that did not exist, or was not
found, the first time. On 2026-12-22 a scan of 63 written-off brokers found a new
route, or an answer already given elsewhere, for 11 of them.

Reads public pages only, sends nothing, and changes no status.

    python3 scripts/recheck_unreachable.py                     # last touched 60+ days ago
    python3 scripts/recheck_unreachable.py --days 0 --id foo   # one broker

"new" lists addresses that are not mentioned anywhere in the broker's history.
Before writing to one, search the mailbox: a sister company may already have
answered.
"""
import argparse
import datetime as dt
import html
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin

from paths import ROOT, state

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140 Safari/537.36"
LINK = re.compile(r"""<a[^>]+href=["']([^"'#]+)["'][^>]*>(.*?)</a>""", re.I | re.S)
WANTED = re.compile(r"privac|opt.?out|do.?not.?sell|ccpa|remov|contact|your.+choices", re.I)
FORMS = re.compile(r"opt.?out|do.?not.?sell|privacy-?request|onetrust|datagrail|transcend"
                   r"|jotform|hsforms|forms\.gle|docs\.google|typeform", re.I)
ADDRESS = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]*[a-z]{2,}")
NOT_ADDRESS = re.compile(r"\.(png|jpe?g|svg|gif|webp|css|js)$|sentry|example|wixpress|@2x|domain\.com")


def fetch(url):
    try:
        run = subprocess.run(["curl", "-sL", "-m", "15", "-A", UA, "-w", "\n@@%{http_code} %{url_effective}", url],
                             capture_output=True, timeout=25)
    except subprocess.TimeoutExpired:
        return "000", url, ""
    body, _, tail = run.stdout.decode(errors="replace").rpartition("\n@@")
    code, _, final = tail.partition(" ")
    return code, final, body


def addresses(page):
    found = set(ADDRESS.findall(html.unescape(page)))
    for code in re.findall(r'data-cfemail="([0-9a-f]+)"', page):   # Cloudflare-hidden address
        raw = bytes.fromhex(code)
        found.add("".join(chr(c ^ raw[0]) for c in raw[1:]))
    return {a.lower() for a in found if not NOT_ADDRESS.search(a.lower())}


def scan(domain):
    code, final, page = fetch("https://" + domain)
    if code == "000":
        code, final, page = fetch("https://www." + domain)
    if code == "000":
        return code, final, set(), []
    found, pages = addresses(page), {}
    for href, text in LINK.findall(page):
        if WANTED.search(href + re.sub(r"<[^>]+>", " ", text)):
            pages[urljoin(final, html.unescape(href))] = None
    routes = {u for u in pages if FORMS.search(u)}
    for url in [u for u in pages if u.startswith("http")][:7]:
        _, landed, inner = fetch(url)
        found |= addresses(inner)
        routes |= {urljoin(landed, html.unescape(h)) for h, _ in LINK.findall(inner) if FORMS.search(h)}
    routes = {r for r in routes if not re.search(r"google\.com/dlpage|aboutads|networkadvertising|adnxs", r)}
    return code, final, found, sorted(routes)[:8]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--days", type=int, default=60, help="skip rows touched more recently (default 60)")
    ap.add_argument("--id", help="check one broker, whatever its status")
    args = ap.parse_args()

    registry = json.load(open(ROOT / "data" / "brokers.json"))
    registry = registry.get("brokers", registry) if isinstance(registry, dict) else registry
    domain = {b["id"]: b.get("domain") for b in (registry.values() if isinstance(registry, dict) else registry)}
    status = json.load(open(state("removal_status.json")))
    status = status.get("brokers", status)
    cutoff = (dt.date.today() - dt.timedelta(days=args.days)).isoformat()

    ids = [args.id] if args.id else [
        k for k, v in status.items()
        if v.get("status") in ("unreachable", "failed") and (v["history"][-1].get("at") or "")[:10] <= cutoff]
    ids = [i for i in ids if domain.get(i)]
    with ThreadPoolExecutor(10) as pool:
        for i, (code, final, found, routes) in zip(ids, pool.map(lambda i: scan(domain[i]), ids)):
            seen = json.dumps(status.get(i, {})).lower()
            new = sorted(a for a in found if a not in seen)
            if new or routes:
                print(f"{i}  [{code}] {final}")
                if new:
                    print("    new:  ", ", ".join(new[:8]))
                for r in routes:
                    print("    route:", r[:140])
    print(f"\n{len(ids)} checked. Only sites with something to try are listed.")


if __name__ == "__main__":
    main()
