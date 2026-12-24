# Cognism

- **Opt-out:** https://www.cognism.com/data-opt-out
- **Email:** privacy@cognism.com (verified)
- **Method:** web_form — Web form.
- **Domain:** cognism.com
- **Priority: 2.**

## Status

- Current: `manual_required` (updated 2026-12-24)
- Note: 2026-12-24: status corrected: the earlier nil no longer holds. They found a profile through the LinkedIn address on 12-07 but want a work email or business phone before acting. Asked on 12-08 for deletion without disclosure; no answer yet. The next step is the person's decision.
- 2026-12-08: Cognism replied confirming a profile WAS located matched to the LinkedIn
  URL, but declined to delete or disclose it pending further identity verification,
  framed as the same Art 12(6) concern as before. Worth naming the distinction
  explicitly, because it's a reusable argument: access/disclosure and deletion are not
  the same action. Disclosing data to the wrong person is a real harm, which is a
  legitimate reason to want more certainty before an access request is honored; but a
  deletion/suppression action that returns no information to the requester carries no
  equivalent risk, so the same verification bar doesn't obviously transfer. Replied
  making that argument, asked them to proceed on the match already found (delete +
  suppress the LinkedIn-matched record), and asked them to name the specific legal
  basis if they maintain the same threshold applies to an action-only request.
- 2026-11-06/11-07: After the 2026-10-16 supplement offered a LinkedIn profile
  URL as both a search key and a standing suppression entry, Cognism did not
  answer either part. Instead it came back invoking **UK GDPR Article 12(6)**
  — reasonable doubt as to identity — and asked for a business phone number or
  work email. Replied explaining why that's the wrong tool here: Art 12(6) is
  for resolving a *specific, named doubt about identity*, not a general ask for
  more match keys, and by this point the request already carries name +
  variants, DOB, nine phone numbers, eight personal emails, eleven addresses
  and a LinkedIn URL — well past what's normally needed to confirm a person is
  who they say they are. No business phone or work email was supplied. Re-asked the two unanswered questions: (1) was the LinkedIn
  URL actually searched and with what result, and (2) is the suppression entry
  for that URL in place regardless of the search outcome. Worth watching for
  next time: a B2B data company moving from "not found" straight to an
  identity-verification statute, without ever saying whether the new key you
  gave them was tried, is a plausible way to stall rather than engage —
  distinguishing a genuine identity concern from a stalling tactic matters
  because the standard response (supply more identifiers) is the wrong move if
  it's really the latter.
- Note: VERIFIED (468 audit) -- EARNED, AFTER THE ACCOUNT-LOOKUP ERROR WAS CORRECTED. FOURTH INSTANCE of the pattern, after Owler (465), ReversePhone (470b) and Cint (476a). Cognism's first reply, 2026-08-30: 'we have been unable to locate A USER ACCOUNT associated with the information you provided' -- an account lookup, not a data search, at a company whose product is compiled B2B contact data about people who have no account. The correction went back the same morning: this is not a user account, he has never had one, and the question is whether they hold a RECORD. On 2026-09-14 they answered the right question: 'we are unable to find any records on our...' NOTE WHAT ELSE THE FIRST REPLY ASKED FOR -- 'To assist us in conducting a more [thorough search]' it requested additional details. The reply supplied a clarification and a DECLINE rather than the details, and the search still ran. Worth remembering: a request for more identifiers is not always a condition, and declining it politely does not necessarily stop the search.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.cognism.com/data-opt-out
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Or email `privacy@cognism.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
5. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
6. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- The "no account found" deflection at a data-compiler (not a consumer service) is usually a mismatched search, not a real negative: their support tooling often only queries an account/login table, which a prospecting-database record was never in. Worth naming that distinction explicitly rather than just resending identifiers.
- They will ask for a LinkedIn URL or work email as a "match aid." Refuse the LinkedIn URL specifically if one isn't already on file — it's an identifier that creates a link between an anonymous B2B record and a named identity rather than testing an existing one.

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

- **Legal entity:** Cognism
- **Registered address:** 33 Arch Street, Boston, MA, 02110
- **Filed contact email:** privacy@cognism.com
- **Filed phone:** 6503725001
- **Website:** www.cognism.com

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
