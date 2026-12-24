# PeopleFinders

- **Email: refused.** "We do not accept privacy requests received via email."
  Reply still useful — it enumerates the working routes.
- **Verified contact:** customercare@peoplefinders.com  ·  (800) 718-8997
  (`privacy@peoplefinders.com` **hard-bounces with 550** — do not use)
- **Affiliate:** PeoplefindersDaaS (separate CA registration 191581)
- **Priority: 5.**
- Current: `not_found` (updated 2026-12-24)
- Note: 2026-12-24: searched its free listings town by town for the current and past towns. Every match was someone else, by age, towns and relatives. The opt-out form itself still refuses the state.
- Earlier: 2026-12-22: the opt-out now goes to a new form at privacy.<site>/optout with no CAPTCHA to tick. Filled it in truthfully and pressed Next. Refused at once: requests are only for residents of states with a comprehensive privacy law. No record search took place. The phone line on the Do Not Sell page is the only route left.

## Look for yourself before you fight the form (2026-12-24)

The opt-out form refuses many states, but the free search works for everyone. You may
have nothing to remove.

1. **Search by town, not by name alone.** The plain name search stops at 100 results. Use
   the address pattern `peoplefinders.com/people/first-last/<state>/<town-name>`.
2. **Repeat for every town you have lived in.** If a town page has no "found" count for
   that town, or shows a total near the whole state's, it has no match there and is
   listing the wider area.
3. **Compare middle name, age, past towns and relatives.** A shared town is not enough.
4. **Look up your phone number and your address too** on SearchPeopleFree. Those find a
   record filed under a misspelled name. After about ten quick lookups it blocks you for a
   while.

PeopleFinders, SearchPeopleFree and SmartBackgroundChecks gave the same people for each
town tested, so one careful search says a lot about all three. Searches typed into
PublicRecordsNow and PrivateEye open PeopleFinders.

## The opt-out form changed (2026-12-22)

The old opt-out address now redirects to https://privacy.peoplefinders.com/optout . **Use these notes in place of
any older steps on this page.**

1. **Open** https://privacy.peoplefinders.com/optout . A Cloudflare check runs first and usually clears by itself
   in about ten seconds.
2. **Enter your name, email and state,** then press Next.
3. **The state decides the outcome.** The form lists all 50 states but only serves
   those with a comprehensive privacy law. A test with a state that has no such law was refused on the next page, before any record search.
4. **Never pick a state you do not live in.** If yours is refused, the remaining
   route is the phone number on the site's "Do Not Sell" page.

The same form is used by PeopleFinders, SearchPeopleFree, SmartBackgroundChecks,
PeopleSearchNow, FastPeopleSearch, CyberBackgroundChecks and USPhoneBook.
TruePeopleSearch still had the older form, which does not ask for a state, but it has
refused a later request over residence all the same.

## STATUS: `/opt-out` is working again as of 2026-08-19

**This supersedes the "every route fails" finding below.** On 2026-08-19 the
`/opt-out` page loaded with no Cloudflare interstitial at all, rendered the
stage-1 form, and accepted input. The route is live.

> **Re-test a bot-gated route before trusting a previous failure.** Cloudflare
> posture is configured, not permanent — a challenge that blocked every attempt one
> week is simply absent the next. A route recorded as dead is a snapshot, not a
> property of the site.

The table below is retained as history, because the failures were real when
observed and the `/request-my-info` asymmetry may still be the better door if
`/opt-out` re-gates.

### History — as of the earlier attempt, every route failed:

| Route | Result |
|---|---|
| `/opt-out` | Cloudflare challenge on page load — never reaches the form |
| `/request-my-info` | Loads, but submitting returns *"An unexpected error occurred"* — twice, with CAPTCHA solved. Server-side fault |
| Email | Explicitly refused: *"We do not accept privacy requests received via email"* |
| `/dashboard/account/delete` | Account holders only — doesn't reach a public listing |

The combination — a bot-gated opt-out, a broken rights form, and a refusal to take
email — leaves a consumer with no functioning way to exercise their rights. Worth
stating plainly in the ticket, since it is unlikely to be intentional and is the
kind of thing that gets fixed once someone internally notices.

**Escalation:** reply on ticket **2585053** documenting both failures and asking
them to process from the ticket, or to confirm the telephone route
**(800) 718-8997** as the working path.

## Three routes, only some usable

| Right | URL | Gated? |
|---|---|---|
| Opt-out | `/opt-out` | **Cloudflare challenge on page load** — automation can't reach it |
| Right to Know | `/request-my-info` | **Open.** Not gated. reCAPTCHA only at auth step |
| Right to Delete | `/dashboard/account/delete` | Account holders only — irrelevant if you never signed up |

**Use `/request-my-info`.** Same asymmetry as TruePeopleSearch: the opt-out door is
bot-gated while a different privacy door is open.

## The opt-out is a FOUR-stage flow

1. `/opt-out` → **Next** → name + email + authorization checkbox + reCAPTCHA →
   **Send Request**
2. A link arrives by email: `/opt-out/removal-identification/<uuid>/<email>`.
   **It expires in 24 hours** — after that you start over.
3. That link opens the **Record Suppression Form**: first/middle/last, email,
   phone, full DOB, street, city, state, certification checkbox, reCAPTCHA.
4. Submit → confirmation page + confirmation email. Removal within 3 days.

**Trap: the link URL pre-fills the name fields** via `?fn=…&ln=…`. Typing into
them *appends*, producing "[PERSONAL][PERSONAL]" / "[PERSONAL][PERSONAL]". Clear each field before
typing, and screenshot to verify — their own page warns that inaccurate
information hinders the match, so this silently costs you the removal.

Fill the **middle name and full date of birth** here even though they are optional.
The page states plainly that incomplete information means they may not locate all
records, and that unmatched records can reappear later from new data.

Their flow also spawns a **BrandYourself** referral tab mid-process — an upsell,
same pattern as Radaris→OneRep. Close it.

## Opt-out flow (per their Customer Care)
`/opt-out` → enter name + email → submit → **click the link emailed to you** →
read instructions and fill the form → submit → confirmation email.
Two-stage with an email hop in the middle, so budget for the round trip.

## Right to Know flow
`/request-my-info` → *Request My Information* → `/request-my-info/auth-selection`
→ select **"I am requesting my own information"** → reCAPTCHA → Continue →
Verify Identity → Confirmation. **No account required** (they say so explicitly).
Requests may take up to 45 days; repeatable every 6 months.

## Gotchas
- Cookie banner offers **only "Accept"** with no decline control. Leave it
  untouched rather than consenting.
- They state deletion applies to *account* information; public-record listings are
  handled through opt-out instead. Pushing only the Right to Delete link will miss
  the listing entirely.

## The route map, from their own customer-care reply

`customercare@peoplefinders.com` does **not** accept privacy requests — but it
auto-replies with the correct routes, which makes it useful anyway:

> *"This email address is dedicated to customer service inquiries and is not
> intended for privacy-related requests. We do not accept privacy requests
> submitted via email."*

| Right | URL | Notes |
|---|---|---|
| Opt-out | `/opt-out` | **Cloudflare page-load gate** — automation cannot reach it |
| Delete | `/dashboard/account/delete` | Only covers a PeopleFinders **account**, not the public record |
| Right to Know | `/request-my-info` | **Loads normally — no page-load gate** |

Phone: **(800) 718-8997**, Mon–Fri 7:00–18:00 PST, Sat–Sun 8:00–15:30 PST. A
phone route bypasses the CAPTCHA entirely and is the realistic option for anyone
who cannot complete the web flow.

**The Delete link is a trap.** It deletes the account you created, not the
profile assembled about you. Someone who has never registered has nothing there
to delete, and clicking it feels like progress while changing nothing.

### `/request-my-info` is the automatable route — up to the last click

Unlike `/opt-out`, this page loads without a Cloudflare challenge. The flow is
`Request My Info > Verify Identity > Confirmation`, and it opens with:

> *"There's no need to create an account in order to request your personal
> information."*

Worth quoting, because account creation is exactly what the Delete route implies.

Everything up to the CAPTCHA can be staged: choose **"I am requesting my own
information"**, which leaves only a reCAPTCHA checkbox and **Continue** for a
human. That is a genuine one-click hand-off rather than an abandoned flow.

## The opt-out email link expires in 24 hours

The `/opt-out` flow emails a completion link and states:

> *"If you waited longer than 24 hours to click the link below, you will need to
> start over and generate another link."*

Miss it and you get **"Opt-out Voucher Expired"** — *"This link has already been
used or has expired. Please restart the process."* Restarting means the
Cloudflare-gated page and a fresh CAPTCHA. The plain-text copy of that email also
arrives with the trailing `ticketid` parameter mangled, so copy the link from the
HTML version. See `_SILENT_FAILURES.md` §2.

## The Right to Know form fails server-side

Two separate attempts, both correctly completed (own-information selected,
reCAPTCHA solved by a human, Continue pressed), both returned:

> *"Error submitting URL — Your request could not be submitted at this time,
> please try again later or contact us by email or phone."*

with a second banner reading *"An unexpected error occurred when attempting to
process your request. Please try again."*

This is **their** failure, not an input problem, and it is expensive: every attempt
costs a solved CAPTCHA. Do not keep retrying. Two attempts is enough to establish
the endpoint is broken; after that, switch routes and put the failure in writing.

## Every documented route is blocked

| Route | Outcome |
|---|---|
| Email | Refused: *"We do not accept privacy requests submitted via email."* |
| `/opt-out` | Cloudflare page-load gate; emailed link expires in **24h** |
| `/request-my-info` | Loads, but **submission fails server-side** |
| `/dashboard/account/delete` | Deletes an **account**, not the public record |

That leaves the telephone as the only route that works end to end.

## Two different phone numbers

- **(877) 551-9688** — given in the *Notice of Right to Opt-Out* as the phone route
  for opting out of sale/sharing. **This is the one to use for a removal.**
- **(800) 718-8997** — customer care, Mon–Fri 07:00–18:00 PST, Sat–Sun
  08:00–15:30 PST. Given in their email signature and in the accessibility
  paragraph of the same notice.

The opt-out number appears only in the body of the Notice, not in the email
customer care sends, so it is easy to miss. A phone call bypasses both the
Cloudflare gate and the broken form.

## They state on the record that opt-outs do not hold

From the *Notice of Right to Opt-Out of Sale and Sharing of Personal Information*:

> *"we regularly receive new public records so even if you opt out, your publicly
> available information may appear in our data products again in the future. We
> recommend you periodically refresh your opt-out request"*

Worth quoting back when asking for **suppression** rather than deletion, and worth
remembering generally: this is a broker saying plainly that removal is temporary
by design. It is the clearest justification in this whole project for re-checking
rather than trusting a confirmation.

They also assert a scope limit:

> *"our products and services use publicly available information, which is not
> covered by State Privacy Laws"*

— and say they will apply an opt-out to it *"as a courtesy"*. So a confirmation
here may be discretionary rather than statutory, which is another reason to
re-verify rather than assume.

## customercare@ is an autoresponder

A detailed message documenting each broken route, quoting their own instructions
and asking them to process directly or escalate, received the **identical canned
reply** within minutes:

> *"This email address is dedicated to customer service inquiries and is not
> intended for privacy-related requests. We do not accept privacy requests
> submitted via email."*

So the address that their own privacy instructions point you to for "contact us by
email" does not reach a person. That closes the last written channel.

**The telephone is the only route that works end to end.** Use **(877) 551-9688**
(the opt-out line from the Notice of Right to Opt-Out), not the customer-care
number.

Send the written request anyway — not because it will be read, but because a
timestamped record that every published route failed is what you would need if
this ever went to a state Attorney General or a data-broker registry complaint.


## The broker that tells you the opt-out will not hold (updated 2026-08-19)

This is the upstream source behind several display-only front ends, so it is the
entry that actually matters — and it is unusually candid about its own limits. The
notice above the form reads:

> "Peoplefinders uses publicly available information, **which is not covered by
> U.S. state privacy laws**. This includes data from public records. If you request
> to opt out of the sale of your personal information, we will try to apply your
> request to the publicly available information we collect, **as a courtesy**.
> However, this will not remove the data from its original source. ... Also, we
> regularly receive new public records, so even if you opt out, your publicly
> available information may appear in our products again in the future. **We
> recommend you periodically refresh your opt-out request** using the below
> process."

Read that carefully rather than skimming past it, because it is doing three
distinct things.

**It denies the legal basis.** "Not covered by U.S. state privacy laws" is a
contestable claim — public-records provenance does not automatically remove data
from CCPA scope once it has been compiled and sold — but arguing it here gains
nothing, because they process the request anyway.

**It reclassifies the right as a favour.** "As a courtesy" means the opt-out is
offered at their discretion, not owed. That matters if it is ever withdrawn.

**And then it says the quiet part out loud.** Most brokers leave "is this a
standing suppression or a point-in-time removal?" unanswered and let you assume the
better one. This one volunteers the worse answer: new public records arrive
continuously, your record can come back, **refresh the opt-out periodically**.

> **An opt-out that its own operator tells you to repeat is not a suppression — it
> is a deletion with a shelf life.** Take them at their word and schedule the
> re-check. It is more honest than the confirmations that imply permanence and
> quietly deliver the same thing.

Set the verification interval on this entry short, and expect to run the whole
flow again rather than treating a confirmation as final.

## The route: two steps, a 24-hour link, and a CAPTCHA on each end

    /opt-out  →  "Next"  →  name + email + CAPTCHA  →  emailed link (24h)
              →  the real removal form  →  confirmation page + email  →  ~3 days

**Stage 1** takes first / middle / last / email, an "I am: the subject of the
request" dropdown, an authorization checkbox and a reCAPTCHA. Nothing identifying
beyond the name is required yet.

**Stage 2** is the form behind the emailed link, and it is where the real detail
goes — phone, date of birth as three separate month/day/year controls, street
address, city, state. Note that its fields are present in the DOM on the first page
already, empty, which makes a naive "read all inputs" check look like the form was
filled twice.

Their own instructions:

> "Click the link sent to your email. It may take some time to arrive. **If you
> wait more than 24 hours to click this link you will need to request a new one.**"

> **Two CAPTCHAs and a 24-hour token make this a single-sitting job.** Same shape
> as the phonebooks flow, and the same trap as [[_SILENT_FAILURES]] §50 — a human
> step that mints a short-lived secret cannot be split across an automation
> boundary.

## Gotchas

- **Decline the "Free Identity Monitoring" alternative** offered beside the
  opt-out. It is presented as an equivalent second option; it is an account signup
  that collects more data than the opt-out does.
- The cookie banner offers only "Accept". Nothing requires clicking it to use the
  form.
- *"Omitting information or providing inaccurate information on the opt-out form
  will only hinder the opt-out process"* — this is a broker that matches on the
  fields given, so a partial stage-2 form gets a partial removal.
- They state the data is used only to process the request: *"We will not sell or
  use the information or use it for any other purpose."* Worth keeping.

## Why this one is the priority

Two display-only sites in this project name PeopleFinders as their source, and one
of them confirmed in writing that **block requests are not forwarded upstream**.
So suppressing the front ends does nothing here, and clearing this record is the
only action that reaches the data itself.

See [[usatrace]] and [[quickpeopletrace]] for the downstream pair.

## Stage 2: the Record Suppression Form (updated 2026-08-19)

The emailed link lands on a page titled **Record Suppression Form** — a better name
than most, and it matches what the site says it does:

> "Based on the information you enter, we will locate your record and remove it
> from our system within 3 days."

Fields, in order: first / middle / last, email, phone, date of birth as **three
separate controls** (a month dropdown, a `DD` box and a `YYYY` box), street address,
city, a state dropdown, a certification checkbox, and then a **second reCAPTCHA**
above Submit.

So the flow gates twice: once to get the link, once to use it. Both need a human.

### The pre-filled email is percent-encoded and stays that way

The emailed URL puts the address in the **path**, encoded:

    /opt-out/removal-identification/<uuid>/jane%40example.com?fn=…&mn=…&ln=…

The form reads it back and drops it into the Email box **without decoding it**, so
the field arrives containing the literal string `jane%40example.com`.

> **A `%40` in an email field is a valid-looking value that is not an email
> address.** It will pass a cursory glance, and it may pass the form's own
> validation, but the request is then filed against an address that does not exist
> — so the confirmation email goes nowhere and the requester never learns the
> difference.

Correct it by hand before submitting. This is the same class as §47 (grey is not
evidence): a field that *looks* populated correctly and is not.

### And the `ticketid` mangling repeats

As with the other site running this identical vendor flow, the emailed link's
`ticketid` parameter did not survive retrieval through a mail API — the same `=`
plus two bytes eaten. The path UUID is the real token, and dropping the damaged
query parameter entirely worked: the form loaded and accepted input. See §48.

### Note the vendor, not just the brand

The stage-1 email is word-for-word the template another people-search site sends —
*"Here are the final steps for completing your privacy request on X. If you waited
longer than 24 hours to click the link below, you will need to start over"* — yet
the two sit on **different Cloudflare accounts**.

> **A shared removal-flow vendor is not a shared owner.** Identical two-step flows,
> identical emails and identical 24-hour expiries indicate a common compliance
> vendor, which is a weaker signal than a shared nameserver pair. Useful for
> predicting how a flow behaves; not evidence of a family.

See [[_BROKER_FAMILIES]] on ranking signals, and [[phonebooks_com]] for the same
flow at another brand.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Peoplefinders, LLC and subsidiaries and affiliates
- **Registered address:** 548 Market St Suite 29296, San Francisco, CA
- **Filed contact email:** [named individual]@peoplefinders.com
- **Website:** https://www.peoplefinders.com

*Source: `data/registries/registry2024.csv`.*

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Open the opt-out page:** https://www.peoplefinders.com/opt-out
2. **Search for yourself first if the page asks you to.** Match on more than the name: use age, current city, and at least one previous address. A common name will return other people, and removing their listing instead of yours helps nobody.
3. **Submit the form**, then watch for a confirmation email. Many brokers treat the request as void until a link in it is clicked.
4. **Or email `customercare@peoplefinders.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
5. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
6. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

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
