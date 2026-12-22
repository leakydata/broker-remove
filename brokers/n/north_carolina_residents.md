# North Carolina Residents

- **Opt-out:** https://northcarolinaresidentdatabase.com/opt-out
- **Method:** web_form — Web form.
- **Domain:** northcarolinaresidentdatabase.com
- **Priority: 2.**

## Status

- Current: `not_found` (updated 2026-12-21)
- 2026-12-21: In a real browser the Cloudflare page clears by itself after about 20 seconds; only scripts are refused. The opt-out form needs the URL of your record, so search first. The full name returned "No Records Found". Use the site search box: opening a /name/ address directly gives a 404 even when the search itself works, so a 404 there is not a result. The middle-initial form was not checked for that reason.
- Note: 2026-11-17 `discover_contacts.py` re-checked the domain for a published privacy/contact email; still none found (same bot-protected result as the 2026-11-01 attempt). Email is not a viable route for this one. The only route on record is the web opt-out form above, which needs a human with a real browser session -- no email fallback could be confirmed, and no email route should be guessed per the standing no-guessing rule.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://northcarolinaresidentdatabase.com/opt-out
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- 2026-11-01: `verify_emails.py` could not fetch the site's privacy/contact pages to look for a fallback email — blocked (bot protection or a non-200 response), not confirmed dead. Worth a manual look before assuming no email route exists.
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
