# Date Detective Inc

- **Email:** NONE confirmed reachable. `support@date-detective.app` is the only address that has ever accepted mail (2026-10-11), but it has never replied. `privacy@`, `hello@`, and `info@` (which forwards into the same restricted group as `privacy@`) are all dead or rejecting.
- **Method:** email — exhausted for now; see "If they ignore you" below for the next rung (postal address, then CA AG complaint).
- **Domain:** date-detective.app
- **Priority: 2.**

## Status

- Current: `manual_required` (updated 2026-12-08)
- Note: 2026-12-08 (follow-up, same day): `info@date-detective.app` ALSO bounced — it auto-forwards
  internally to `privacy-team@date-detective.app`, which is the same restricted M365 group as
  `privacy@` (550 5.7.193, "isn't set up to receive messages from" an outside sender). So the
  group-rejection shape recurs under a new alias rather than being a distinct, fixable address.
  **Four addresses now exhausted**: `privacy@` (group, rejects outside senders), `hello@` (hard
  bounce, doesn't exist), `info@` (forwards into the same rejecting group), and `support@` (the only
  one that ever actually accepted mail, on 2026-10-11, and has never replied — now 8+ weeks past the
  CCPA's 45-day window). Do not send another email this cycle; there is no fifth address to try and
  repeated sends to a company that has shown no working inbound channel read as harassment, not
  persistence. Next step is the postal/regulatory ladder below, not another email.
- Earlier: `submitted` (2026-12-08, same day, superseded within hours)
- Note: THREE DEAD/UNANSWERED ADDRESSES BEFORE FINDING THE WORKING ONE. `privacy@` (the
  address on the CA registry's rights-request field) is an M365 group rejecting outside senders.
  `hello@` hard-bounced (550 5.4.1, access denied — this address plain doesn't exist or doesn't accept
  mail, a different failure mode from the group-rejection). `support@` accepted the mail (no bounce)
  on 2026-10-11 but never replied in the eight weeks since — past the CCPA's 45-day window, and
  indistinguishable from a bounce until someone checks. The registry record has TWO separate email
  fields: a "rights request" address (`privacy@`, dead) and a "filed contact email" (`info@`, never
  tried until now) — worth checking both fields on any registry entry, not just the one surfaced as
  the rights-request address. Sent the full statutory request to `info@date-detective.app`, cc
  `support@`. This also bounced (see above) — the "filed contact email" field is not a safe alternate
  either when it forwards into the same broken group.
- Earlier: `manual_required` (2026-10-11)
- Note: THE FILED PRIVACY ADDRESS REJECTS THE PUBLIC, AND THIS IS THE PUREST DESIGNATED-METHOD TRAP YET. Bounce, three seconds after sending: 'Your email could not be forwarded from privacy@date-detective.app to another email address. THE GROUP PRIVACY ISN'T SET UP TO RECEIVE MESSAGES FROM [EMAIL].' So privacy@ is a Microsoft 365 distribution group configured to accept internal senders only. THE ADDRESS ON THEIR LEGAL FILING CANNOT RECEIVE MAIL FROM CONSUMERS -- the only people it exists to serve. This is the second instance of exactly this: 486 found privacy@citydata.ai was a Google Group rejecting outside mail. Two for two on the cases tested, which suggests it is not rare. AND IT IS ALMOST CERTAINLY NOT DELIBERATE: 'allow external senders' is OFF by default on a new Microsoft 365 group. Someone created the mailbox, filed the address with the state, and never flipped the checkbox. That is worth saying to them plainly rather than treating as obstruction, so the follow-up does. SECOND ATTEMPT SENT with no personal data: to support@ copying hello@, quoting the bounce, explaining the one-checkbox fix, asking where to write, and asking the one substantive question that needs no identifiers -- DOES DATE DETECTIVE HOLD DATA ON NON-USERS? If they are registration-only and he never signed up, that single sentence settles the row permanently and no identifier set ever needs to be sent, which is the 499 XING shape and the best available outcome.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@date-detective.app`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

- **A non-email fallback exists and is untested:** `https://mobile.date-detective.app/investigate-opt-out`.
  Found 2026-10-27 during a sweep for an alternative to the dead `privacy@`
  group address. Not run — this project has no browser and does not solve
  CAPTCHAs — so its CAPTCHA status, field set, and whether it actually
  reaches a human are all unknown. Queue for a human with a browser; note
  back here what it actually asks for.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Date Detective Inc
- **Trading as:** Date Detective
- **Registered address:** 8 The Green #7381, Dover, DE, 19901
- **Filed contact email:** info@date-detective.app
- **Filed phone:** 3025502202
- **Website:** https://www.date-detective.app;
  https://www.date-detective.com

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
