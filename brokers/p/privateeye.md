# Privateeye

- **Opt-out:** https://privacy.peoplefinders.com/optout
- **Method:** web_form — Web form.
- **Domain:** privateeye.com
- **Priority: 2.**

## Status

- Current: `not_found` (updated 2026-12-24)
- Note: 2026-12-24: its search box opens PeopleFinders, so it holds no records of its own. PeopleFinders was searched town by town and has no matching record.
- Earlier: No route of any kind, and this one is worse than phonenumberinfo.us because it does not even pretend. Three independent dead ends: (1) privateeye.com publishes NO MX RECORD, so support@privateeye.com and any other address at the domain are undeliverable - did not spend a send. (2) Every URL path returns the homepage, a catch-all 200, so /privacy and /optout 'exist' and are the front page - the trap recorded as _SILENT_FAILURES 41. (3) All three footer legal links - Privacy Policy, Terms, Disclaimers - are href='#'. Not broken links pointing at a missing page; PLACEHOLDER ANCHORS that were never wired up. A live people-search site indexing names, phones and emails, with no privacy policy, no terms, no opt-out and no reachable contact. Nothing to write to and nothing to submit. Recorded unreachable; the only remaining routes would be the domain registrar or a regulator, neither of which is a removal.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Go to PeopleFinders instead.** A search on this site's home page opens the PeopleFinders results page. It holds no records itself.
2. **Look for yourself there,** once for each town you have lived in. See `brokers/p/peoplefinders.md`.
3. **If you find your record,** use https://privacy.peoplefinders.com/optout . One removal there covers this site.

## Gotchas

**The legal links are placeholders, not broken links.** This is the part
worth being precise about. A broken link points at a page that has moved or been
deleted — a mistake. `href="#"` is an anchor that was **never wired to anything**:
the footer was built with the labels in place and the destinations left as
stubs.

So there is no privacy policy to read, no terms to check a disclaimer against, no
opt-out to use, and no address to write to — on a live people-search site indexing
names, telephone numbers and email addresses.

> **Three independent dead ends is a finding, not an accident.** One missing route
> is an oversight. No mail exchanger, a catch-all that makes every path look
> alive, and three placeholder legal links together describe a site built to be
> searched and not to be answered.

**Do not spend a send.** A domain with no MX is undeliverable by definition; the
DNS is conclusive without a bounce to prove it.

**What is left is not a removal route.** The registrar, the hosting provider, or a
state attorney general are the only remaining addresses, and none of them takes
opt-out requests. Recorded `unreachable` rather than `failed`, because nothing was
refused — there was nothing there to refuse.

**Watch for the reverse of this pattern.** A site with a polished privacy policy
and a broken opt-out is common. A site with *no* policy at all is rarer and worth
noting, because it means the usual levers — quoting their own commitments back at
them, holding them to a published process — do not exist here.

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
