# Merkle

- **Opt-out:** https://www.merkle.com/en/privacy-policy/data-product-privacy-notice/control-your-personal-information.html
- **Email:** americas.dpo@dentsu.com — **unverified, may bounce**
- **Method:** web_form — Web form.
- **Domain:** dentsu.com
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-12-22)
- 2026-12-22: A comment was added to the Dentsu portal request on 2026-09-16 and never recorded here. The time to respond was extended on 2026-08-26. Now past the period and past a 45-day extension, so wrote to the Dentsu Americas data protection mailbox, which answered as a person in August, asking what the comment says and whether the deletion is done.
- Reference: `8N6KVXVA3C`
- Note: assessments@dentsu.com, 2026-09-16 18:06 UTC: "A comment has been added
  to your request. Please click the button below to access your request in the
  Privacy Portal." The email itself carries no content beyond that — the
  comment text only exists behind a OneTrust privacy-portal login
  (`privacyportal-de.onetrust.com`), which is browser-gated and not something
  this project can read by email alone. **Needs a human to open the portal
  link and read the comment**; nothing to action from this end until then.
- Note: REVERTED 2026-09-02, SAME DAY (SILENT_FAILURES 287). I moved this row to email_pending an hour earlier on the strength of an unconfirmed-looking verification email sitting in the inbox. THE ROW'S OWN HISTORY ALREADY SAID THE VERIFICATION WAS COMPLETED -- variously 'email verification clicked', 'Your request is confirmed!', 'successfully verified', or a later substantive reply that could only have followed confirmation. A verification mail stays in the inbox forever because nobody archives it; ITS PRESENCE IS NOT EVIDENCE THAT IT WAS NEVER USED. Nine of the ten rows I downgraded were already verified. Restored to submitted, which is what the evidence supports.

## Steps

1. Email `americas.dpo@dentsu.com` — the Dentsu Americas DPO desk answers for
   Merkle. A named Data Protection Manager replies, not an autoresponder.
2. The reply redirects to a OneTrust webform and volunteers two commitments worth
   keeping (see below). **Save that email** — it is better evidence of scope than
   anything the form returns.
3. On the form: request type **Delete My Information**, "Yes, myself", brand
   **Merkle**, then name / address / city / state / zip / email.
4. The State control is a OneTrust type-ahead. Click it, type the full state name,
   then click the option in the dropdown; setting the value directly will not
   commit it.
5. Solve the BotDetect image CAPTCHA and submit.
6. **Then watch the inbox.** A confirmation link arrives and must be clicked
   within 3 days or the request is void.

## Gotchas

- **The web form is limited to a list of states.** Everyone else should write by email.

- **The request-type grid looks multi-select and is single-select.** Clicking a
  second option silently replaces the first, with no visual warning that anything
  was lost. Check `aria-selected` across the group before submitting — exactly one
  should be `true`.
- **The free-text box is mislabelled.** It reads "Correct My Information Request
  Details" no matter which right you selected.
- **Two clocks:** 3 days to click the email confirmation, and the statutory period
  only starts after that.
- **A failed verification does not mean nothing happens** — the form states the
  deletion is converted to a do-not-sell and the submitted identifiers are added
  to their suppression files. Which also means those identifiers are retained
  either way.
- The tenant is the German instance (`privacyportal-de`), so request IDs are not
  interchangeable with the US OneTrust tenant.

## Verification

No public lookup page — this is an identity-resolution and consumer-data business,
so there is nothing to search yourself in.

Verification is documentary, and the two sentences from the DPO's covering email
are the strongest part of the file:

> "It doesn't matter which identifier you enter once you click the link. We will
> find all that matches to you so only submit one form."

> "Selecting Deletion will obviously opt you out of everything and put you on
> suppression."

If a later confirmation is narrower than that — scoped to one email address, or
silent on suppression — quote both lines back and ask which one governs.

## The redirect that came with two commitments worth having (updated 2026-08-19)

Dentsu's Americas DPO answers for Merkle and redirects to a OneTrust webform. An
ordinary form deflection — except the covering note volunteered two things that
are normally extracted only after several rounds:

> "It doesn't matter which identifier you enter once you click the link. **We will
> find all that matches to you** so only submit one form. **Selecting Deletion will
> obviously opt you out of everything and put you on suppression.**"

Both sentences are load-bearing.

> **The first is an identity-resolution commitment.** For an identity-graph
> company, the usual worry is that a deletion keyed to one email leaves every
> other identifier — hashed addresses, MAIDs, cookie and CTV IDs, household
> associations — untouched. This says the match runs the other way: one identifier
> in, everything that resolves to you out. Quote it back if a later confirmation
> looks narrower than that.

> **The second collapses three requests into one.** Deletion here is asserted to
> carry the opt-out *and* a standing suppression entry. That is precisely the
> distinction most confirmations leave ambiguous, stated in advance and in writing.

Get it in writing before submitting, because after submission the only artifact is
a request ID.

### Choose Delete, and then do not touch the other buttons

The request-type control is a grid of seven buttons: Access, Delete, Do Not Share
or Sell, Correct, Limit Use of Sensitive Information, Opt-Out of Targeted
Advertising, Opt-Out of Profiling.

They render as toggles. They behave as a **radio group**.

Selecting Delete and then clicking "Do Not Share or Sell" to be thorough does not
add it — it *replaces* Delete. Do it three more times and the form is submitted as
the narrowest right on the grid, with nothing to indicate anything was lost. The
DOM tells the truth where the styling does not: `aria-selected` is `true` on
exactly one.

> **Before submitting any button-styled option grid, read `aria-selected` across
> the whole group.** Buttons that look like checkboxes and act like radios are
> common in these portals, and "I selected everything I wanted" is the one belief
> the interface will not correct.

Given Merkle's own statement, Delete is the right single choice anyway.

### Two clocks and a downgrade path

The form's own text carries three things worth knowing before you start:

> "If you do not verify your email address within **3 days**, we will not be able
> to complete your request."

> "If Merkle is unable to validate your request to delete, Merkle will **convert
> the deletion request to a do not sell request and will add the personal
> information you have submitted to our suppression files**."

That second one is unusually good faith: a verification failure degrades to an
opt-out plus suppression rather than to nothing. It also means the identifiers you
type are retained either way — worth knowing before deciding how many to give.

A **BotDetect image CAPTCHA** sits above Submit, so the flow stages to the last
click and stops. Fields: request type, self/agent, brand, first, last, address,
address 2, city, state, zip, email, and a free-text box that is labelled
"Correct My Information Request Details" regardless of which right you chose.

The State control is a OneTrust type-ahead — `form_input` will not commit it.
Click, type the full state name, then click the option in the dropdown list.

See [[_SILENT_FAILURES]] and [[_DEFLECTIONS]].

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
