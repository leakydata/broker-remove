#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Look up one broker by id, name or domain, without loading the whole registry.

    ./lookup.py spokeo
    ./lookup.py "data axle"
    ./lookup.py truepeoplesearch.com --json

Prints how to reach them, how much that route can be trusted, any known-dead
address, the playbook to read, and -- if you have a workspace -- your own status.
"""

import argparse
import json
import re
import sys

from paths import ROOT, playbook, state  # noqa: E402

FIELDS = ("name", "domain", "priority", "method", "optout_url", "email_to",
          "route_evidence", "needs_email_confirm", "parent", "notes")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def load(path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def find(query, brokers):
    """Exact id, name or domain first; substring matches only if none."""
    q = norm(query)
    if not q:
        return []
    keys = {b["id"]: {norm(b["id"]), norm(b.get("name")), norm(b.get("domain"))}
            for b in brokers}
    exact = [b for b in brokers if q in keys[b["id"]]]
    return exact or [b for b in brokers if any(q in k for k in keys[b["id"]])]


def find_elsewhere(query, brokers):
    """Nothing by id, name or domain: a legal name, a parent, the site an
    address or form is on, then any playbook that mentions the query. Companies
    rename and sites move, and the new name is often written only there."""
    q = norm(query)
    if len(q) < 4:
        return []
    fields = ("legal_name", "parent", "family", "optout_url", "email_to", "email_alt")
    hits = [b for b in brokers if any(q in norm(b.get(k)) for k in fields)]
    if hits:
        return hits
    word = re.compile(r"(?<![a-z0-9])" + re.escape(query.strip().lower()) + r"(?![a-z0-9])")
    for b in brokers:
        pb = playbook(b["id"])
        if pb.exists() and word.search(" ".join(pb.read_text().lower().split())):
            hits.append(b)
    return hits


def main():
    ap = argparse.ArgumentParser(description="look up a broker")
    ap.add_argument("query", help="id, name or domain (partial is fine)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--limit", type=int, default=5)
    a = ap.parse_args()

    reg = load(ROOT / "data" / "brokers.json", {}).get("brokers")
    if reg is None:
        sys.exit("data/brokers.json is missing: run scripts/build_registry.py")
    dead = load(ROOT / "data" / "dead_addresses.json", {}).get("addresses", {})
    mine = load(state("removal_status.json"), {})

    hits = find(a.query, reg)
    indirect = not hits
    if indirect:
        hits = find_elsewhere(a.query, reg)
    out = []
    for b in hits[:a.limit]:
        row = {"id": b["id"]}
        row.update({k: b[k] for k in FIELDS if b.get(k) not in (None, "")})
        d = dead.get((b.get("email_to") or "").lower())
        if d:
            row["email_is_dead"] = d.get("kind", True)
        pb = playbook(b["id"])
        if pb.exists():
            row["playbook"] = str(pb.relative_to(ROOT))
        if b["id"] in mine:
            row["your_status"] = mine[b["id"]].get("status")
        out.append(row)

    if a.json:
        print(json.dumps({"matches": len(hits), "indirect": indirect and bool(hits),
                          "results": out}, indent=2))
    elif not hits:
        print(f"no broker matches {a.query!r}")
    else:
        if indirect:
            print(f"no id, name or domain matches {a.query!r}; mentioned by:")
        for row in out:
            print()
            for k, v in row.items():
                print(f"{k:20} {v}")
        if len(hits) > len(out):
            print(f"\n{len(hits) - len(out)} more match(es): "
                  f"{', '.join(b['id'] for b in hits[a.limit:a.limit + 12])}")
    return 0 if hits else 1


if __name__ == "__main__":
    sys.exit(main())
