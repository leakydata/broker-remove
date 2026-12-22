# Yellow Pages Directory Inc

- **Opt-out:** https://www.yellowpagesdirectory.com/support.php
- **Method:** web_form — Web form.
- **Domain:** yellowpagesdirectory.com
- **Priority: 2.**

## Status

- Current: `manual_required` (updated 2026-12-21)
- 2026-12-21: Fifth attempt, after five weeks with no requests to the site: the page loaded, the Delete form was filled, and Submit again returned HTTP 429. That long a gap rules out ordinary rate limiting: the site refuses this submission outright from here. What is left is the support form (support.php), which has a reCAPTCHA, or the same form from a different network. NOT YET REMOVED.
- Note: 2026-11-17 03:40: after a full hour with no requests to the site, the listing-update page loaded normally but the Delete submission again came back HTTP 429 (fourth attempt). The form's own script does only field validation, so the refusal is server-side on the submit itself, not a missing token. The site's support page is behind a reCAPTCHA, and it publishes no email address. Not pursued further by the agent, to avoid hammering it: the form is left filled in the open browser tab (Delete, reason, name, contact email) for the user to submit from their own session. NOT YET REMOVED.
- Earlier: PROGRESS 2026-11-17 02:05 pass. [TOWN]: every listing under the surname read; no entry with a first name starting N. [TOWN]: one matching listing found, first name with a wrong middle initial, at one of the subject's prior [TOWN] street addresses, phone unlisted, listing id 6374490. Opened its 'Edit / Delete Person' page (requestupdate/pa/6374490), chose Delete (free), gave a reason and the confirmation address, and submitted three times; every POST came back HTTP 429 Too Many Requests, even after a two-minute gap, because the session had been paging the directory. NOT YET REMOVED. Next pass: submit that form before any other request to the site. Also found: each listing page links a statewide 'other people with this name in Pennsylvania' list (whitepages/state/pa/similar/<id>), which covers the remaining prior towns ([TOWN], [TOWN], [TOWN], [TOWN]) in one request instead of a per-town walk. [TOWN] and [TOWN] prior addresses would need the MD and AL directories.
- Earlier: PROGRESS 2026-11-17: current town fully checked. Its surname-letter listing is paginated 100 per page through ajax_search_people.php (query carries only state, town and letter, no personal data); every listing under the surname with a first name starting N was read. Exactly one shares the first name, and it is a NAMESAKE: different middle initial, a street address that is neither the current address nor any prior address in the profile, unlisted phone. Not removed. [TOWN] also clear (2026-11-16). Still to walk: the four larger prior towns and [TOWN]. The site returns HTTP 429 at under ~20 s between requests, so walk one town per pass with 20-25 s spacing and a 60 s back-off on 429.
- Earlier: PARTLY CHECKED 2026-11-16: yellowpagesdirectory.com runs a residential White Pages (name, city, ZIP, phone) next to its business directory. Removal is per listing: open the listing, use the 'Are you the business owner / reporting errors' link under the map, choose Delete. Its name search sends the name in the URL query string, so I browsed its own state > city > surname-letter pages instead. [TOWN]: three listings under the surname, none with the first name or its short form. The larger towns (current city and the prior towns) are paginated, and the site began returning HTTP 429 (rate limit) partway through, so those are still unchecked. Continue slowly next pass.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.yellowpagesdirectory.com/support.php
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
