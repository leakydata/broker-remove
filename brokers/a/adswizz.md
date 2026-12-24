# AdsWizz, Inc.

- **Email:** privacy@adswizz.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** adswizz.com
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-12-21)
- 2026-12-21: Follow-up sent. They refused on residency on 2026-09-28; asked for a plain yes or no on honouring the request as a matter of policy.
- Note: 2026-08-24: first contact via the address nominated in the California data broker registration. Tailored per _CATEGORY_VARIANTS.md. 2026-09-28: their OneTrust portal (branded "Sirius XM Holdings, Inc." — AdsWizz's parent) replied "Request cannot be processed because data subject rights apply only to certain residents," with no further detail. Replied asking (a) whether [STATE] appears as an option in their own request form's state-of-residence dropdown, and (b) that they honor the request under their published privacy policy if not statutorily compelled, per the standard fallback clause.
- Note: 2026-09-29 — that reply was sent to `noreply@m.onetrust.com` (the From: address on the OneTrust notification) and hard-bounced: `550 Mailbox not found`. **That address is outbound-only.** 2026-09-30: resent the identical content directly to `privacy@adswizz.com` (the verified registry contact), quoting Request ID FMT7W3NNNR for continuity. No answer yet.

## OneTrust notifications are not reply addresses

A OneTrust-branded deflection or completion email — `noreply@m.onetrust.com` or a
company-branded subdomain of it — is a one-way notification system. Hitting
"Reply" sends to a mailbox that does not exist and bounces 550, and the bounce
looks identical to any other and is easy to misread as the broker's mailbox
being dead, when it is only the *notification* channel that never accepted
mail in the first place. Always reply to the broker's own verified `email_to`
address instead, quoting the Request ID from the portal notification so the
company can still match it to the open case. See also ziff_davis.md, which
hits the companion problem: OneTrust "a comment was added" notices are
portal-gated and unreadable from the email itself.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@adswizz.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- The web form asks for a mobile advertising ID and an IP address. Do not supply them. Use email.
<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Gotchas

- The state-residency deflection ("data subject rights apply only to certain
  residents") arrives as a canned OneTrust auto-response with no state named
  and no explanation of which statute they think applies — it reads like a
  template gate rather than an actual residency check, since nothing in the
  original request said what state the requester lives in. Worth asking them
  to name the state they inferred and how.

## Audio has two properties a generic deletion request misses

**Listening history is sensitive by inference.** What someone listens to can
indicate health conditions, religion, politics, recovery or support-group
participation, and sexuality — none of it declared. The letter names this as the
part that matters most and asks whether episode- or station-level history is
associated with the subject.

**Audio targeting is frequently cookieless.** Server-side ad insertion keys on an
IP address, a device-graph entry, or a publisher-supplied identifier. Two
consequences: a cookie opt-out does not touch it, and a name-keyed search returns
nothing while a full profile exists.

The letter pre-empts the browser-opt-out deflection rather than waiting for it:
device-scoped, dies when storage is cleared, does nothing about server-side
records keyed to a hashed email or an IP. See `_DEFLECTIONS.md`.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** AdsWizz, Inc.
- **Registered address:** 2100 Franklin St., Oakland, CA, 94612
- **Filed contact email:** privacy@adswizz.com
- **Filed phone:** 9722078242
- **Website:** www.adswizz.com

*Source: `data/registries/registry.csv`.*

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
