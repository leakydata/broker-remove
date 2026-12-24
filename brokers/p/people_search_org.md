# People Search Org

- **Opt-out:** https://www.people-search.org/privacy-policy
- **Method:** web_form — Web form.
- **Domain:** people-search.org
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-12-24)
- Note: 2026-12-24: listing checked again: the record is gone from the state page and its old town page returns not found.
- 2026-12-22: Removal request submitted by the person; the page says to allow 24 to 48 hours. The search accepts a city and state, which lists the record straight away. The small question changes every time. Check the listing again after two days.
- 2026-12-22: Opens in a real browser and is free to search. The state filter picks the wrong state if you type into it; use the state links instead. Every record has its own "request removal" link, which opens a form for that one record: name, email, reason, a small human-check question, and an "I hereby certify that I am this person" box. They say 24 to 48 hours. Search every state page, because a record can sit under an old town: one was found that way, with a partly hidden email address that settled the match. The form is filled; the human check, the certify box and Submit are left for the person.
- Note: No email route exists at all. The registry carried support@peoplesearch.org - note the missing hyphen, a DIFFERENT domain from their actual people-search.org, and the same one-character trap as npi_profile. Neither spelling publishes an MX record, so both would have bounced silently. Their site publishes no address anywhere. The only route is per-record and URL-keyed: 'If you wish to have your information removed from our database, please press the removal request removal button on the record widget' - meaning you must locate your own record page first. That makes it the Lookups.io pattern: acting on the wrong record removes a stranger's listing, so the record must be positively identified before touching it. Queued rather than guessed.

## Steps

1. **Do not try to email them.** There is no address on
   the site and no MX record on the domain. The registry's
   `support@peoplesearch.org` was on a *different domain* — the real site is
   `people-search.org`, with a hyphen — and neither spelling accepts mail.
2. The only route is per-record, from their privacy policy: *"If you wish to have
   your information removed from our database, please press the removal request
   removal button on the record widget."*
3. So: search the site, find the record, press the button on that record.

## Gotchas

- The record disappeared within two days of the request. The state page dropped it and the old town page returned "not found".
**Two traps in one contact string.** `support@peoplesearch.org` differs from
the operating domain by a single hyphen, and neither domain publishes an MX
record. A letter there would have vanished twice over — wrong domain, and no mail
on either. Compare `npi_profile`, where the published address was `npiprofile`
minus one letter. **A contact whose domain does not exactly match the site is a
contact to verify before using, not after.**

**Removal is URL-keyed, so it must not be guessed.** The button lives on a record
page, which means identifying the right record first. On a common name this is
the `lookups_io` problem: press the button on the wrong record and you have
removed a stranger's listing while leaving your own in place. Positively match on
the distinguishing details — an unusual former address, the date of birth — before
acting.

**They are candid about what the site is**, which is useful when writing to
siblings: *"People-Search.org aggregates information from publicly available
sources."* Policy effective September 14 2025, with the standard
continued-use-is-acceptance clause.

**Cloudflare fronts the domain** (A records in the Cloudflare range), so expect
an interstitial. It cleared on its own elsewhere in this project — wait before
concluding the page is blocked.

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
