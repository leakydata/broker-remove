# Compile

- **Opt-out:** https://privacyportal.onetrust.com/webform/599133ba-bafa-4e24-8173-6e59b6c96dab/1554ac76-9012-4a4d-8cd4-53776f517530
- **Email:** privacy@mckesson.com — **blocked (December 2026), see below**
- **Method:** web_form — the OneTrust "Do Not Sell My Info" form at mckessoncompile.com is now the only working channel.
- **Domain:** compile.com
- **Priority: 2.**

## Status

- Current: `unreachable` by email (updated 2026-12-28); the 2026-09-07 `submitted` row below is now superseded for the email channel, though it may still be awaiting a reply that will never come.
- Note (2026-12-28): the 45-day follow-up sent 2026-12-23 to `privacy@mckesson.com` (cc `privacy@compile.com`) bounced with a materially different cause than the earlier "no answer" — `postmaster@mckessoncorp.onmicrosoft.com` rejected it outright: *"The group privacy only accepts messages from people in its organization or on its allowed senders list, and your email address isn't on that list."* This is a Microsoft 365 distribution-list access rule, not a dead mailbox — the address exists, it simply refuses all outside senders categorically. No amount of retrying or rewording gets past it. **Email is not a viable route for Compile/McKesson Compile at all.** The site (mckessoncompile.com) publishes a dedicated CCPA "Do Not Sell My Info" OneTrust web form: `https://privacyportal.onetrust.com/webform/599133ba-bafa-4e24-8173-6e59b6c96dab/1554ac76-9012-4a4d-8cd4-53776f517530`. No separate deletion-specific page was found; the sale opt-out form and a general contact-us page (`https://mckessoncompile.com/contact-us`) are the only self-service channels. **Needs a human with a browser** to complete the form.
- Earlier: RESTS ON A SEND AND NOTHING ELSE, flagged 2026-09-07. No acknowledgement, no reference number, no reply since the 17-19 August letter -- and the company's published opt-out URL now returns HTTP 404, so if the email did not land there is no second channel to fall back on. 'submitted' is doing more work for this row than the evidence supports; treat it as sent, not as received. See SILENT_FAILURES 393. NOT CHASED YET, DELIBERATELY: at 19-21 days this is well inside a 45-day response window and nothing is overdue. Telling a company it is late when it is not is both wrong and costs credibility on every later letter. DIARISED FOR THE FIRST WEEK OF OCTOBER 2026, when the ask is an acknowledgement rather than an accusation, and the dead route becomes a fact to report to them rather than a grievance -- your published opt-out URL returns 404, so if my email did not reach you there is now no route at all. A NOTE ON WHY THIS ROW IS NOT AN ERROR: a cross-reference of dead routes against submitted rows initially looked like fourteen requests filed through doors that no longer exist. All fourteen went by EMAIL; the dead URL is a stale field on the broker record, not the channel used. The route field describes the company, the via field describes the transaction, and joining on the wrong one manufactures an alarm.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@mckesson.com`** with a written request for deletion, opt-out of sale and sharing, and suppression.
2. **Ask for four things explicitly** — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
3. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
4. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- The McKesson web form requires a birth date and a certification under penalty of perjury. That used to make email the lighter route — it no longer is, see below.
- **Compile is now McKesson Compile.** The old opt-out page is gone. The "Do Not Sell" form on the new site asks for a birth date and a statement under penalty of perjury.
- **Email is now a dead end entirely (2026-12-28).** It isn't just that the old Compile privacy mailbox rejects outside mail — `privacy@mckesson.com`, the address its own privacy notice gives for deletion, is behind the identical Microsoft 365 allowlist block. The form is the only route left.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Compile, Inc.
- **Registered address:** 405 El Camino Real #608, Menlo Park, CA
- **Filed contact email:** [named individual]@compile.com
- **Filed phone:** 4159964259
- **Website:** https://www.compile.com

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
