# PublicRecordsNow

- **Opt-out:** https://privacy.peoplefinders.com/optout
- **Method:** web_form — Web form.
- **Domain:** publicrecordsnow.com
- **Priority: 3.**

## Status

- Current: `not_found` (updated 2026-12-24)
- Note: 2026-12-24: its search box opens PeopleFinders, so it holds no records of its own. PeopleFinders was searched town by town and has no matching record.
- Earlier: NO ROUTE OF ANY KIND, verified 2026-09-05. The site advertises '120+ Billion Records', '6,000 data sources' and '30+ Years Experience'. It has: (1) no opt-out -- the recorded /optout/ path does not 404, it silently 302s to the homepage, so a checker that tests for HTTP 200 on the opt-out URL scores this site as compliant; (2) no privacy policy -- the footer 'Privacy Policy' link is href='#', and navigating to /privacy-policy directly returns '404 Page Not Found. Did you forget to add the page to the router?', a developer-facing message shipped to production; (3) no contact -- the footer 'Contact' link is also href='#'; (4) no email -- publicrecordsnow.com publishes NO MX record, so the domain cannot receive mail at all; (5) no published postal address anywhere on the site. Every 'Legal' and 'Company' footer link is a dead anchor to the top of the same page. There is nothing to write to and nothing to submit. Recording unreachable rather than failed: failed would imply a route was attempted and rejected.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Go to PeopleFinders instead.** A search on this site's home page opens the PeopleFinders results page. It holds no records itself.
2. **Look for yourself there,** once for each town you have lived in. See `brokers/p/peoplefinders.md`.
3. **If you find your record,** use https://privacy.peoplefinders.com/optout . One removal there covers this site.

## Gotchas

- **Its own opt-out address is a dead end.** `/optout/` sends you back to the home page, and the Privacy Policy link goes nowhere.

## Verification

Search your name on this site again. It should open PeopleFinders without your record.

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
