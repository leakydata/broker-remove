# USPhoneBook

- **Opt-out:** https://privacy.usphonebook.com/optout
- **Email:** customercare@usphonebook.com (verified)
- **Method:** web_form_captcha — Web form with a CAPTCHA — see where it sits (page load vs submit).
- **Domain:** usphonebook.com
- **Priority: 4.**

## The opt-out form changed (2026-12-22)

The old opt-out address now redirects to https://privacy.usphonebook.com/optout . **Use these notes in place of
any older steps on this page.**

1. **Open** https://privacy.usphonebook.com/optout . A Cloudflare check runs first and usually clears by itself
   in about ten seconds.
2. **Enter your name, email and state,** then press Next.
3. **The state decides the outcome.** The form lists all 50 states but only serves
   those with a comprehensive privacy law. This site was not tested to the end. Four sister sites with the same form refused a state that has no such law.
4. **Never pick a state you do not live in.** If yours is refused, the remaining
   route is the phone number on the site's "Do Not Sell" page.

The same form is used by PeopleFinders, SearchPeopleFree, SmartBackgroundChecks,
PeopleSearchNow, FastPeopleSearch, CyberBackgroundChecks and USPhoneBook.
TruePeopleSearch still had the older form, which does not ask for a state, but it has
refused a later request over residence all the same.

## Status

- Current: `manual_required` (updated 2026-12-22)
- Note: 2026-12-22: /removal now goes to the new state-gated form at privacy.<site>/optout, the same one on which four sister sites refused the state of residence today. Not submitted here. The FastPeopleSearch request sent in November (ticket 19503745) is still running.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.usphonebook.com/removal
2. **Expect a CAPTCHA.** Note whether it appears on page load or only at submit — a load-time gate means the whole flow has to be done by hand.
3. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
4. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
5. **Or email `customercare@usphonebook.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
6. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
7. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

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


## Part of the Mississippi Tornado Alley family

This site is one of **ten** named in a single 2026 California data broker
registration by **Mississippi Tornado Alley, LLC**, alongside
CyberBackgroundChecks, AdvancedBackgroundChecks, FastBackgroundCheck,
PeopleSearchNow, Phonebooks, SearchPeopleFree, SmartBackgroundChecks,
USA-People-Search, USPhoneBook and FastPeopleSearch.

Nothing on any of the sites connects them, and the legal entity's name appears on
none of them. See `mississippi_tornado_alley.md` for the consolidated letter sent
to `privacy@mtalley.zendesk.com` on 2026-08-23, and `_FAMILIES.md` for the
method.

**Read any confirmation from this site for scope.** One naming only this hostname
leaves nine siblings unaddressed, and that is indistinguishable from a complete
removal from the outside. The individual thread stays open until the family
answers for the estate.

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
