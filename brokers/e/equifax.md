# Equifax

- **Opt-out:** https://myprivacy.equifax.com/opt-in-opt-out/personal-info
- **Email:** usprivacy@equifax.com (verified)
- **Method:** web_form — Web form.
- **Domain:** myprivacy.equifax.com
- **Priority: 5.**

## Status

- Current: `replied` (updated 2026-12-21)
- Note: 2026-12-21: Privacy team confirmed that a permanent opt-out has been processed and is in effect. The Work Number has no freeze on file, and they will not place one by email: it has to be set at employees.theworknumber.com/employee-data-freeze by the person themselves.
- Earlier: 2026-08-24 second reply: claims Work Number is a processor and access/correction/deletion must go to the employer. Correct for deletion, incorrect for ACCESS - The Work Number is a CRA under the FCRA, s609 file disclosure comes from the CRA not the furnisher, and Equifax already runs an employee portal for the Employment Data Report and freeze. Pushed back on that specific point plus the four still unanswered.
- Update (2026-10-23): 58 days of silence since the 26 August follow-up (the
  five-entity scope question, the Equifax Workforce Solutions
  processor-vs-broker contradiction, and the DataX file-disclosure ask) —
  no reply of any kind since the 24 August message that only answered the
  earlier Work Number point. Sent a chase citing the Cal. Civ. Code §
  1798.130 45-day deadline and restating the three still-open questions in
  one-sentence-answer form. Still awaiting a reply.
- Update (2026-10-27): Equifax answered the one-sentence form of the
  five-entity question four days later — "The entities you have identified
  all fall under the Equifax Inc. request." A real answer, but it leaves the
  other two questions from the same chase untouched: the Workforce Solutions
  processor-vs-broker contradiction, and the DataX FCRA file-disclosure ask.
  Replied same day re-asking only those two, plus the four original Work
  Number asks (Employment Data Report, employer list, freeze, permanent
  prescreen opt-out) that have never been confirmed across two months of
  correspondence. Still open.
- Update (2026-11-09): 13 days later, Equifax finally answered the two
  remaining questions from 10-27. (a) **Workforce Solutions**: "a Data Broker
  for manual verifications, but does not retain any data used for processing
  requests. Your request has been processed." -- resolves the registration
  contradiction: it's a broker for one narrow product line (manual
  verifications) and a processor for the main Work Number employment file,
  and holds nothing of its own to delete for the broker side. (b) **DataX**:
  "composed of only FCRA and GLBA data" -- confirms the file-disclosure right
  applies, not deletion, and points to a self-service consumer-report portal
  (consumers.dataxltd.com/annualCreditReport) rather than emailing a report.
  The reply also pointed the Employment Data Report question at
  employees.theworknumber.com/about -- another self-service employee portal,
  not something answerable by this mailbox. Both portals require their own
  identity re-verification and are **handed off** rather than guessed at.
  Replied same day narrowing to the only two items that remain genuinely
  unconfirmed after nearly 3 months: the Work Number **freeze**, and the
  permanent **prescreen opt-out**. Neither is a self-service-portal matter on
  its face -- both were originally asked as things this mailbox could
  confirm in writing. Still open.
- Update (2026-11-10): Answered both, but with generic policy language
  rather than specific confirmation. (a) Freeze: "Freezes on The Work
  Number (TWN) data currently block all third-party access to frozen
  data... Employers have access to their own data." Describes what a
  freeze does, not whether one was placed on this file. (b) Prescreen:
  "Any opt-out submitted on our platform is a permanent election." Describes
  the policy, not whether this opt-out was recorded. After nearly three
  months and six rounds, replied asking for a plain yes/no on whether each
  action was actually taken on this specific file, rather than a description
  of the mechanism -- and for a pointer to a self-service route
  (optoutprescreen.com, a Work Number-specific portal) if either genuinely
  isn't actionable from this mailbox. Still open.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://myprivacy.equifax.com/opt-in-opt-out/personal-info
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Or email `usprivacy@equifax.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
5. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
6. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Scope the letter before they scope it for you

A request to a credit bureau that does not say what it is *not* about gets
answered as though it were about the credit file, and that answer is correct,
unhelpful, and closes the ticket.

So the letter opens by conceding the exemption: the consumer credit file is a
regulated consumer report under the FCRA, state deletion rights do not reach it,
disputes run elsewhere, **and I am not asking you to delete it.** Everything
after that is about the businesses sitting alongside the bureau — which are not
consumer reporting and are squarely in scope.

Conceding the strong point first is what makes the rest answerable. It also
removes the easiest way to dispose of the letter.

## What is actually being asked for

- **Marketing and audience attributes** — income, wealth, spending, life-stage,
  propensity. Inferences Equifax generated, not facts anyone supplied.
- **IXI Services** measures, and any household wealth or investable-asset band.
- **Identity and device data** — hashed email match keys, persistent identifiers,
  and **the edges** between those and name, address and phone. Endpoints without
  edges rebuilds at the next match.
- **The Work Number** — treated as FCRA-regulated, so the letter asks for what
  the FCRA *gives* rather than arguing about what it withholds: the **Employment
  Data Report**, the list of employers reporting into it, and a **freeze** on the
  file so it cannot be disclosed without authorisation. This is the single most
  useful thing in the letter and it is not a deletion request at all.
- **Prescreen opt-out** as a permanent election.

## The registration named the family

Equifax's California data broker registration uses `usprivacy@equifax.com`, and
so do six other filings — **Equifax Workforce Solutions** (The Work Number),
**PayNet** (twice, under two hostnames), **Ansonia Credit Data**, and **Austin
Consolidated Holdings**. See `_SILENT_FAILURES.md` §78.

That is why the letter asks which entities hold a record and directs the request
to each of them. Without the registry there would have been no reason to think
Ansonia Credit Data had anything to do with Equifax.

## Expect a partial answer, and make partial acceptable

The letter asks them to identify which category each element falls into and says
plainly that "this part is exempt and here is the basis" is an answer that will
be accepted without argument. A desk that expects a fight has a reason to send
the safe non-answer; a desk offered an easy honest out often takes it. The
failure mode to guard against is not refusal — it is a reply scoped to the credit
file that leaves the marketing side unmentioned, which reads as complete.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Austin Consolidated Holdings, Inc.
- **Registered address:** 11 E. 7th Street, Suite 620, Austin, TX 78701,
  United States
- **Filed contact email:** usprivacy@equifax.com
- **Website:** https://myprivacy.equifax.com/opt-in-opt-out/personal-info
- **Opt-out route they filed:** through a link on our website
- **Route for protected individuals:** We do not post personal
  information online so this is not applicable. (Cal. Gov. Code 6208.1(b)
  / 6254.21(c)(1) — for survivors of domestic violence, stalking and
  similar, a stronger and faster route than the ordinary consumer
  request)
- **What they say they collect:** Please visit
  https://www.equifax.com/privacy/privacy-statement/ to review our
  Privacy Statement for more information.

*Source: `data/registries/complete-reg-data-brokers.csv`.*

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
