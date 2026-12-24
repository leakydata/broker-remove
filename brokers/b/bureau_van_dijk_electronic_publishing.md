# Bureau van Dijk Electronic Publishing Ltd.

- **Email:** privacy@moodys.com (verified — replaces privacy@bvdinfo.com, which bounced)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** bvdinfo.com (privacy operations now run through moodys.com)
- **Priority: 2.**
- **Family:** canonical entry for the Moody's group — `moody_s` and
  `moody_s_analytics` are held out of the send queue as `duplicate_of` this
  entry (same mail tenant; see `data/broker_families.json`). Raise any sibling
  question in this thread, not a second one.

## Status

- Current: `failed` (updated 2026-12-24)
- Note: 2026-12-24: found in a mailbox audit. Moody's answers for this company and refused again on 2026-11-17 over state of residence.
- Earlier: 2026-08-25: privacy@bvdinfo.com bounced 550 5.1.1 'address not found' - the registered contact in the CA filing is dead. Domain resolves fine and has valid MX, so no domain-level deliverability check could have caught this; only sending did. REQUEST IS NOT ABANDONED: bvdinfo.com sits in Proofpoint tenant 00520701 alongside moodys.com and reis.com, so BvD was folded into the family letter to privacy@moodys.com, which explicitly names Bureau van Dijk and asks them to correct the stale filing. Track the outcome under moody_s.
- 2026-10-01: this row's ledger status had drifted to stale `failed` (left over from the bounce, before the moodys.com resend was reflected) while this playbook already documented the corrected address and the send. Corrected to `submitted` to match — no new action taken, just a bookkeeping fix. Still awaiting a reply from privacy@moodys.com.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.bvdinfo.com/en-gb/legal/personal-data-request-form
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Or email `privacy@moodys.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
5. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
6. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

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

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Bureau van Dijk Electronic Publishing Ltd.
- **Registered address:** 1 Canada Square, Canary Wharf, London, E14 5FA,
  United Kingdom
- **Filed contact email:** privacy@bvdinfo.com
- **Website:** https://www.bvdinfo.com/en-us/
- **Opt-out route they filed:** https://www.bvdinfo.com/en-gb/legal/personal-data-request-form
- **Route for protected individuals:** https://www.bvdinfo.com/en-gb/legal/personal-data-request-form
  (Cal. Gov. Code 6208.1(b) / 6254.21(c)(1) — for survivors of domestic
  violence, stalking and similar, a stronger and faster route than the
  ordinary consumer request)

*Source: `data/registries/complete-reg-data-brokers.csv`.*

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
