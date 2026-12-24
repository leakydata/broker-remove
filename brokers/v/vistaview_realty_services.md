# VISTAVIEW REALTY SERVICES LLC

- **Opt-out:** https://www.vistaview.ai/privacy/consumer-rights
- **Email:** [named individual]@vistaview.ai (verified; full address in `data/brokers.csv`)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** vistaview.ai
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-12-20)
- Note: Replied same thread 2026-12-19/20 (sender "Vamshi V", stated completion
  date 2026-12-19): "We have completed your request. We have added your email
  addresses, phone number and street address to our suppression list, so any
  matching record is excluded and nothing matching them will be shown, sold or
  shared in the future... We do not sell or share your personal information."
  Also offered to check a specific property address on request, cc'd
  `info@vistaview.ai`. This is an affirmative suppression statement, not a form
  "thank you" — treated as `confirmed`.
- Earlier: `submitted` (2026-12-19) — sent statutory deletion/opt-out letter to
  vamshi@vistaview.ai (tx_data_broker_registry-verified contact).

## Steps

1. Email `vamshi@vistaview.ai` (the TX-registry filed contact) with a written
   statutory request. No web form needed — they process by email and replied
   same-business-day.
2. List every email, phone and address, not just current ones.
3. Ask whether any record came from public county filings — theirs does, by
   their own statement, and the suppression entry is what keeps such a record
   off the site going forward (re-ingest from the county would otherwise
   reintroduce it).

## Gotchas

- Lead-gen/locator-style company. Letter asked them to identify any purchaser
  the record was sold/delivered to and pass the deletion request downstream,
  since removing their own copy does nothing about copies already delivered —
  not addressed in the reply; worth asking again if this ever reopens.
- **Source data includes county public records** (property/real-estate
  filings). Their reply treats the suppression list as the mechanism that
  keeps such a re-scraped record off the display, which matches the general
  "suppression survives re-ingest" pattern in `_SILENT_FAILURES.md`.
- Replied to all three keys at once (email, phone, street address) without
  being asked to confirm which matched — a cleaner-than-average response for
  a priority-2 registry row.

## Verification

Re-check `vistaview.ai` for the subject's address in ~60–90 days to confirm the
suppression survives a later data refresh; no self-serve search page was
offered.
