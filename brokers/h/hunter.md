# Hunter

- **Email:** privacy@hunter.io (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** hunter.io
- **Priority: 1.**

## Status

- Current: `confirmed` (updated 2026-11-29)
- Note: 2026-11-26 Hunter (Giovanni, cc privacy@hunter.io) closed the request
  out, in writing, with the two specifics it takes to make a confirmation mean
  something: WHICH identifiers matched, and what happened to each. (1)
  two of the four supplied email addresses: Hunter held one email
  verification result each (dated 11 and 20 September 2025) — both removed and
  added to the suppression list. (2) the other two email addresses
  and the phone number: no data held. (3) Recorded the
  opt-out of sale/sharing. (4) On the [UNIVERSITY] question: did NOT run the
  pattern generator as asked (correctly — that would create new data, the
  opposite of the request), but did check the specific closed university
  [EMAIL] supplied in September; no data found, now suppressed too, and
  invited the actual address if a different one was ever used. (5) Noted
  plainly, unprompted, a real scope limit: the suppression list keys on
  email/phone, not on name alone — so a future record found only via name,
  with no matching identifier, would not be caught by this suppression. No reply sent;
  nothing is owed and nothing is open.
- Earlier: Found 2026-11-15: three Hunter messages had never been answered. On 09-04 they asked for go-ahead on a one-off [UNIVERSITY].edu pattern check (not stored) and on a standing suppression entry, and engineering confirmed nothing from a connected mailbox is stored unless it is a reply to a sequence email. They nudged on 09-08 and closed the conversation on 09-10. On 11-15 I replied yes to both and asked them to reopen.
- Earlier: BEST PROCESS REPLY OF THE PROJECT, 2026-09-02 from a named person at Hunter, answering the 267 supplement within an hour. WHAT MAKES IT GOOD IS THE SHAPE, NOT THE ANSWER: they separated what they could verify from what they could not and named the boundary, instead of answering everything at a generality that cannot be wrong, or nothing. (1) VERIFIED, WITH A CHECKABLE FACT: 'Hunter's Sequences integration requests permission to read, search, and send mail messages, and basic profile info, that's the documented OAuth scope for both Gmail and Outlook connections. It does not request a separate Contacts or address-book permission. So there's no address-book ingestion happening through that mechanism.' (2) EXPLICITLY NOT VERIFIED, AND NOT GUESSED: 'whether the reply-detection process, in scanning a connected mailbox, ever retains sender or subject metadata from messages that aren't part of a Hunter sequence, as a new record in our system. That's a real architecture question, not a policy one.' -- which is the question stated more precisely than I stated it, and note that 'read and search mail' is exactly the scope under which it could happen WITHOUT any Contacts permission, so the scope answer narrows the problem rather than closing it. (3) REFUSED TO RUN TWO THREADS: bundling it with the still-open [UNIVERSITY].edu generator question rather than sending two partial answers on two clocks. (4) CORRECTED A MISIMPRESSION BEFORE I FORMED IT: 'I don't want to leave you thinking a line saying so already went out when it hasn't.' Replied to credit all four, agreed to one clock and undertook not to open a third thread while it runs, and asked whether they mind being named as the source of the method. THE METHOD IS THE TAKEAWAY -- SILENT_FAILURES 269: I have been asking companies WHETHER they ingest address books, which is a policy question answerable with a sentence. THE BETTER QUESTION IS WHAT OAUTH SCOPES THEIR INTEGRATION REQUESTS, because scopes are declared, documented and externally visible, so the answer is checkable WITHOUT ASKING ANYONE and it has a right answer.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@hunter.io`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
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

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Hunter Web Services, Inc
- **Registered address:** 2810 N Church St, Wilmington, Delaware, 50754
- **Filed contact email:** [named individual]@hunter.io
- **Filed phone:** (617)631-0371
- **Website:** hunter.io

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
