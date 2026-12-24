# Eniro Ab

- **Email:** [named individual]@eniro.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** eniro.se
- **Priority: 1.**

## Status

- Current: `manual_required` (updated 2026-09-20)
- Note: The 2026-09-18 letter to privatpersoner@eniro.com hard-bounced same
  day: "550 5.7.1 We're sorry, but the mail address does not exist in our
  system" (Google Workspace / enterprise-admin block, not a dead domain --
  eniro.com resolves and routes mail generally, this one mailbox specifically
  doesn't exist). Resent 2026-09-19 to info@eniro.com, the alternate address
  already on file for this row; not yet confirmed deliverable (no bounce or
  reply as of this writing). Note the domain mismatch: the registry's
  `domain` field is eniro.se (the Swedish consumer-facing brand) but the
  contact addresses are @eniro.com (the corporate/group domain) -- both
  belong to the same company, this isn't an error.
- 2026-09-19: kundservice.inbox-arenden2@eniro.com (a human, not an
  autoresponder) replied in Swedish: this mailbox does not handle
  "privatpersoner" (private-individual) matters, and pointed to the web
  contact form at https://www.eniro.se/kontakt. No email route is left —
  every address tried either bounced or got redirected to the form.
  Queued to `handoff.py` for a human to submit the Swedish-language form.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `[named individual]@eniro.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- **`privatpersoner@eniro.com` does not exist** ("We're sorry, but the mail
  address does not exist in our system" -- a message from Eniro's own mail
  administrator, not a generic MTA failure). `info@eniro.com` is the
  recorded fallback; confirm on the next pass whether it delivered.
- Eniro is a Nordic (Swedish) directory/search company; a Swedish-language
  route via enirogroup.com's contact page may be worth trying if English
  addresses keep failing, though an automated fetch of that page 404s/403s
  and nobody has checked it with a browser.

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
