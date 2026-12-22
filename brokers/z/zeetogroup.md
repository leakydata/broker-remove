# ZeetoGroup, LLC

- **Opt-out:** none working; the OneTrust form in their policy is withdrawn (2026-12-21)
- **Email:** support@zeetogroup.com and legal@zeeto.io — **both hard-bounce**
- **Method:** postal mail only; see Status.
- **Domain:** zeeto.io
- **Priority: 2.**

## Status

- Current: `manual_required` (updated 2026-12-21)
- Note: 2026-12-21: Both published electronic routes are dead. The OneTrust form linked from their policy says "The requested content is no longer available", and legal@zeeto.io, the policy's other contact, hard-bounced. Only postal mail is left: ZeetoGroup, Attn: Legal Department, 3131 W Bolt St #A19, Fort Worth, TX 76110.
- Earlier: 2026-12-21: support@zeetogroup.com hard-bounced (Gmail 5.1.3, "no such user"). Direct DNS lookup confirms `zeetogroup.com` has no A record at all -- NXDOMAIN, not merely a bad mailbox. Fetched ZeetoGroup's live privacy policy at zeeto.io (the operating domain, which does resolve) and it still names support@zeetogroup.com as the sole contact for requests, appeals and children's-privacy questions -- the legal entity's own domain died out from under its own published policy, and nobody updated the page. Live alternatives per that same policy: the OneTrust webform above (policy calls it "fastest"), or postal mail to ZeetoGroup, LLC, Attn: Privacy, 3131 West Bolt Street, Unit A19, Fort Worth, TX 76110. No working email route exists. Handoff queued for the web form.
- Earlier: 2026-12-20: Sent statutory deletion/opt-out letter (tx_data_broker_registry-verified contact), category-tailored per _CATEGORY_VARIANTS.md. Bounced.

## Steps

1. Do NOT email support@zeetogroup.com -- confirmed dead domain (NXDOMAIN), not just a bad mailbox.
2. Do NOT email legal@zeeto.io either -- it hard-bounces too (2026-12-21), and the OneTrust form is withdrawn.
3. Write to ZeetoGroup, Attn: Legal Department, 3131 W Bolt St #A19, Fort Worth, TX 76110.

## Gotchas

- **A privacy policy can be wrong about its own contact address.** This is a sharper case than the usual "guessed address bounces" problem CONTRIBUTING.md warns about: the address was correct as filed, correct per the company's own live, currently-published policy page -- and the domain it lives on has simply stopped existing. Fetching the policy page to verify the address, as CONTRIBUTING recommends, would NOT have caught this; only actually sending and checking for a bounce did.
- ad-tech/audience-data variant sent (cookie IDs, MAIDs, hashed email, audience segments, cross-context opt-out) -- never delivered, so unknown whether this company would have engaged with it.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->
