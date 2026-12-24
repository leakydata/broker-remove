# Peoplesearch

- **Opt-out:** https://www.whitepages.com/privacy/ccpa
- **Email:** privacyrequest@whitepages.com (verified)
- **Method:** web_form — Web form.
- **Domain:** peoplesearch.com
- **Priority: 2.**

## Status

- Current: `covered_by_sibling` (updated 2026-12-24)
- Note: Whitepages stated on 2026-09-05 that a removal there also removes the record from PeopleSearch.com. It did not name the site when asked again.
- Earlier: Whitepages stated 2026-09-05, in answer to a direct question asked four times: 'Whitepages is associated with Peoplesearch.com and so once we remove your information from Whitepages, it is being removed from all associated websites as well.' Covered by Whitepages ticket 5402176, which is confirmed for display suppression. This also settles why the site was worth chasing: peoplesearch.com publishes support@whitepages.com as its privacy contact, and that mailbox is unmonitored and auto-replies with something that reads like an acknowledgement -- so a consumer following peoplesearch.com's own privacy policy files into a void and believes they have filed a request. That defect was reported to Whitepages twice and has not been acknowledged. The sale opt-out is unconfirmed here for the same reason it is unconfirmed on the parent row.
- 2026-09-18: a follow-up letter (ticket #5460448) explicitly asked Whitepages
  to confirm against 411.com and PeopleSearch **by name**. The reply was
  templated ("we have located and removed any Whitepages listings") and again
  did not name either property individually -- so this status still rests on
  the general "associated websites" statement above, not on a
  peoplesearch.com-specific confirmation. Marked `confirmed` on the strength
  of that general statement plus this reply, not a stronger one.

## Steps

Do not write to this site directly. It publishes **`support@whitepages.com`** as its privacy
contact — an address on another broker's domain — so a letter addressed to this
brand alone lands on somebody else's desk with no indication of what it covers.

1. Write **once**, to `support@whitepages.com`, naming every site that shares it:
   peoplesearch.com.
2. Ask which of the named properties actually held a record. A completion
   covering all of them with no detail does not say how many were searched.
3. Ask whether they operate the site at all. If they do not — if it merely
   references their address — ask **who does**. Either answer moves you forward.

See `_BROKER_FAMILIES.md` for how the grouping was found, and
`scripts/family_scan.py` to reproduce it.

## Gotchas

**A shared privacy address is the cheapest family signal there is.** It requires
no guesswork about corporate ownership, no WHOIS, no reading of terms: the site
has published, in its own privacy policy, the mailbox that handles it.

The practical consequence cuts both ways, and the second half is the one that
gets missed:

- **It saves letters.** One message naming every sibling is a single ticket with
  an unambiguous scope, instead of one ticket per brand, each re-verifying
  identity and each an opportunity to be refused.
- **It creates silent gaps.** A sibling your letter did not name is a sibling
  nobody removed — and in the tracker it looks exactly like one that was, because
  the request "went to the right address". Sharing a contact is evidence of a
  shared desk; it is not proof of a shared database, and no broker will volunteer
  that your request was narrower than you thought.

So name the brands. Do not rely on the address doing it for you.

## Verification

Verify per property, not per family. Re-run the public search on each named site
individually: a family index can be cleared centrally and still serve a cached
profile on one sibling, and that sibling is the one nobody will check.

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
