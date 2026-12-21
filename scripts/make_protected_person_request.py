#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Generate a protected-person removal request for current or former law
enforcement officers, judges, and public officials.

Several brokers (PeopleConnect, LexisNexis, Whitepages) run a protected-person
track that is broader and faster than the ordinary consumer opt-out. It is
usually offered as company policy rather than compelled by statute, and most
programs explicitly cover *retired* as well as active personnel.

Accuracy matters more here than in an ordinary opt-out. State the role, the
dates, and whether it has ended. Do not describe a former role in the present
tense, and do not cite a statute as compelling removal when it does not.
A request that overstates gets declined, and the broker keeps the record.

Only use this if the role is real. There are deliberately no defaults for the
role or its dates: a default would put somebody else's claim in your letter.

Usage:
    ./make_protected_person_request.py --to privacy@peopleconnect.us \\
        --role "police officer" --end-year 2020       # a role that has ended
    ./make_protected_person_request.py --to privacy@peopleconnect.us \\
        --role "municipal court judge" --current      # a role you hold now
"""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
from paths import state, outbox  # noqa: E402
OUTDIR = outbox()

# Per-state supporting authority. These establish that the state treats the
# officer's home address as protected. They bind government agencies, not
# private brokers -- so they are offered as SUPPORT for a policy-based request,
# never as a claim that the broker is legally compelled.
STATE_AUTHORITY = {
    "PA": (
        "Pennsylvania's Right-to-Know Law exempts the home address of a law\n"
        "enforcement officer or judge from public disclosure\n"
        "(65 P.S. 67.708(b)(6))."
    ),
}

TEMPLATE = """To: {to}
Subject: Protected Person Removal Request — {name}, {status_word}{role}, {state}

To the Privacy / Legal Team at {broker},

I am requesting removal of my personal information under your protected person
policy for judges, law enforcement officers, and public officials.

PROTECTED STATUS
  Role:            {role}
  Jurisdiction:    {state}
  Status:          {status_line}
  Basis:           {basis_label}

{tense_note}

{authority_block}IDENTIFYING INFORMATION
  Full name:       {name}
  Date of birth:   {dob}
  City / State:    {city}, {state}
  Phone:           {phone}
  Home address:    {street}
                   {city}, {state} {zipc}
  Email addresses: {emails}
{prior_block}

REQUESTED ACTION
  1. Remove or suppress my home address, phone number, and associated records
     from all public-facing products and search results.
  2. Apply the removal across every property you operate, not only the site
     where my record was found.
  3. Suppress the record against reintroduction from future data sources.
  4. Confirm in writing once complete.

Please send all correspondence to {contact}.

If you are unable to process this under your protected person policy, please
treat it in the alternative as an ordinary consumer deletion and opt-out
request, and tell me which basis you applied.

Regards,
{name}
{contact}
"""


def _prior_block(p):
    """Prior addresses and old numbers are how brokers index records; a search
    limited to current details returns a partial result the broker can honestly
    call complete."""
    out = []
    if p.get("prior_addresses"):
        out.append("  Prior addresses:")
        out += [" " * 19 + a for a in p["prior_addresses"]]
    if p.get("prior_phones"):
        out.append("  Prior phone numbers:")
        out += [" " * 19 + n for n in p["prior_phones"]]
    return ("\n" + "\n".join(out) + "\n") if out else "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--to", required=True)
    ap.add_argument("--broker", default="your organization")
    ap.add_argument("--slug", default="protected_person")
    ap.add_argument("--role", required=True,
                    help='the protected role, e.g. "police officer"')
    when = ap.add_mutually_exclusive_group(required=True)
    when.add_argument("--end-year", help="year your service in the role ended")
    when.add_argument("--current", action="store_true",
                      help="you hold the role now")
    ap.add_argument("--dob", help="defaults to date_of_birth in your profile")
    args = ap.parse_args()

    p = json.loads(state("profile.json").read_text())
    us_state = p["state"].upper()
    dob = args.dob or p.get("dob_display") or p.get("date_of_birth") \
        or "<REQUIRED — fill in before sending>"
    emails = [e.lower() for e in p.get("all_emails") or [p["email"]]]
    # No recorded authority means no section at all: the letter must never say a
    # jurisdiction protects something without naming what says so.
    authority = STATE_AUTHORITY.get(us_state)
    authority_block = "" if not authority else (
        "SUPPORTING AUTHORITY\n"
        + "\n".join("  " + ln for ln in authority.splitlines())
        + "\n\nI am not asserting that this statute compels you to act. I offer it "
          "as evidence\nthat my jurisdiction treats the home address of a person in "
          "this role as\nprotected information.\n\n")
    if args.current:
        status_word, status_line = "", "Current — I hold this role now"
        tense_note = ("I am submitting under your published policy for people "
                      "currently serving in this role.")
    else:
        status_word = "former "
        status_line = f"Former — service ended {args.end_year}"
        tense_note = ("I want to be precise that this role has ended; I am not "
                      "claiming to be serving\nnow. I am submitting under your "
                      "published policy, on the basis that it covers\nformer as "
                      "well as active personnel.")

    body = TEMPLATE.format(
        to=args.to,
        broker=args.broker,
        name=f"{p['first_name'].title()} {p['last_name'].title()}",
        role=args.role,
        state=us_state,
        status_word=status_word,
        status_line=status_line,
        tense_note=tense_note,
        basis_label=f"{'Current' if args.current else 'Former'} {args.role}",
        authority_block=authority_block,
        dob=dob,
        city=p["city"].title(),
        phone=p["phone_number"],
        street=p["address"],
        zipc=p["zip_code"],
        emails=("\n" + " " * 19).join(emails),
        prior_block=_prior_block(p),
        contact=(p.get("confirmation_email") or p["email"]).lower(),
    )

    OUTDIR.mkdir(parents=True, exist_ok=True)
    path = OUTDIR / f"{args.slug}.eml.txt"
    path.write_text(body)
    print(f"wrote {path}")
    if "REQUIRED" in dob:
        print("\n  NOTE: date of birth is still a placeholder. Most protected-person\n"
              "  programs require it to locate records. Fill it in before sending.")


if __name__ == "__main__":
    main()
