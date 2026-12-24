# Point Digital Finance Inc

- **Email:** policies@point.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Priority: 1.**

## Status

- Current: `not_found` (updated 2026-10-14)
- Note: **ANSWERED, 2026-10-14**: "Point has completed a search of its records using the identifying information you provided and did not locate any personal record associated with you. Accordingly, there is no personal information subject to deletion at this time." This is the reply to the 2026-09-25 narrowing (see Prior) — read together, it says the non-regulated marketing/lead-scoring question got a plain nil, not a dodge back to the GLBA/FCRA exemption. They did not address the letter's finer points (which identifiers were searched, whether a control query was run, what the suppression join key is), but a clean nil on the narrowed ask is a complete and acceptable answer per this project's own technique notes — not worth re-litigating with a third round. Record as `not_found`, not `confirmed`: nothing was deleted because nothing was found, and the GLBA/FCRA-covered application file (conceded out of scope on 2026-09-25) still exists untouched, as it should.
- Prior (2026-09-19 first contact): Standard consumer deletion/opt-out/suppression letter. Address sourced from an Optery-directory import; `email_verified_by` had been set to `"optery_directory"`, which only means a commercial directory listed the company, not that the mailbox was ever confirmed to accept mail -- three addresses from the same 2026-09-18 batch hard-bounced (see ct_company_directory.md, ibegin.md, native_american_netroots.md). Watch for a bounce on the next pass before treating this as delivered.
- Prior (2026-09-24 reply): refused the deletion, citing GLBA and FCRA. Point is a home-equity/lending finance company; personal information collected in connection with a credit application is regulated under GLBA/FCRA, and state consumer privacy law (e.g. CCPA/CPRA) expressly exempts GLBA-covered data from its deletion requirements. This is a correct, well-evidenced refusal, not a stonewall -- see "Concede the strong point first" in the project's `_DEFLECTIONS.md` technique notes.
- Prior (2026-09-25 reply sent): conceding the regulated file is out of scope, and narrowing the ask to whatever they hold OUTSIDE it: marketing/lead-scoring use of the same identifiers, separate from the GLBA/FCRA-covered application data. Asked them to say plainly if no such separate use exists. Answered 2026-10-14 (above).

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `[named individual]@point.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

**GLBA/FCRA exemption covers the whole application file, and they will invoke it immediately.** Point processes home-equity/lending applications, so any deletion request touching that data hits the same regulated-consumer-report exemption a credit bureau would raise. Don't ask them to delete the application file itself -- concede it up front and ask specifically about marketing/lead-scoring uses outside that file, which the exemption does not reach.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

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
