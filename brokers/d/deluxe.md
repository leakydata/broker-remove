# Deluxe

- **Email:** [named individual]@deluxe.com (verified; full address in `data/brokers.csv`)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** deluxe.com
- **Priority: 2.**

## Status

- Current: `replied` (updated 2026-10-20)
- 2026-10-20: A second, separate ticket (RITM0400047) answered the DELETION
  arm of the original 17 August letter: "After conducting a search of our
  records, we have not found any personal information processed by Deluxe
  that is associated with the information you provided." A clean nil, but
  it is the same generic template as the RITM0400041 opt-out reply below,
  and it still does not say which estate was searched. Replied on the
  thread reiterating the two-arm scope question (customer records vs.
  marketing/list-rental data) and the hashed-identifier ask. Not upgrading
  to `not_found` until that is answered -- a nil from the wrong system is
  not the same fact as a nil from both.
- Prior (2026-08-17): OPT-OUT COMPLETED, THREE OF FOUR ASKS UNANSWERED -- and the reply route offered is the wrong one for that, which is the point worth keeping. Deluxe (ticket RITM0400041): 'Your request to opt out of having your personal information sold, or processed for targeted advertising or profiling... has been completed. WE WILL MAINTAIN A RECORD OF THIS REQUEST FOR AT LEAST 24 MONTHS in order to meet our legal obligations.' Credited the second sentence, which was almost certainly not written as a selling point: A RETAINED RECORD OF THE REQUEST IS A SUPPRESSION -- it is what stops the preference being lost at the next refresh, where an opt-out retaining nothing is undone because nothing remains that recognises the person as having asked. Also credited the published appeal route with its own subject line, which is unusually practical. THE ARGUMENT WORTH REUSING: I CANNOT APPEAL WHAT WAS NOT DECIDED. Four requests were made; the reply answers the second. Deletion and third-party direction were not refused -- they were not mentioned. Sending an email headed 'Appeal' would ask them to review a refusal that has not been made, and would route to whoever handles disputes rather than whoever completes requests. Asked that it be treated as THE ORIGINAL REQUEST, STILL PARTLY OPEN, and for the deletion outcome as a three-way: deleted / searched-and-found-nothing / declining-because-X, with no preference between them, only a need to know which. AND THE SCOPE QUESTION, WHICH WAS THE POINT OF THE LETTER AND WENT UNANSWERED: Deluxe runs both customer-facing services AND a marketing-data/data-services arm, and the original letter asked for both and for which systems held a record. Framed structurally rather than suspiciously: a privacy team naturally searches the CUSTOMER systems it owns, an answer drawn from those is truthful and completely silent about a marketing or list-rental file elsewhere in the group, and FROM OUTSIDE THE TWO LOOK IDENTICAL. Cited this week's Pipl exchange as the precedent -- a clean honest nil, then 'we did find an account' once a different system was named, with nobody having answered dishonestly. Asked simply WHICH SYSTEMS WERE SEARCHED, with 'Deluxe no longer operates such a business' pre-accepted as a complete close. Two smaller: hashed-form search (a marketing file holds the digest, not the string), and the ten former addresses and eight disconnected numbers, which are the likeliest matches and the least likely to be searched by default. SF 193 limit attached as always.

## Steps

1. Email `privacy@deluxe.com` with the two-arm framing described below.
2. Ask explicitly **which system held a record**. A single "we have deleted your
   information" from a company with several data estates does not tell you how
   many of them were searched.
3. Ask them to search hashed and pseudonymised forms of each identifier.

## Gotchas

Deluxe is two businesses wearing one name: a customer-facing services company
(cheques, payments, business services) **and** a marketing-data and data-services
arm that licenses audience data. A deletion request that does not say so gets
answered by whichever team owns the mailbox.

That is the general problem with any broker whose brand is better known for
something else. The customer-service reading of "delete my data" is *close my
account and remove my customer record* — a truthful, complete-sounding answer
that leaves the marketing database untouched, because the person answering never
had access to it and did not know to ask.

**Write the request against each estate by name**, and ask which ones held a
record. The answer is also intelligence: it tells you whether the marketing arm
holds you at all, which no amount of searching from outside will reveal.

Hashed identifiers matter here for the same reason they matter in adtech: a
company that "has no record of your email address" may hold its MD5 or SHA-256
digest, which is the same record under a different key. Ask for those forms to be
searched explicitly (`_CATEGORY_VARIANTS.md`).

<!-- Further notes from their reply. Recurring things worth capturing:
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

- **Legal entity:** Deluxe Corporation
- **Trading as:** N/A
- **Registered address:** 801 S Marquette Avenue, Minneapolis, MN
- **Filed contact email:** [named individual]@deluxe.com
- **Filed phone:** N/A
- **Website:** https://www.deluxe.com

*Source: `data/registries/registry2024.csv`.*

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
