# Peoplewhiz Com

- **Opt-out:** https://www.peoplewhiz.com/optout
- **Email:** [named individual]@peoplewhiz.com (verified; full address in `data/brokers.csv`)
- **Method:** web_form — Web form.
- **Domain:** peoplewhiz.com
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-12-24)
- Note: 2026-12-24: opt-out sent again with middle initial, former city and age, and the emailed link opened. The page gives no message. They allow 7 business days.
- Earlier: 2026-11-16 support ticket 475392 followed up, pointing again to the same optout page already driven below; did not address whether PeopleWhizr is the same operation, whether the suppression survives a refresh, or the associates-listing question. Still unconfirmed whether the original submission took effect — recheck due.
- Earlier: 2026-11-16 support (ticket 475392) pointed to peoplewhiz.com/optout. Driven: name + [current city], [STATE] search, Cloudflare Turnstile passed by itself, confirmation email given. The opt-out email arrived 18:35Z, and its confirm link (optout/confirmed?confirm=...) was opened; it redirected back to /optout with no message, so whether it took effect is unconfirmed. The email's boilerplate asks for ID by fax or mail; NOT sent (standing rule). Recheck in 7 business days.
- Earlier: 2026-11-15 the CCPA-period chase in the August thread drew PeopleWhiz's first response on 2026-11-16: a Zendesk auto-acknowledgement, request #475392. The chase named peoplewhizr.com explicitly. Nothing substantive yet.
- Earlier: Consolidated letter covering BOTH peoplewhiz.com and peoplewhizr.com. family_scan does not pair them because their registry contacts are different addresses on different domains, but DNS does: peoplewhizr.com publishes no MX record at all while peoplewhiz.com carries Rackspace mail, which is the ordinary shape when one operator handles a second brand's correspondence. Rather than assert the relationship, the letter states the inference and its evidence and invites them to correct it - 'if that reading is wrong and they are unrelated, please say so plainly, I will take it at face value'. That costs nothing if wrong and saves a second exchange if right. Standard people-search asks otherwise.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.peoplewhiz.com/optout
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Or email `[named individual]@peoplewhiz.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
5. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
6. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- Any search leads to the same email step, so it does not show whether a listing exists. Use the advanced search to give your middle initial, city and age. The emailed link returns you to the start page with no message, and the email asks for ID, which you should not send.
<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Scope: this letter covers PeopleWhizr too

`peoplewhiz.com` and `peoplewhizr.com` are almost certainly one operation, and
the evidence is in DNS rather than on either website:

- `peoplewhizr.com` publishes **no MX record at all** — so `support@peoplewhizr.com`,
  which the registry held, could never have received anything.
- `peoplewhiz.com` carries Rackspace mail.

One brand with no mail routing beside a near-identically-named brand that has it
is the ordinary shape of a second property whose correspondence is handled by the
first.

`family_scan.py` does not pair them, because it groups by **shared contact
address** and these two have different addresses on different domains. That is a
real blind spot worth knowing: the scan finds families that share a mailbox, not
families that share an operator. **A missing MX on one of two similarly-named
domains is the cheaper signal, and it costs one `dig`.**

The letter states the inference *and its evidence*, then invites correction:

> *"If that reading is wrong and they are unrelated, please say so plainly — I
> will take it at face value and write to the other one separately."*

That framing costs nothing if the guess is wrong and saves an entire exchange if
it is right. It also avoids the failure mode of asserting a relationship that
does not exist, which invites a correction on the relationship instead of an
answer on the data.

If they deny the connection, `peoplewhizr_com` reverts to pending — and will need
a web route, since its domain cannot take mail.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Peoplewhiz, Inc
- **Registered address:** 9692 Melinda Cir, Huntington Beach, CA, 92646
- **Filed contact email:** [named individual]@peoplewhiz.com
- **Filed phone:** 8332769449
- **Website:** https://www.peoplewhiz.com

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
