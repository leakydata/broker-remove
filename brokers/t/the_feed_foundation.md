# The Feed Foundation

- **Email:** support@feedfoundation.org (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Priority: 1.**

## Status

- Current: `not_found` (updated 2026-10-25)
- Reply (2026-10-25): a person on FEED Projects' Zendesk desk (ticket
  30617) answered after five weeks. They found no records, accounts or
  sales history under the name or email. They forwarded the request to
  the FEED Foundation, where nothing has been found either, and said that
  anything that later matches will be deleted. They did not say which
  identifiers were searched and did not mention a control query, so the
  nil is only asserted. This is a hunger-relief nonprofit that makes
  consumer goods, not a data broker. The listing came from a directory
  scrape, so the request was not chased further.
- Note: 2026-09-19, first contact. This is a hunger-relief nonprofit, not an obvious data broker -- picked up by the Optery-directory import along with a batch of other low-priority listings. Worth revisiting after a reply: this may be a directory-scrape false positive rather than a genuine broker (see native_american_netroots.md for the same pattern). Address sourced from an Optery-directory import; `email_verified_by` had been set to `"optery_directory"`, which only means a commercial directory listed the company, not that the mailbox was ever confirmed to accept mail -- three addresses from the same 2026-09-18 batch hard-bounced (see ct_company_directory.md, ibegin.md, native_american_netroots.md). Watch for a bounce on the next pass before treating this as delivered.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `support@feedfoundation.org`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- **Replies come from `support@feedprojects.zendesk.com`**, which is the
  retail arm's help desk, not the address written to. Search the inbox
  for "FEED Projects", not "Feed Foundation".
- **Probably not a broker at all.** It is a charity with an online shop.
  The only data it plausibly holds is customer and donor records. Don't
  spend follow-ups on it.

<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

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
