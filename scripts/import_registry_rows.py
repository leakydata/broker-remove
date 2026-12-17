#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Add registrants from a state data-broker registry that has no CSV download.

import_state_registries.py handles California, which publishes CSVs. Texas,
Vermont and Oregon only offer a search page, so their rows have to be pulled
out of a browser first (docs/STATE_REGISTRIES.md has the snippet for Texas).
Save them one per line as

    Legal name | contact email | website | consumer-rights URL

and run

    uv run scripts/import_registry_rows.py data/registries/tx_registry.txt --state TX
    uv run scripts/import_registry_rows.py data/registries/tx_registry.txt --state TX --apply

A row is skipped when its website domain, its email domain or its normalised
name already belongs to a broker in data/brokers.json, so re-running it after a
fresh pull only adds what is new. Known brokers are never modified.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from import_state_registries import norm_name, slug_of  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CURATED = ROOT / "data" / "curated_brokers.json"
REGISTRY = ROOT / "data" / "brokers.json"

FREE = {"gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "aol.com",
        "icloud.com", "protonmail.com", "proton.me"}
PORTALS = ("onetrust.com", "termly.io", "trustarc.com", "transcend.io", "osano.com")


def reg_domain(host):
    """Registrable domain: www.foo.co.uk -> foo.co.uk, a.b.foo.com -> foo.com."""
    h = (host or "").lower().strip()
    for pre in ("https://", "http://"):
        h = h.removeprefix(pre)
    h = h.split("/")[0].split(",")[0].split()[0] if h.split() else ""
    h = h.removeprefix("www.")
    p = h.split(".")
    if len(p) < 2:
        return h
    if p[-2] in ("co", "com", "org", "net") and len(p) > 2 and len(p[-1]) == 2:
        return ".".join(p[-3:])
    return ".".join(p[-2:])


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rows", help="pipe-separated file: name | email | site | rights URL")
    ap.add_argument("--state", required=True, help="two-letter state code, e.g. TX")
    ap.add_argument("--apply", action="store_true", help="write to curated_brokers.json")
    args = ap.parse_args()
    st = args.state.upper()

    brokers = json.loads(REGISTRY.read_text())["brokers"]
    known_dom, known_name = set(), set()
    for b in brokers:
        if b.get("domain"):
            known_dom.add(reg_domain(b["domain"]))
        for k in ("email_to", "email_alt"):
            e = b.get(k) or ""
            if "@" in e:
                d = reg_domain(e.split("@")[1])
                if d not in FREE:
                    known_dom.add(d)
        if b.get("name"):
            known_name.add(norm_name(b["name"]))
    have_ids = {b["id"] for b in brokers}

    new = []
    for line in Path(args.rows).read_text().splitlines():
        parts = [x.strip() for x in line.split("|")]
        if len(parts) < 3 or not parts[0]:
            continue
        name, email, site = parts[0], parts[1].lower(), parts[2]
        rights = parts[3] if len(parts) > 3 else ""
        site_d = reg_domain(site)
        mail_d = reg_domain(email.split("@")[1]) if "@" in email else ""
        if (site_d in known_dom or (mail_d and mail_d not in FREE and mail_d in known_dom)
                or norm_name(name) in known_name):
            continue
        dba = None
        for sep in (" d/b/a ", " dba ", " DBA ", " D/B/A "):
            if sep in name:
                name, dba = name.split(sep, 1)
                break
        rights_url = ""
        if rights and rights.upper() != "N/A":
            rights_url = rights if rights.startswith("http") else "https://" + rights
            # A bare homepage filed as the "consumer rights link" is not a route.
            if rights_url.rstrip("/").count("/") < 3 and not any(p in rights_url for p in PORTALS):
                rights_url = ""
        new.append({
            "id": slug_of(dba or name),
            "name": (dba or name).strip(),
            "domain": site_d or mail_d,
            "priority": 2,
            "method": "email" if email else "unknown",
            "optout_url": rights_url,
            "needs_email_confirm": None,
            "source": f"{st.lower()}_data_broker_registry",
            "optery_slug": None,
            "email_to": email or None,
            "email_verified": bool(email),
            "email_verified_by": f"{st.lower()}_data_broker_registry" if email else None,
            "registry_states": [st],
            "legal_name": name.strip() if dba else None,
        })

    print(f"{len(new)} registrant(s) not already in the registry")
    for r in new:
        print(f"  NEW  {r['id']:34} {r['domain']:28} {r['email_to'] or '-'}")
    if not args.apply:
        print("\n(dry run - pass --apply to write these to data/curated_brokers.json)")
        return 0

    d = json.loads(CURATED.read_text())
    have_ids |= {b["id"] for b in d["brokers"]}
    added = 0
    for r in new:
        if not r["id"] or r["id"] in have_ids:
            continue
        d["brokers"].append(r)
        have_ids.add(r["id"])
        added += 1
    CURATED.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    print(f"\nadded {added} broker(s) - now run scripts/build_registry.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
