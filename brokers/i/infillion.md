# Infillion

- **Email:** privacy@infillion.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** infillion.com
- **Priority: 2.**

## Status

- Current: `failed` (updated 2026-09-30)
- Reference: `gmail:1a07f307229ac4bf`
- Note: MIS-ENTERED FORM SUBMISSION WITHDRAWN, 2026-09-08. An OneTrust request C5HYX3MZ63 was submitted to GIMBAL (PAEDAE, INC) -- the same legal entity as Infillion -- at 03:30 UTC. THE CONFIRMATION EMAIL SHOWS WHAT WENT IN: 'Type of Mobile Advertising ID (IDFA/GAID): GAID (Google Android)' and 'Mobile Advertising ID (IDFA/GAID): [PHONE]'. THAT IS THE SUBJECT'S TELEPHONE NUMBER, entered to satisfy a mandatory field that cannot otherwise be filled. Confirming it would ask Gimbal to treat a phone number as a device advertising identifier: it matches no device, and it deposits a phone number in a field their systems read as a device ID. THE CONFIRMATION LINK HAS NOT BEEN CLICKED AND WILL NOT BE -- an unconfirmed OneTrust request expires, which is the clean fix. Queued as a decision item so nobody clicks it later. WROTE TO privacy@infillion.com asking two things: delete C5HYX3MZ63 in full including the submitted field values rather than processing it, keeping only the minimum if retention requires a record and ensuring the advertising-ID value is not retained or matched; and do not treat that value as a device identifier in any system. THE POINT PUT TO THEM, and it is yesterday's letter demonstrated rather than argued: a mandatory field that cannot be satisfied DOES NOT STOP REQUESTS BEING SUBMITTED, IT CORRUPTS THEM. A consumer who does not know their advertising id -- nearly all of them -- and who will not disclose it has two options at that field: abandon the request or type something. Some proportion of what arrives in that field is not an advertising id at all and Gimbal has no way to tell which. Making it optional for Do Not Sell requests would fix that and would also resolve the 11 CCR 7026(f) point, which remains open. ALSO FLAGGED, not ours to fix: their OneTrust confirmation email MASKS name, email, state and country as XXXX and DOES NOT MASK THE ADVERTISING-ID FIELD, which appears in cleartext. For its intended contents that is a device identifier sent in the clear; for what people actually put there it may be something else. Looks like an oversight in the masking rules. The 2026-09-07 request stands unchanged: an opt-out against name and email without an advertising identifier, or a plain statement that the index cannot be searched without one.
- **2026-09-30 reply, closing the loop: `failed`, not a refusal to engage.** Infillion confirmed the withdrawal cleanly: "We acknowledge your request to withdraw privacy request C5HYX3MZ63. We have deleted all data related to the request... That value will not be used as a mobile advertising identifier for the purpose of searching, matching, or processing a privacy rights request." They also answered the underlying structural question directly instead of dodging it: "Infillion's systems generally rely on mobile advertising identifiers and similar advertising identifiers to locate records associated with devices. Without an advertising identifier, we may be unable to determine whether responsive records exist or to process certain requests." That's a plain, honest statement of a hard limitation (see `_DEFLECTIONS.md` — pre-accepting "we can't search without X" gets an honest answer instead of silence), not evasion. The feedback about the mandatory-field design and the cleartext masking was acknowledged ("will ensure it is shared with the appropriate team") but nothing to verify there. Recorded `failed` rather than `manual_required` because there is no further email-only path: the only way to proceed would be supplying a mobile ad ID, which this project declines to generate or disclose for verification purposes.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@infillion.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- The web form requires a mobile advertising ID. Do not supply it. Use email.
- **The OneTrust portal's "Mobile Advertising ID (IDFA/GAID)" field is
  mandatory on every request type, including Do Not Sell — with no way to
  skip it.** A consumer who doesn't know or won't disclose their ad ID has to
  either abandon the request or type something into the field that isn't an
  ad ID (a phone number, in the case that triggered this writeup). Treat any
  Infillion/Gimbal/PaeDae portal submission as suspect if the submitter
  didn't actually have an ad ID to give.
- **The OneTrust confirmation email masks name/email/state/country as XXXX
  but shows the ad-ID field in cleartext.** Flagged to them as a likely
  oversight in the masking rules, not confirmed fixed.
- **Structural dead end without a device ad ID**: "Infillion's systems
  generally rely on mobile advertising identifiers... without an advertising
  identifier, we may be unable to determine whether responsive records exist
  or to process certain requests." A plain, honest limitation — not evasion —
  but it means there's no further email-only path for a name/email-only
  request.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** PaeDae, Inc.
- **Registered address:** 853 Broadway, 21st Floor, New York, NY, 10003
- **Filed contact email:** privacy@infillion.com
- **Filed phone:** 8008825216
- **Website:** www.infillion.com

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
