# NPI Profile

- **Opt-out:** https://npiprofile.com/opt-out
- **Email:** none published anywhere. Contact form only.
- **Method:** web form — an opt-out tool keyed to a 10-digit NPI number
- **Domain:** npiprofile.com
- **Priority: 2.**

## Status

- Current: `not_found` (updated 2026-08-19)
- Note: Settled at the SOURCE rather than with the broker, because this site republishes exactly one dataset and nothing else: 'The provider information displayed on this site comes entirely from the official NPPES public data release published by CMS under the Freedom of Information Act.' NPPES is the federal NPI registry and it has a free public API, so the question of whether they hold anything is answerable without writing to them at all. Queried it across [three states] for the subject's name: five people, none of them him - different middle names, different cities, no address overlap. No NPPES record means no NPI Profile record. Recorded not_found on that basis, with the caveat that it holds only as long as their claim to republish nothing else is true. Two things NOT done, deliberately: their opt-out is keyed to a 10-digit NPI number, and there is a similarly-named provider in [TOWN], a city the subject has a prior address in - guessing that number would have removed a stranger's listing to no benefit.

## Steps

**This one is answerable without writing to them at all**, and that is the
point worth taking away.

Their privacy policy states the scope in one sentence: *"The provider information
displayed on this site comes entirely from the official NPPES public data release
published by the Centers for Medicare & Medicaid Services (CMS) under the Freedom
of Information Act."*

A site that republishes exactly one dataset and nothing else has a checkable
claim. NPPES is the federal NPI registry, it is public, and **it has a free API
with no key**:

    https://npiregistry.cms.hhs.gov/api/?version=2.1&first_name=X&last_name=Y&state=[STATE]

If the subject has no NPPES record, the republisher cannot hold one either. That
is a stronger negative than anything the broker could send back, because it comes
from the authoritative source rather than from a search somebody else ran.

Run it across every state the subject has lived in, and use a `first_name`
wildcard to catch the longer form of a shortened given name.

## Gotchas

**The published contact address was on the wrong domain and could never have
worked.** The registry carried `contact@nprofile.com` — `npiprofile` minus the
`i`. That domain publishes a **null MX record** (`0 .`), which under RFC 7505 is
an explicit declaration that the domain accepts no mail at all. So a letter there
would not have bounced because of a full mailbox or a typo'd local part; it would
have been refused by design, on a domain that is not theirs.

Two separate lessons, both of which look like a working contact in a tracker:
a one-character domain error, and a null MX that a plain "does it resolve" check
reads as healthy.

**The opt-out is keyed to an NPI number, so it must not be guessed.** The tool
takes a 10-digit NPI, shows you the matching record, and removes it. Entering a
number you do not own removes a stranger's listing. The temptation is real here:
the search turned up a similarly-named provider in a city the subject has a prior
address in. Name plus city is not identity. Do not use it.

**They are honest about what an opt-out does and does not reach**, and the
distinction is the right one: *"Opting out removes your profile from our site
only and has no effect on your official government NPI record."* Corrections must
go to NPPES; removal from the republisher is a separate, narrower thing. That is
the same hosting-versus-findability split that applies to every public-record
republisher, stated plainly by the republisher itself.

## Verification

Re-run the NPPES API query. If a record ever appears, the removal route is the
opt-out tool with that record's own NPI — and only then.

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
