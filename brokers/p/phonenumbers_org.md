# Phonenumbers Org

- **Opt-out:** https://infotracer.com/optout/
- **Email:** privacy@privacy.phonenumbers.org — **unverified, may bounce**
- **Method:** web_form — Web form.
- **Domain:** privacy.phonenumbers.org
- **Priority: 2.**

## Status

- Current: `covered_by_sibling` (updated 2026-12-23)
- Reference: `gmail:1a2a3b2f5fd4b250`
- Note: 2026-12-23: its privacy policy sends removals to InfoTracer's opt-out page. InfoPay, which runs InfoTracer, had already searched, found nothing and set a lasting block.

## Steps

1. **Use the InfoTracer opt-out page:** <https://infotracer.com/optout/>. The PhoneNumbers.org privacy policy names it as the way to be removed from this site and its affiliates.
2. If you have already opted out with InfoTracer or InfoPay, check whether you still appear here before writing again.
3. `privacy@privacy.phonenumbers.org` accepts mail but has not answered.

## Gotchas

**The privacy subdomain has its own mail exchanger, separate from the apex.**
`phonenumbers.org` routes to Google; `privacy.phonenumbers.org` routes to
`aironmail.webair.com`. Those are different mail systems, so a plausible-looking
address guessed at the apex — `privacy@phonenumbers.org` — would land somewhere
else entirely, or nowhere.

> Where a broker publishes an address on a subdomain, use the subdomain exactly.
> The extra label is not decoration; it is a different destination.

Otherwise the standard reverse-lookup asks apply: search every prior number, not
the current one; remove the association in both directions; strip carrier,
line-type and location enrichment; suppression versus one-time removal; and
whether the lookup is answered from a stored index or resolved live against a
supplier at query time.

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
