# California Arrests

- **Opt-out:** https://www.californiaarrests.org/ccpaOptOut/
- **Method:** web_form — Web form.
- **Domain:** californiaarrests.org
- **Priority: 2.**

## Status

- Current: `covered_by_sibling` (updated 2026-12-24)
- Note: 2026-12-24: its search box opens InfoTracer, so it shows no records of its own. InfoTracer has already confirmed no records and a lasting suppression.
- Earlier: FILED 2026-11-16 through the site's own CCPA web form (/ccpaOptOut/): Myself, Delete my information (single-choice radio), name, reply address, age, current city/state, past cities and states; the free-text box adds do-not-sell and suppression and says a null answer is fine. No residency certification on the form. Cloudflare Turnstile passed automatically; Contact Form 7 returned 'Thank you for your message. It has been sent.' No confirmation email is sent by this form, so the next signal is a reply or nothing.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Opt out at InfoTracer,** not here. The search box on this site opens InfoTracer's results: see `infotracer`.
2. **If a page on this site itself names you,** use its own form: https://www.californiaarrests.org/ccpaOptOut/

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

Search your name on this site. It opens InfoTracer, so what matters is whether InfoTracer holds a record.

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
