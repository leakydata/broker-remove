# Ohio Resident Directory

- **Opt-out:** https://www.ohioresidentdirectory.com/opt-out
- **Method:** web_form_captcha — Web form with a CAPTCHA — see where it sits (page load vs submit).
- **Domain:** ohioresidentdirectory.com
- **Priority: 1.**

## Status

- Current: `not_found` (updated 2026-12-24)
- Note: 2026-12-24: the home page and search open without a human check. It lists only people registered in Ohio. No page exists for the full name, and no same-name record matches.
- Earlier: GENUINELY NEEDS A HUMAN -- confirmed 2026-09-06, and the distinction from allpeople.biz is the useful part. Both returned a Cloudflare 403 to scripts, and I had recorded both as bot-walled on that basis alone. In a real browser they behave differently: allpeople.biz shows a MANAGED challenge that self-resolves in 20-25 seconds with no interaction, while ohioresidentdirectory.com/opt-out presents an INTERACTIVE 'Verify you are human' checkbox under the heading 'Performing security verification'. That is a CAPTCHA-class control and the standing rule is never to solve one, so it was not clicked and the page was not entered. So a script 403 tells you nothing about which of the two you are facing, and the only way to know is to look. Queued for a human to tick the box and proceed. Expect a nil at the end of it: this is one of six state resident-directory sites in the registry sharing an /opt-out path, and the subject has never lived in Ohio -- the address history is [three states]. The question worth capturing when someone gets past the checkbox is whether the index is genuinely state-scoped or national under a state-branded name, because a state-scoped answer closes all six rows on one reply.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Skip this one if you never lived in Ohio.** It lists people registered to vote there.
2. **Search your full name, middle name included,** on the home page and press the Search button. A "page does not exist" message means nobody by that exact name is listed.
3. **Search first and last name too.** Compare birth year and address. Entries may show only an initial.
4. **If you are listed,** open https://www.ohioresidentdirectory.com/opt-out . Tick the human check and fill in the form.

## Gotchas

- **The home page and search open normally.** Only the opt-out page has the human check, so you can find out whether you need it first.
- **Birth years, ages and addresses are shown openly** in the results.

## Verification

Search your full name again. The page for it should no longer exist.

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
