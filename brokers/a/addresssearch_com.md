# Addresssearch Com

- **Opt-out:** https://www.addresssearch.com/remove-info.php
- **Method:** web_form — Web form.
- **Domain:** addresssearch.com
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-10-17)
- Reference: `positive control: Smith/[STATE] and a nonsense surname both return no results`
- Note: REMOVAL SUBMITTED AND CONFIRMED ON SCREEN, 2026-10-17: 'Your information has successfully been removed.' NO CAPTCHA OF ANY KIND on the removal form -- the queue had this row filed as a CAPTCHA item, and the classification was wrong because it pointed at the WRONG PAGE. The queued URL was /contact.php, which does carry a CAPTCHA (and an obsolete one -- its fields are recaptcha_challenge_field and recaptcha_response_field, the reCAPTCHA v1 names, a service Google retired in March 2018). The contact page's own text links to the real route: /remove-info.php, a plain form taking first name, last name, email, address, city, state and zip, with no CAPTCHA at all. ONE LINK AWAY FROM THE PAGE WE HAD QUEUED AS BLOCKED. CAVEAT ON THE CONFIRMATION, RECORDED RATHER THAN GLOSSED: the success message was INSTANT and UNCONDITIONAL. No search was shown, no identifiers echoed back, and the same message would presumably appear for a name the site has never held -- 289's problem again. It is the site's own statement of completion and is recorded as such, but it is an ASSERTED removal, not a demonstrated one. The page also carries a dissuasion notice ('Removing yourself can make it difficult for friends and loved ones to find you so please consider this request carefully') and the claim 'This site does not sell or share information with third parties'.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.addresssearch.com/remove-info.php
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

**The site cannot confirm a removal.** Checked in a normal browser on 2026-12-23: a search for one
of the commonest names in the country returns "No Results" in the same way as a search for you.
The page only shows adverts for PeopleFinders and Intelius, so opt out of those two instead.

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
