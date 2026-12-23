# Appily

- **Opt-out:** https://privacyportal.onetrust.com/webform/2d4f8bee-b269-434d-a07f-3b94c6618cb4/795af979-a3a2-431b-9d7e-b777155c7a18
- **Email:** legal@eab.com (answers by pointing at the form)
- **Method:** web_form_captcha — OneTrust form with a picture code.
- **Domain:** eab.com
- **Priority: 2.**

## Status

- Current: `captcha_blocked` (updated 2026-12-23)
- Note: 2026-12-23: covered by the EAB form, refilled today and waiting for the user's signature and picture code.

## Steps

Covered by the EAB request — same privacy contact, same OneTrust forms. See
**`eab.md`**, which carries the whole story.

The short version: use the opt-out link above. As of December 2026 it accepts
states without a privacy law, takes one right per submission, and ends with a picture code.
An older form listed only some states and silently filled in the wrong one, so
check the State box before you submit.

## Gotchas

**The privacy policy linked from the Appily form is hosted at `cappex.com`.** That
is a third brand in the chain — EAB → Appily → Cappex — and it turned up not from a
shared privacy address or a ticket number but from a **link target inside a form**.

Worth adding to the detection list in `_BROKER_FAMILIES.md`: where a form's own
"our Privacy Policy can be found here" points at a different domain, that domain is
part of the same operation. It is the same class of evidence as a cross-domain
privacy address, and just as unintentional.

Asked them to say which of the three systems held a record, since a request
processed against one brand's database is not self-evidently processed against the
others.

## Verification

As `eab.md`. Ask which of EAB, Appily and Cappex held a record, and which
institutions received the data — student-search records are distributed to
colleges, and those copies outlive any deletion at the source.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** EAB Global, Inc.
- **Registered address:** 2445 M ST NW, Washington, DC, 20037
- **Filed contact email:** legal@eab.com
- **Filed phone:** 2027471000
- **Website:** www.eab.com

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
