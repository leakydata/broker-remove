# Amone

- **Email:** legalq@quinstreet.com
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** amone.com
- **Priority: 1.**

## Status

- Current: `replied` (updated 2026-12-24)
- Note: 2026-12-24: found in a mailbox audit. The 2026-12-16 answer only links to QuinStreet forms that list certain states and require a residency declaration. No deletion offered by email.
- Earlier: 2026-12-16: QuinStreet's `ConsumerCompliance@quinstreet.com` replied
  "Confirmation of Delete Request" but did not actually confirm anything -
  it declines to action the emailed request directly and instead hands back
  four tokenized `privacy-central.securiti.ai` DSR portal links (Request to
  Know / Delete / Opt-Out / Correct), "based on your state of residence."
  This is the classic email-deflection shape, except they *did* supply a
  genuine ungated route rather than stonewalling. No CAPTCHA reported on the
  portal yet - unverified, since this project has no browser. Queued to
  `scripts/handoff.py` for a human to open the Delete and Opt-Out links and
  submit with the standard identifiers. Do not re-send the email; the portal
  is their stated channel now.
- Earlier: `submitted` (2026-11-21)
- Note: Backfilled - this playbook was missing despite the request having
  gone out (`validate.py` caught it as acted-on with no playbook). AmOne
  traced to its parent, QuinStreet Inc: QuinStreet's own web opt-out forms
  exclude [STATE] from the state-of-residence dropdown, so a
  delete/opt-out/suppression request was emailed instead, to QuinStreet's
  privacy and appeals address, subject "Privacy request: delete, opt out of
  sale/sharing, and suppress - [FIRST LAST] (AmOne and all QuinStreet
  brands)" - asked it to cover every QuinStreet-owned brand, not only AmOne.
  No reply recorded yet; re-read the thread (`gmail:1a1e857bd01f9650`)
  before chasing.

## Steps

1. **Do not use AmOne's own web form if your state is excluded from its
   dropdown** - email QuinStreet directly instead: `legalq@quinstreet.com`.
2. Ask explicitly that the request cover **every QuinStreet-owned brand**,
   not only AmOne - QuinStreet operates several lending/insurance
   comparison sites under one umbrella and a brand-scoped request can leave
   siblings untouched.
3. List every address, email and phone number ever used - a loan/insurance
   comparison lead is filed under whatever details were current when the
   inquiry was made.

## Gotchas

- The QuinStreet form also makes you declare your state of residence under penalty of perjury.
- **The state-of-residence dropdown on AmOne's own opt-out form excludes
  [STATE]** (and likely other states) - check the form before relying
  on it; if your state isn't listed, go straight to the email route above.
- **QuinStreet's compliance mailbox does not action email requests itself.**
  It replies with a "Confirmation of Delete Request" that reads like an
  acknowledgement but is actually a redirect to a `securiti.ai` DSR portal -
  four separate tokenized links for Know/Delete/Opt-Out/Correct. Treat this
  reply as a deflection, not a submission: nothing is deleted until the
  portal form itself is completed.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->
