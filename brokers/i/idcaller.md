# IDCaller

- **Email:** support@idcaller.com (verified via privacy_policy, 2026-12-03)
- **Opt-out:** https://idcaller.com
- **Method:** email — Statutory request by email.
- **Domain:** idcaller.com
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-12-03)
- Note: 2026-12-03: emailed support@idcaller.com (gmail:1a23b78cfd8f6514) with
  the standard CCPA/CPRA deletion + opt-out + suppression letter and the
  full identifier set. The address was discovered in their privacy policy —
  a route the 2026-11-01 sweep below had missed entirely. Awaiting reply.
- Earlier: `unreachable` (2026-11-16): CHECKED in a real browser: idcaller.com
  returns HTTP 503 (server unable to handle the request), the same as a
  plain fetch. No page or route to use at the time. Worth noting: an
  `unreachable` verdict can be transient (a site outage, not a dead
  company) rather than final — this one flipped to a working email route
  on a later sweep with no other change.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://idcaller.com
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- 2026-11-01: Checked the site's privacy/contact pages for a published email address (`verify_emails.py`) — the site is reachable but publishes no email at all. The web form above is the only route; there is no email fallback to use against the CAPTCHA/form gate.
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
