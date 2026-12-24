# ThatsThem

- **Opt-out:** https://thatsthem.com/optout
- **Email:** optout@thatsthem.com (verified)
- **Method:** web_form with a Cloudflare check that usually passes by itself.

## Status

- Current: `confirmed` (updated 2026-12-23)
- Note: 2026-12-23: the listings were removed on 2026-10-19. The remaining email addresses were sent through the opt-out form tonight, one submission each, and each showed 'Request Submitted!'. One closed mailbox was left out because it could not receive the confirmation.

## Steps
Single page form, all fields required:
Full Name / Street Address / City / State (select, 2-letter) / ZIP / Email / Phone
→ "Submit Opt-Out Request". Success renders inline: "Request Submitted!"

**Send it once per email address you have used.** The form takes one address at a time,
and old addresses are the ones most likely to be listed. Reload the page between them.

## Gotchas
- No search step. Wait for the Cloudflare box to show "Success!" before pressing Submit,
  then stay on the page about 8 seconds until "Request Submitted!" appears.
- After several quick submissions the box can turn into a checkbox. In October it did on
  the fifth. In December seven went through at about 30 seconds apart.
- **If the form goes unanswered:** Spokeo's registration says its own opt-out does not cover
  ThatsThem. A letter to `legal@spokeo.com` asking for ThatsThem coverage was passed on, and
  ThatsThem support confirmed the removal in the same thread.
- **Checking your listing:** a name search opens the results in a new tab and turns the
  first tab into a Spokeo advert. Read the new tab. One entry can merge many people of the
  same name, so match on middle name, birth month and past addresses before opting out.
- State field is a `<select>` keyed on the 2-letter code.
- Confirmation email within 72h; processing stated at 72h.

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
