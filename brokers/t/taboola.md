# Taboola, Inc.

- **Email:** privacy@taboola.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** taboola.com
- **Priority: 2.**

## Status

- Current: `not_found` (updated 2026-12-04)
- Note: 2026-12-04: `dsr@taboola.com` replied. They cannot search by name (don't
  keep it), but did run the four email addresses in HASHED form against their
  advertising systems (plaintext isn't stored) and found no corresponding
  records. They reiterated the self-serve ad-ID portal is for recognising an
  *existing* advertising identifier already tied to a browser, not for
  generating a new one — consistent with why we declined to supply one. Treated
  as a complete, honest negative on the only keys we could lawfully offer
  (name/email); closing without visiting the portal, since doing so would mean
  handing them a live browser/device identifier they do not otherwise have —
  exactly the new-disclosure problem this project avoids. No further action.
- Earlier: 2026-11-28
- Note: 2026-11-28 reply: Taboola says new DSRs now go to `dsr@taboola.com` (not `privacy@`), and states plainly that their platform "primarily operates using pseudonymous online identifiers" — cookies, MAIDs, device-level IDs — so they are "generally unable to locate or process advertising-related requests using only a name, phone number, or email address." They point to a self-serve DSAR portal (`https://accessrequest.taboola.com/access`) that works from the device/browser carrying the advertising identifier, and say they'll act "where appropriate" if a MAID has already been provided. Replied to `dsr@taboola.com`: explained we deliberately have no MAID to hand over (supplying a freshly-generated one would be new data, not a search key), reiterated the four email addresses for a plaintext+hashed search, and asked them to say in writing if their architecture truly can't match without an ad ID — that would be a complete, useful answer. Awaiting that.
- Earlier: 2026-11-16 CHASED in-thread: over 80 days with no reply to the August request; asked one line, did it arrive, and if this mailbox is wrong, which address or form handles privacy requests.
- Earlier: 2026-08-30 sent under the email-only key policy (SILENT_FAILURES 195/196a). Category adtech from the site classifier, so date of birth, postal addresses and phone numbers were WITHHELD with a paragraph explaining why: for a cookie/device/CTV/bid-stream-keyed platform those cannot match anything and would only be new personal data arriving at a company that did not hold it. Sent name + twelve emails, asked for plaintext AND MD5/SHA-1/SHA-256 search with the hashes deliberately not computed. Kept the derived-address ask (a first.last@employer pattern constructed from name and employment history is a record about me even though I have never owned it, and they can generate it from the same public profile it was built from), the forward-looking vs exclude-only distinction on the LinkedIn URL, and the two confirmation asks. Cap reworded for this mode: IF they hold an address or number, suppress the association not the bare value, and if they can only exclude bare values, leave the former ones alone.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@taboola.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Taboola, Inc.
- **Registered address:** 16 Madison Square west, 7th floor, New York
  City, NY, 10010
- **Filed contact email:** privacy@taboola.com
- **Filed phone:** 2122067663
- **Website:** www.taboola.com

*Source: `data/registries/registry.csv`.*

## New DSRs go to a different mailbox than the registry lists

As of late November 2026, Taboola answers from `privacy@taboola.com` but asks
that *new* requests go to `dsr@taboola.com` instead — a dedicated DSR intake
mailbox not yet reflected in any state registry filing. Worth checking when
chasing other adtech platforms: a registry-listed address can still be live
and monitored while the company has quietly moved the actual intake elsewhere.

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
