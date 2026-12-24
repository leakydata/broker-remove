# ROR Partners

- **Email:** privacy@rorpartners.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** rorpartners.com
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-12-23)
- Note: 2026-12-23: logged late. The privacy team (operating as ActivImpact) confirmed on 2026-12-17 that records tied to three email addresses were deleted on 2026-08-26 and will not be re-added. A fourth address needed its own confirmation and expired; asked again 2026-12-18.
- Earlier: REVERTED 2026-09-02, SAME DAY (SILENT_FAILURES 287). I moved this row to email_pending an hour earlier on the strength of an unconfirmed-looking verification email sitting in the inbox. THE ROW'S OWN HISTORY ALREADY SAID THE VERIFICATION WAS COMPLETED -- variously 'email verification clicked', 'Your request is confirmed!', 'successfully verified', or a later substantive reply that could only have followed confirmation. A verification mail stays in the inbox forever because nobody archives it; ITS PRESENCE IS NOT EVIDENCE THAT IT WAS NEVER USED. Nine of the ten rows I downgraded were already verified. Restored to submitted, which is what the evidence supports.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@rorpartners.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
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

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->


## Verified 2026-08-23 — and the fetch could not tell me so

OneTrust request `L7JE3RVPKK`. The emailed confirmation link, fetched over plain
HTTP, returned a page whose entire readable content was the words "Trust Center
Portal": no confirmation, no error, nothing to record.

Opened in a real browser it showed a green tick and *"Your request is confirmed!
We will review your request and contact you shortly."*

The portal is a JavaScript app and the fetch got the shell. **A verification link
whose fetch returns no confirmation text is unverified, not verified** — the two
outcomes are indistinguishable from the fetch alone, and an unconfirmed request
does not exist. See `_SILENT_FAILURES.md` §79.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** ROR Partners, LLC
- **Trading as:** ROR Partners
- **Registered address:** 6543 S. Las Vegas Blvd. 2nd Floor, LAS VEGAS,
  NV, 89119
- **Filed contact email:** privacy@rorpartners.com
- **Filed phone:** 8582982268
- **Website:** rorpartners.com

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
