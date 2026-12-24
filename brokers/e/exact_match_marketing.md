# Exact Match Marketing Inc

- **Opt-out:** https://exactmatch.io/legal/opt-out
- **Email:** datarequest@exactmatch.io (does not process privacy requests — see Method)
- **Method:** web_form — `https://exactmatch.io/legal/opt-out`. Email is explicitly rejected by their own canned reply; this is not a case of a dead address, it's a company policy against email requests. Phone fallback 1-855-768-4668.
- **Domain:** exactmatch.io
- **Priority: 2.**

## Status

- Current: `acknowledged` (updated 2026-12-24)
- Note: 2026-12-24: found in a mailbox audit. Sale opt-out applied 2026-11-16. The deletion deadline was extended; answer due by 2027-02-13.
- Earlier: 2026-12-15: extension notice on the deletion ticket (PR-54CBDMDG) from privacy@exactmatch.io: "We need more time to complete your request because the deletion covers several of our systems and we are confirming each one. We will send our response by February 13, 2027." No ticket number issue, no new action needed — this is the company invoking the CCPA's one-time 45-day extension, which is a legitimate use even though the e-mail text itself doesn't cite the statute. Nothing to do but wait and re-check after 2027-02-13; the separate opt-out-of-sale ticket (PR-MCD3Q7FK) remains auto-applied with no outstanding step.
- Earlier: 2026-11-16: chase drew canned reply 'privacy requests sent by email are not processed', pointing to exactmatch.io/legal/opt-out (not state-gated; [STATE] shown as 'Federal/Voluntary, response deadline 2026-12-31'). Submitted twice: (1) Delete, reference PR-54CBDMDG, email verification link clicked same hour: 'Your identifiers have been added to our do-not-serve list', reply due within 45 days; (2) Opt-out of sale/sharing, applied on receipt with no confirmation step. Phone alternative 855-768-4668.
- Earlier: 2026-11-16 CHASED in-thread: over 80 days with no reply to the August request; asked one line, did it arrive, and if this mailbox is wrong, which address or form handles privacy requests.
- Earlier: Opt-out letter sent by email to datarequest@exactmatch.io (delete + opt out of sale/sharing + direct downstream recipients + suppress against future ingestion). All twelve email addresses, sixteen prior addresses and eleven prior phone numbers listed for search. Sent as HTML per letter_html.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `datarequest@exactmatch.io`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- Opt-out is applied at once. Deletion is a separate request, and they may extend its deadline to 90 days.
- **Email is refused as a matter of policy, not a dead address.** `datarequest@exactmatch.io` accepts the mail (no bounce) and replies within seconds with a canned "privacy requests sent by email are not processed." The working route is the web form.
- **The web form splits one letter's intent into two independently-tracked tickets.** A single submission asking for both deletion and opt-out-of-sale generated two separate reference codes (`PR-54CBDMDG` for delete, `PR-MCD3Q7FK` for opt-out). Opt-out-of-sale is applied immediately, no confirmation step. Deletion gates on a click-to-verify email and can be extended once under CCPA's 45-day rule — track each reference separately rather than assuming one confirmation closes both.
- **The extension notice carries no new reference number and expects no reply.** It is a status update, not a request for more information.

## Verification

Re-check after 2027-02-13 (the stated extension deadline for ticket PR-54CBDMDG). If no further word arrives by then, reply in-thread quoting the extension promise before escalating.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Exact Match Marketing Inc
- **Registered address:** 895 Dietrich Ct, Newark, OH, 43055
- **Filed contact email:** datarequest@exactmatch.io
- **Filed phone:** (740) 527-8020
- **Website:** exactmatchmarketing.com; app.exactmatchmarketing.com;
  exactmatch.io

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
