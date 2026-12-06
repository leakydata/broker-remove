# Delivr.ai Inc

- **Email:** support@delivr.ai (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** delivr.ai
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-12-06)
- Note: 2026-12-06 07:24 UTC: completion confirmation arrived, but through a
  *third* channel — `noreply@trustcenter.to`, a Concord-branded privacy-request
  platform, not `support@delivr.ai` or `privacy@mail.delivr.ai`, the two
  addresses the earlier exchange used. Subject "Your Do Not Sell or Share
  Request at Delivr.ai was Resolved": "Your privacy request has been
  processed. The email address associated with your request has been added
  to our suppression list, and we no longer serve or share the associated
  data." This is the completion they promised for 2026-11-28 (eight days
  late, no notice of the slip). Reads as suppression of sale/sharing tied to
  the email address specifically, not a stated full-record deletion — worth
  a follow-up if a listing with this email reappears. No reply address or
  ticket number given, so there is nothing to chase further; treating this as
  the broker-issued artifact the `confirmed` status requires.
- Earlier: Recorded 2026-11-16 from Gmail: privacy@mail.delivr.ai wrote 09-26 that sale/sharing has stopped, deletion will be completed and confirmed by 2026-11-28 (extension). 09-28 asked for a reply-to-confirm; that reply bounced from privacy@mail.delivr.ai, so confirmation was resent to support@delivr.ai on 09-30. Not chased; recheck after 11-28.
- Earlier: 2026-08-30 Sent the standard data-broker letter to support@delivr.ai (no dedicated privacy address published; used the general support address). 2026-09-26 Acknowledgment arrived from privacy@mail.delivr.ai — a *different* subdomain than the one written to, confirming the request reached a real privacy desk despite the generic support@ address. They confirmed they have stopped selling/sharing/using the data and will delete it and notify service providers, but invoked a statutory extension: completion confirmation promised by 2026-11-28 (a ~90-day total window from the original request, consistent with a CCPA 45+45 day extension). Not `confirmed` yet — this is a hold notice, not a completion. 2026-09-29: a *separate* message, "Please confirm your request to delete your personal information," asked for a blank reply as a double opt-in ("you do not need to write anything... if we do not hear from you, your information stays suppressed but we cannot complete the deletion"). Replied to confirm — but that reply, sent to `privacy@mail.delivr.ai`, hard-bounced (550, address not found), despite that being the visible From: address that sent the confirmation request. 2026-09-30: resent the confirmation to `support@delivr.ai` (the original, working address) instead. Re-check after 2026-11-28 if no further mail arrives.

## Their own "From:" address can be send-only

`privacy@mail.delivr.ai` sent the double opt-in request and then bounced the
reply back to it. Whatever generated that message was capable of sending
mail but not (or no longer) capable of receiving it — a distinct failure mode
from the OneTrust notification pattern (see adswizz.md), but the same
practical lesson: when a confirmation step asks for a reply, send it to the
broker's own long-standing verified address rather than trusting that the
most recent inbound message's From: address is reachable.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `support@delivr.ai`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- Their acknowledgment replies from `privacy@mail.delivr.ai`, not from `support@delivr.ai` (the address the letter was sent to) and not from the bare `delivr.ai` domain either — a third address on a subdomain. If a re-send ever bounces from `support@`, try `privacy@mail.delivr.ai` before assuming the company is unreachable.
- They openly invoke a statutory extension (extra ~90 days from original request) rather than silently going dark — worth citing back to other brokers as an example of the honest way to ask for more time.
- A double opt-in step can arrive *after* the extension acknowledgment, as a separate email, not before it — don't assume the acknowledgment was the last gate. Their confirm-by-reply step is genuinely low-friction (a blank reply suffices, and they say the data stays suppressed even if you never reply), which is the honest way to run this step.
- The final completion notice came from a *fourth* sender identity in the same thread of contact: `noreply@trustcenter.to`, a third-party privacy-request platform (Concord) branded with the Delivr.ai name, after `support@delivr.ai` and `privacy@mail.delivr.ai`. None of the three shares a domain. If a reply is ever needed after this point, there is no address in the completion email itself to reply to — go back to `support@delivr.ai`.

## Verification

How to check: wait for their promised completion confirmation (stated as 2026-11-28 for the 2026-08-30 request). If nothing arrives by then, reply in the existing thread citing the missed date.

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
