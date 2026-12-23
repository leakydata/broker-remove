# ZLookup

- **Opt-out:** https://www.zlookup.com/opt_out
- **Email:** hello@zlookup.com (CONFIRMED — note the registry had it capitalised;
  the published form is lowercase)
- **Method:** web_form_captcha — Web form with a human check.
- **Domain:** zlookup.com
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-11-17)
- Note: 45-day chase sent 2026-11-17 in the original thread: no reply of any kind since the request, so asked one question, whether it arrived and whether any record was found, plus the usual fallback to their published privacy policy.
- Earlier: Letter sent 2026-08-20, tailored to category.

## Steps

1. Email `hello@zlookup.com`.
2. Use the reverse-lookup variant. The product is a reverse phone lookup, so the
   request is not primarily about a profile page.

## Gotchas

- **The form takes one phone number** and ends in a CAPTCHA. Repeat it for each number. Decline the pop-up asking to send notifications.

**A profile deletion and a lookup suppression are different things, and they
look identical from outside.** The page can be gone while the number still
resolves to the name. Ask for four separate things and ask which were done:

1. delete the record held
2. suppress the **identifier direction** — a search on any number must not return
   the name, address, email, or a "possible owner" / "likely associated with"
   suggestion
3. apply the same to the **name direction**
4. `noindex` any URL that carried the name, in addition to removing content

**Protect the current holder of a reassigned number.** Several of the prior
numbers have very likely been reassigned by now. Ask them to suppress the
*historical association with the subject's name*, not to remove whatever record
currently exists for the number — otherwise the request damages a stranger. This
is the same principle as `_SILENT_FAILURES.md` §69: a privacy request that
quietly harms third parties has stopped being a privacy request.

**Ask which supplier the number data came from.** For carrier-derived and
marketing-derived phone data the useful fix is upstream.

## Verification

Re-run a reverse lookup on the current number and two or three prior numbers
directly on the site. A name search alone will not detect a surviving reverse
mapping.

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
