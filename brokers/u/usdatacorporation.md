# US Data Corporation

- **Opt-out:** https://www.usdatacorporation.com/opt-out
- **Email:** privacy@usdatacorporation.com (kept — verification found
  `info@usdatacorporation.com` published, but a generic mailbox is not an
  improvement on a purpose-named privacy one; `info@` recorded as fallback)
- **Method:** web_form — Web form.
- **Domain:** usdatacorporation.com
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-12-23)
- Note: Deletion submitted 2026-12-23 through the form its site embeds; page promised an email shortly, none seen yet.

## Gotchas

- **The opt-out page now embeds a request form.** Choose "OTHER" if your jurisdiction is not listed. One category per request, so send deletion and opt-out separately.

**Never trade a privacy address down to a generic one.** `verify_emails.py`
returns KEEP_BETTER here: `info@` is definitely real because it is published,
and `privacy@` might bounce. Send to `privacy@` anyway. A deletion request
landing in a sales inbox is worse than one that bounces, because a bounce at
least tells you it failed.

**The suppression entry matters more than the deletion.** This is list
compilation and rental. Ask for five standing entries by name, not a single
"remove me":

- do not sell
- do not rent
- do not append
- **do not re-onboard** — so the record is not re-acquired from a compiler on
  the next ingest
- do not mail, and do not call

State why re-onboarding is the one that counts: a record deleted today and
refilled from the same upstream compiler next quarter is not deleted, and nothing
in the confirmation distinguishes the two.

**Ask about modelled attributes as well as source fields** — income, household,
life-event and interest attributes are inferences about the person and are
personal information in their own right.

**Suppress against every historical address and phone.** A match on an old
address is exactly how a deleted record gets restored under a slightly different
key, so a suppression keyed only to the current address does not hold.

**Ask which compiler or co-operative the data was licensed from.** In a rental
business that is where the fix has to happen.

## Verification

No public search page to check against, so verification depends on their written
answer. If the reply confirms deletion but says nothing about re-onboarding, ask
that single question again.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** US Data Corporation
- **Registered address:** 5115 Clareton Drive, Suite 210, Agoura Hills,
  CA, 91301
- **Filed contact email:** privacy@usdatacorporation.com
- **Filed phone:** 818-444-4590
- **Website:** www.usdatacorporation.com

*Source: `data/registries/registry.csv`.*

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.usdatacorporation.com/opt-out
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Or email `privacy@usdatacorporation.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
5. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
6. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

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
