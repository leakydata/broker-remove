#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Keep the contact lines at the top of each playbook in step with the registry.

A playbook's first lines (Opt-out, Email, Method) are copied from the registry
when the page is created. When an address was corrected later, the registry
changed and the page did not: on 2026-12-24, 120 pages still showed an address
that had since been replaced, and 116 named the wrong method. People and agents
read the page first, so they would have written to the wrong place.

A page also has to say when its address is dead: on 2026-12-26, 23 pages still
called an address "verified" after mail to it had bounced for good.

This rewrites only those lines, and only from the registry. It leaves alone:
  - an Email line that says something other than an address, because somebody
    wrote it on purpose ("refused; use the form");
  - a Method line with its own explanation;
  - an Email line whose replacement is not verified;
  - an Opt-out line when the registry has no page to offer.
Everything below the header is never touched. scripts/gate.sh runs it.

Usage:
    python3 scripts/sync_playbook_headers.py            # show what differs
    python3 scripts/sync_playbook_headers.py --apply    # fix it
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import playbook  # noqa: E402
from scaffold_playbook import METHOD_NOTE, _publishable  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ADDR = re.compile(r"(?:\[named individual\]|[\w.+-]+)@[\w.-]+\w")
BOUNCED = " — **bounced, do not use**"
STOCK = re.compile(r"\s*(\(verified\)|— \*\*bounced, do not use\*\*|— \*\*unverified, may bounce\*\*|"
                   r"\(verified; full address in `data/brokers\.csv`\))?\s*")


def email_line(b):
    shown = _publishable(b["email_to"])
    if shown.startswith("[named"):
        return f"{shown} (verified; full address in `data/brokers.csv`)"
    return f"{shown} (verified)"


def fix(text, b):
    """Return the text with its header lines brought up to date."""
    cut = text.find("\n## ")
    head, body = (text, "") if cut < 0 else (text[:cut], text[cut:])

    method = b.get("method")
    if method in METHOD_NOTE:
        m = re.search(r"(?m)^- \*\*Method:\*\* ([a-z_]+) — ([^\n]*)$", head)
        if m and m[1] != method and m[2] in METHOD_NOTE.values():
            head = (head[:m.start()] + f"- **Method:** {method} — {METHOD_NOTE[method]}"
                    + head[m.end():])

    if b.get("email_to") and b.get("email_verified"):
        m = re.search(r"(?m)^- \*\*Email:\*\* ([^\n]*)", head)
        want = email_line(b)
        if m:
            a = ADDR.match(m[1].strip("`"))
            same = a and a[0].lower() == b["email_to"].lower()
            stock = a and STOCK.fullmatch(m[1].strip("`")[a.end():])
            if stock and m[1] != want and (not same or m[1].endswith(BOUNCED)):
                head = head[:m.start(1)] + want + head[m.end(1):]
        else:
            k = re.search(r"(?m)^- \*\*Method:\*\*", head)
            if k:
                head = head[:k.start()] + f"- **Email:** {want}\n" + head[k.start():]

    elif b.get("email_to") and b.get("email_verified_by") == "bounced":
        m = re.search(r"(?m)^- \*\*Email:\*\* (\S+) \(verified\)$", head)
        if m and m[1].strip("`").lower() == b["email_to"].lower():
            head = head[:m.start()] + f"- **Email:** {m[1]}{BOUNCED}" + head[m.end():]

    url = b.get("optout_url")
    if url:
        m = re.search(r"(?m)^- \*\*Opt-out:\*\*[ \t]*(\S*)[ \t]*$", head)
        if m and m[1] != url:
            head = head[:m.start()] + f"- **Opt-out:** {url}" + head[m.end():]
        elif not re.search(r"(?m)^- \*\*Opt-out:\*\*", head):
            k = re.search(r"(?m)^- \*\*(Email|Method):\*\*", head)
            if k:
                head = head[:k.start()] + f"- **Opt-out:** {url}\n" + head[k.start():]
    return head + body


def main():
    apply = "--apply" in sys.argv[1:]
    rows = json.loads((ROOT / "data" / "curated_brokers.json").read_text())["brokers"]
    changed = []
    for b in rows:
        path = playbook(b["id"])
        if not path.exists():
            continue
        old = path.read_text()
        new = fix(old, b)
        if new != old:
            changed.append(b["id"])
            if apply:
                path.write_text(new)
    print(f"{len(changed)} playbook header(s) {'updated' if apply else 'out of date'}")
    if not apply:
        for i in changed[:40]:
            print("  ", i)
    return 0


if __name__ == "__main__":
    sys.exit(main())
