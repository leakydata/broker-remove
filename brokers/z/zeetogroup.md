# ZeetoGroup, LLC

- **Opt-out:** https://privacyportal.onetrust.com/webform/06e3ef68-7a5d-49e9-8d24-7d52841ec504/6ba3bd2d-d4eb-41d5-b97e-554ff093fe0d
- **Email:** support@zeetogroup.com — **dead domain, hard-bounces**
- **Method:** web_form — their OneTrust form is the only working route; see Gotchas.
- **Domain:** zeeto.io
- **Priority: 2.**

## Status

- Current: `manual_required` (updated 2026-12-21)
- Note: 2026-12-21: support@zeetogroup.com hard-bounced (Gmail 5.1.3, "no such user"). Direct DNS lookup confirms `zeetogroup.com` has no A record at all -- NXDOMAIN, not merely a bad mailbox. Fetched ZeetoGroup's live privacy policy at zeeto.io (the operating domain, which does resolve) and it still names support@zeetogroup.com as the sole contact for requests, appeals and children's-privacy questions -- the legal entity's own domain died out from under its own published policy, and nobody updated the page. Live alternatives per that same policy: the OneTrust webform above (policy calls it "fastest"), or postal mail to ZeetoGroup, LLC, Attn: Privacy, 3131 West Bolt Street, Unit A19, Fort Worth, TX 76110. No working email route exists. Handoff queued for the web form.
- Earlier: 2026-12-20: Sent statutory deletion/opt-out letter (tx_data_broker_registry-verified contact), category-tailored per _CATEGORY_VARIANTS.md. Bounced.

## Steps

1. Do NOT email support@zeetogroup.com -- confirmed dead domain (NXDOMAIN), not just a bad mailbox.
2. Use the OneTrust webform above, or write postal mail to the Fort Worth address.

## Gotchas

- **A privacy policy can be wrong about its own contact address.** This is a sharper case than the usual "guessed address bounces" problem CONTRIBUTING.md warns about: the address was correct as filed, correct per the company's own live, currently-published policy page -- and the domain it lives on has simply stopped existing. Fetching the policy page to verify the address, as CONTRIBUTING recommends, would NOT have caught this; only actually sending and checking for a bounce did.
- ad-tech/audience-data variant sent (cookie IDs, MAIDs, hashed email, audience segments, cross-context opt-out) -- never delivered, so unknown whether this company would have engaged with it.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->
