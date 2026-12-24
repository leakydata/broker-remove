# Definitive Healthcare

- **Opt-out:** https://preferences.definitivehc.com/privacy
- **Email:** refused; every email gets an automatic reply pointing to the form
- **Method:** web_form_captcha — DataGrail form, hCaptcha on the review page.
- **Domain:** definitivehc.com
- **Priority: 2.**

## Status

- Current: `acknowledged` (updated 2026-12-23)
- Note: 2026-12-23: deletion form sent and email verified; they confirmed receipt and will write again when it is processed.
- Earlier: Refuses email. Deletion form at preferences.definitivehc.com accepts every state; filled in 2026-12-22 and waiting on a human check before Submit.

## Steps

1. Open the opt-out address and choose the deletion request. Every state is
   offered, including ones with no privacy law.
2. Fill in name, email and relationship ("Consumer" if you are not a
   practitioner). Put other emails and phones in the comments, and say not to
   match on name alone.
3. Press **Review Request**. The hCaptcha appears only on this second page.
4. Phone, if the form fails: 1-866-679-6461.

## Gotchas

**2026-12-22:** the form was filled in end to end with a state that has no
privacy law and was accepted up to the human check.


- **Email is refused outright, not deflected.** The reply doesn't dispute
  scope or ask a verification question — it states flatly that requests
  must go through their "designated methods": a general privacy-request
  form at `https://preferences.definitivehc.com/privacy`, a separate
  do-not-sell/opt-out form at `https://preferences.definitivehc.com/dont_sell`,
  or a phone line (1-866-679-6461). No alternate ungated email address is
  published anywhere in the reply or on `definitivehc.com/privacy-center/notices`.
  This is an email-only project's genuine dead end — it goes to `handoff.py`,
  not a resend.
- **Two separate letters, same outcome.** Both the detailed 8/25 letter
  (with the de-identification/re-linking questions above) and a shorter
  8/29 letter got byte-identical auto-replies, so the refusal isn't
  content-sensitive — it triggers on arriving by email at all.
- The legal entity is Swedish (Monocl AB, trading as Definitive Healthcare),
  filed with the CA registry under a Gothenburg address — don't be thrown by
  the EU-looking registered address when the product and the forms are
  plainly US-facing.

## Verification

No subject-search page. The only verification available is whichever
confirmation the OneTrust form itself issues after a human submits it —
watch for a ticket/request ID in the resulting email.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Monocl AB
- **Trading as:** Definitive Healthcare
- **Registered address:** Hvitfeldtsplatsen 7, 411 20 Gothenburg,
  Gothenburg, GB, 411 20
- **Filed contact email:** [named individual]@definitivehc.com
- **Filed phone:** 31 20 20 53
- **Website:** account.monocl.com; https://www.definitivehc.com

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
