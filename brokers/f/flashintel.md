# Flashintel

- **Opt-out:** https://www.flashlabs.ai/dont-sell-my-information
- **Email:** legal@myflashcloud.com (verified)
- **Method:** web_form_captcha — Web form with a CAPTCHA — see where it sits (page load vs submit).
- **Domain:** myflashcloud.com
- **Priority: 2.**

## Status

- Current: `captcha_blocked` (updated 2026-12-24)
- Note: 2026-12-24: now FlashLabs. The form is filled in; the check box and Submit are left for the person.
- 2026-12-21: Follow-up sent in the original thread: no reply since August and past the usual 45-day period. Asked whether the request arrived, whether it was completed and what matched.
- Note: Sales-intelligence/B2B contact data. Asked them to search PROFESSIONAL identifiers (work and .edu addresses, direct dials, employer, title, profile URLs) since a home address will not reach a B2B contact record; plus hashed forms and enriched fields (seniority, tenure, buying intent). Asked which customers the record was exported to, since a contact in a customer CRM is a copy their deletion does not reach.

## Steps

1. Email `privacy@myflashcloud.com` — the published address, on a different
   domain from the brand.
2. Ask them to search **professional** identifiers: work and university email,
   direct-dial and mobile numbers held as business contacts, employer, job title,
   public profile URLs.
3. Ask for hashed forms and for enriched fields — seniority, tenure, buying
   intent, technology usage.
4. Ask which **customers** the record was exported to.

## Gotchas

- FlashIntel is now FlashLabs. Its form accepts requests from any state or country and ends with a box to tick.

A B2B contact database will not find you from a home address, so a consumer-shaped
letter gets a truthful "no record" while a full contact record sits under a work
email and a job title. Give them the professional keys.

**The export question is the one that matters most here.** These services exist to
be exported: a customer runs a search, downloads a list, and the contact lands in
their CRM. That copy is not reached by any deletion at the source, and it is the
copy that will call you. Ask who has it — and note that a deletion which does not
address exports is, in practice, a deletion of the least consequential copy.

Also worth noting for the registry: `myflashcloud.com` is the published privacy
domain for the FlashIntel brand. Cross-domain privacy addresses are a family
signal (`_BROKER_FAMILIES.md`) — here it is the same operator under two names
rather than two companies.

This one was briefly written off as unreachable by an automated sweep because its
site sits behind a CDN that refuses scripted requests. DNS and MX both resolve
fine. See the note in `_SILENT_FAILURES.md` on that check.

## Verification

Nothing public to search. Ask for the confirmation to name the identifier types
deleted, state whether the suppression is permanent, and list the customers whose
exports contain the record.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** FlashIntel
- **Registered address:** Two Embarcadero Center, San Francisco, CA
- **Filed contact email:** legal@myflashcloud.com
- **Website:** https://www.flashintel.ai

*Source: `data/registries/registry2024.csv`.*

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
