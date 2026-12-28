# Td Cowen

- **Opt-out:** https://privacyportal-ca.onetrust.com/webform/1ee0c93d-0c7d-4a4d-8fba-255da0d7387e/cad7945f-5d1f-404b-bd66-9b2bf5995fc5
- **Email:** privacy@cowen.com — **dead; both addresses bounce**
- **Method:** phone — The web form accepts California residents only.
- **Domain:** cowen.com
- **Priority: 2.**

## Status

- Current: `unreachable` (updated 2026-12-28)
- Note: 2026-12-28: TD Securities, which absorbed the company, has a privacy form, but it accepts California residents only. Both email addresses bounce. The phone line remains.
- 2026-12-28: Confirmed cowen.com now redirects *entirely* to tdsecurities.com — Cowen has been absorbed into TD Securities (USA) and runs no mail of its own. TD Securities' own California CCPA privacy page (`tdsecurities.com/ca/en/california-us-privacy-policy`) gives a deletion/opt-out phone line, **1-800-892-6818**, and a OneTrust web form: `https://privacyportal-ca.onetrust.com/webform/1ee0c93d-0c7d-4a4d-8fba-255da0d7387e/cad7945f-5d1f-404b-bd66-9b2bf5995fc5`. That page does not name TD Cowen specifically and says TD Securities has not sold or shared personal information in the preceding 12 months — the form exists in case that changes. This is a **different** number from the 800-648-1158 the Kyber Health Data filing gives below; try the filed one first since it names the actual registered business, and fall back to TD Securities' general line if it goes nowhere. Either way this needs a human to call or complete a form — there is no email route left.
- 2026-12-21: Both published addresses bounce: privacy@ (August) and the registry contact kyberccpa@ (550 5.1.10, today). The registered business is Kyber Health Data LLC, and its opt-out page now redirects to the TD Securities home page. Its filing limits the data to healthcare providers and pharmacists, so it is unlikely to hold an ordinary consumer. The filing also gives a phone line, 800-648-1158.
- Note: Recovered from the committed playbook brokers/t/td_cowen.md, because the ledger carries no notes and this row's status had no evidence behind it: Emailed privacy@cowen.com. TD Cowen is an investment bank's brand, not a consumer data broker in any ordinary sense — this entry is almost certainly a false positive on the source list it was scraped from.

## Steps

1. Call 800-648-1158, the number in the company's own state filing. If that
   goes nowhere, TD Securities' privacy line is 1-800-892-6818. California
   residents can use the web form above instead. No email address works.
2. Keep it short, not the standard letter:
   say plainly this is a published-list entry, that a "no records" reply is a
   complete answer, and concede any regulatory retention obligation before
   they raise it (see `brokers/_CATEGORY_VARIANTS.md`, "Professional-services
   firms on broker lists").

## Gotchas

Treat this whole category with suspicion before spending more effort: a broker
list scraped in bulk will contain a share of firms — banks, consulting shops,
audit practices — that hold nothing about a random consumer beyond what a
client or employment relationship would create. Sending the standard
"delete everything you sold about me" letter to one of these reads as
confused rather than assertive.

## Verification

No public profile to search. A written "we hold nothing outside a business
relationship" is the expected and complete answer — record it as `not_found`
on their confirmation, not on assumption, if it arrives.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Kyber Health Data LLC
- **Registered address:** 599 Lexington Ave., New York, NY
- **Filed contact email:** kyberCCPA@cowen.com
- **Website:** https://www.cowen.com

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
