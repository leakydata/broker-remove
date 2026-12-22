# Spycloud

- **Email:** legal@spycloud.com — **unverified, may bounce**
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** spycloud.com
- **Priority: 2.**

## Status

- Current: `failed` (updated 2026-12-22)
- 2026-12-22: Refused through its message portal: it says the state has no consumer privacy law, so it will not process a deletion or opt-out from a resident. Its privacy notice adds that even in states with such laws it may keep data taken from breaches, for security purposes. Request closed by SpyCloud. Worth trying again only if the state passes a privacy law.
- 2026-12-21: Refuses email: rights requests must go through the portal at spycloud.com/legal/dsar. For Pennsylvania the portal offers only "Other" (general questions) and "Appeal a Denied Request", with no deletion or opt-out type. Asked through "Other" whether they accept such requests from this state as policy, and to treat the August letter as the request if so. Email verified. Request 84ae3937-82b9-4c82-b8f5-fb245b499e6d. Replies arrive in the Osano messaging portal, not by email.
- Note: Recaptured breach and malware-exfiltrated data (credentials, session cookies, infostealer logs) sold to businesses for account-takeover detection. Deliberately careful letter that engages the protective argument rather than dismissing it -- explicitly does NOT ask them to stop protecting people, and invites them to justify any retention they consider necessary. But states the limits: the data was taken by a criminal act without consent, 'it is already public' is not a basis for indefinite commercial retention, it is maximally sensitive (the material used for account takeover), and it is SOLD. LEADS WITH DISCLOSURE, which matters more here than deletion: which addresses appear, which breaches or malware logs they came from, what categories per record, and recapture dates -- you cannot rotate credentials you cannot see. Also asked specifically about INFOSTEALER/MALWARE LOG data attributed to a device (browsing history, autofill, session tokens -- materially more invasive than a leaked password), and which customers already received records. Flagged the four long-dormant legacy addresses (webtv.net, gateway.net, iwon.com, att.net) as the likely hits: exactly the profile of an address in an old breach corpus that never gets rotated.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@spycloud.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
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

- **Legal entity:** SpyCloud Inc.
- **Registered address:** 2130 S. Congress Ave., Austin, TX, 78723
- **Filed contact email:** privacy@spycloud.com
- **Filed phone:** 800-513-2502
- **Website:** www.spycloud.com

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
