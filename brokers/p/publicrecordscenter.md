# Publicrecordscenter

- **Method:** unknown — Route not yet established.
- **Domain:** publicrecordscenter.org
- **Priority: 1.**

## Status

- Current: `failed` (updated 2026-12-22)
- 2026-12-22: All three addresses in its policy bounced: privacy@ and support@ on its own domain, and a Gmail account that does not exist. Nothing was delivered. No other contact route found yet.
- 2026-12-22: The privacy address in its own policy bounced (550 5.4.1, recipient rejected). Sent again to the support address listed beside it.

## Steps

<!-- Replace once the route is confirmed. What actually worked, in order. -->

## Gotchas

- 2026-12-17: `find_optout_pages.py` fetched the front page and the usual policy pages and found no same-site link that looks like a removal route (opt-out, remove, do-not-sell, ccpa), and the registry has no contact address. The page may build its links in JavaScript, so open the site in a real browser and check the footer before concluding there is no route.

<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->
