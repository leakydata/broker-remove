# Versant Media

- **Opt-out:** https://privacyportal.onetrust.com/webform/941b48f1-4637-4ecd-b01d-629494daf8b2/6d056e9f-08d3-433f-a209-afb06bb411c6
- **Email:** privacy@versantmedia.com (sends people outside CA and CO to the portal)
- **Method:** web_form_captcha — OneTrust form with a reCAPTCHA box.
- **Domain:** versantmedia.com
- **Priority: 2.**

## Status

- Current: `acknowledged` (updated 2026-12-24)
- Note: 2026-12-24: the deletion for Fandango was reported processed, one day after verification. Golf Channel was done on 12-23. The other brand groups are still open.
- Earlier: 2026-12-23: opt-out (67BLFM377F) and deletion both sent and verified. One deletion for all brands is split into separate requests per brand group; Golf Channel was reported processed 17 seconds after verification, the rest are open.
- Earlier: 2026-12-23: the opt-out form and the separate deletion form are both filled in and waiting on a robot box.

## Steps

1. Open the opt-out form. Every state is offered.
2. Pick the state **first**. Doing so inserts an "I am a (an)" question above
   the brand buttons and moves everything below it, so check the values again.
3. Choose "Consumer" and "All brands", fill in the name and email, tick the box.
4. Deletion is a separate form:
   https://privacyportal.onetrust.com/webform/941b48f1-4637-4ecd-b01d-629494daf8b2/b932d7e5-941a-4129-bb6b-c3401136941b
   Read its warning first. Deleting can permanently remove Fandango or Vudu
   purchases, GolfNow bookings, credits and gift cards. If you use any of these,
   choose only the other brands.

## Gotchas

- **One request becomes one per brand.** Each brand then gets its own reference and closes separately. Read the deletion warning first: accounts, purchases and credits at its brands can be lost.



**This is a spin-off, not a rebrand — old letters to the parent bounce logically
even when they don't bounce technically.** TeamUnify LLC was described on its
own site as an NBC Sports / NBCUniversal company. Writing to `privacy@nbcuni.com`
did not fail — it got a real, fast reply — but the reply was "that's not our
brand anymore." NBCUniversal spun off a group of media properties as Versant
Media, and TeamUnify went with it. **The lesson generalizes: a company
description on a broker's own site can be stale even when the site itself is
current.** If a parent company's privacy team redirects you to a successor
entity, that redirect is worth more than the original site copy — take it at
face value and write to the new entity, don't re-verify the old one.

**The email route is explicitly scoped to CA/CO residents, with everyone else
routed to a portal.** NBCUniversal's reply named `privacy@versantmedia.com` as
the route for "California and Colorado residents or their authorized agents"
and pointed all other countries to an "Individual Rights Request portal." This
project's subject is a [STATE] resident, so strictly the named channel
does not apply to them. Wrote anyway, disclosed the [STATE] residency up front rather
than staying silent about it, and invoked the fallback clause (honor as
company policy if statute doesn't reach you) — that is the correct way to use
an out-of-scope email channel: transparently, not by omission. Watch for
whether Versant answers a [STATE] resident by email at all, or insists on
the portal once residency is disclosed.

## Verification

Watch for a reply from privacy@versantmedia.com. If it insists on the portal
route because of the disclosed [STATE] residency, that's a data point for this
file — record whether the portal itself asks for a state, and whether
[STATE] is even an option in its dropdown.
