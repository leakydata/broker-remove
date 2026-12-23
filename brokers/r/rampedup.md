# RampedUp

- **Email:** contact@rampedup.io (site-published — unverified until a reply arrives)
- **Email fallback (dead):** privacy@rampedup.io — the address on their CA data broker registration, but it is a restricted Google Workspace group that rejects outside mail
- **Opt-out:** https://basic.rampedup.io/app/donotsell
- **Method:** web form, with an "I'm not a robot" box. No account needed.
- **Domain:** rampedup.io
- **Priority: 2.**

## Status

- Current: `captcha_blocked` (updated 2026-12-23)
- Note: 2026-12-22: the opt-out form at basic.rampedup.io/app/donotsell opens without an account and covers opt-out and deletion together. Filled in; the human check and Submit are left. The earlier unreachable status was wrong.

## Steps

1. Do not email at all. `contact@rampedup.io` is an unmonitored inbox that
   auto-replies to everything; `privacy@rampedup.io` is a restricted Google
   Group that bounces regardless of message content.
2. Use `https://basic.rampedup.io/app/donotsell` directly. It needs an email
   address and a country; name and phone are optional (checked 2026-12-22).

## Gotchas

- **One request covers one email address.** Send the form once for each. It handles the opt-out and the deletion together.
- **They may ask you to confirm by email.** Their policy says requests are confirmed by email and answered within 30 days.

- **The CA registration address is a Google Group, not a mailbox.** This is the recurring "internal-only distribution group" bounce class: it looks like any other 550 but Gmail's own delivery-failure text names it explicitly ("group you tried to contact ... may not exist, or you may not have permission to post"). The fix is the same every time — find a second address on the broker's own site, not a variant guess.
- **Neither published email address is actually monitored.** One is a dead
  Google Group, the other auto-replies "not a monitored inbox" to everything
  including a properly formatted opt-out letter. The portal is not a
  fallback here — it's the only route.

## Verification

No confirmation yet — pending the do-not-sell portal submission. No stated
timeframe found; ask when submitting.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** RampedUp
- **Registered address:** 1551 Dunwoody Village Parkway,, Dunwoody, GA,
  30338
- **Filed contact email:** privacy@rampedup.io
- **Filed phone:** 8882783433
- **Website:** rampedup.io

*Source: `data/registries/registry.csv`.*

## If they ignore you

Work down this list. Each rung costs them more than the one above it.

1. **Reply in the existing thread** after the statutory deadline. California
   allows 45 days for a deletion request (Cal. Civ. Code 1798.130), extendable
   once by a further 45 with notice. Quote the date you first wrote.
2. **Write to the legal entity at the registered address above**, by post, if
   email has failed. A letter to the address of record is harder to lose than a
   support ticket, and it establishes a paper trail.
3. **Complain to the California Attorney General**, who administers the data
   broker registry: <https://oag.ca.gov/contact/consumer-complaint-against-business-or-company>.
   A broker's registration is what obliges it to answer; a complaint referencing
   the registry entry is the pressure point.
4. **Complain to the FTC**: <https://reportfraud.ftc.gov>. Useful for a pattern
   of non-response rather than a single case.
5. **Your own state Attorney General.** Many states with no comprehensive
   privacy statute still have consumer-protection powers and will take a
   complaint about a business that ignores its own published policy.

**What not to bother with:** phoning a support line to argue. The person who
answers cannot change the policy and did not write it. The registry entry, the
statutory deadline and the regulator are what actually move a company.
