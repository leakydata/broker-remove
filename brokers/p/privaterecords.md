# Privaterecords

- **Opt-out:** https://www.privaterecords.net/api/helper/optOutLight/search
- **Email:** support@privaterecords.net — **unverified, may bounce**
- **Method:** web_form — Web form.
- **Domain:** privaterecords.net
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-08-19)
- Note: FAMILY CONFIRMED -- 13 brands, one platform. Evidence is rank-1 (identical non-obvious URL path), because DNS is useless here: all sit on Namecheap's shared dns1/dns2.registrar-servers.com defaults, which is NOT a family signal. What IS conclusive: every one of the 13 serves the same non-obvious opt-out route /api/helper/optOutLight/search (HTTP 200 or 429 under rate limiting, never 404), and five replied within THREE MINUTES of each other with a byte-identical template ('Thank you for taking the time to contact us at <brand>. It's my pleasure to help you out today.') carrying the same no-account line, the same 'if you are unable to locate your listing then it means your information was never collected' definition, and the same reply-to-the-acknowledgement-email requirement. Twelve cluster on three adjacent IPs 146.235.220.52 / .225.48 / .230.19; peoplesearchusa.org sits elsewhere but serves the same path and template. Signers and postal addresses DIFFER per brand (Orlando FL vs Woodland Hills CA), so the fronts are separately presented. Members: backgroundcheckers.net, mugshotlook.com, peoplesearch123.com, peoplesearcher.com, peoplesearchusa.org, personsearchers.com, privaterecords.net, privatereports.com, publicsearcher.com, secretinfo.org, truthrecord.org, truthviewer.com, weinform.org. PRECEDENT TO CITE: privaterecords already CONFIRMED a removal on 2026-08-19, actioned from the email thread without the form.

## Steps

*Checked 2026-12-22. This site is one of sixteen on a shared platform; see [[peoplesearcher]].*

1. **Open the Privacy Requests page:** https://www.privaterecords.net/api/helper/optOutLight/search
2. **Choose "Remove My Information".** There is no CAPTCHA, no account and no search step. Leave the "on behalf of" box unticked if you are writing about yourself.
3. **Fill in** name, middle initial, date of birth, city, ZIP, state and an email address you can open.
4. **Submit, then click the link in the email** titled "OptOut Request Confirmation". Nothing is removed until you do. The page should then say "Removal confirmed".
5. **Repeat for each city you used to live in.** The site treats the same name and birth date in another city as a new request.
6. **One confirmed request covers the whole platform.** The other sites then answer "Already removed" for the same details, so there is no need to file on all sixteen.

## Gotchas

- **The submit can fail silently.** A hidden `captchaId` field sits empty and the
  page simply does not respond — no error, no message. See [[_SILENT_FAILURES]]
  §59. Do **not** read that as "no listing found".
- **The reply-to-acknowledge step is easy to miss**, and they say so themselves:
  *"If you do not respond to the email, your listing will NOT be removed."* Check
  spam and trash.
- **No account is needed** — if anything asks you to register, you are on the wrong
  flow.
- They pre-empt the cache trap: if the name still appears, *"you may need to clear
  your browser cache or try your search a few days later."*
- Scope questions went unanswered on the first pass. Ask them again explicitly; the
  process answer is thorough but says nothing about what the removal covers.

## Verification

Re-run the same search after a few days, with cache cleared — their own suggested
method.

Their definition of an empty result is the useful part, and it is quotable:

> "If you are unable to locate your listing then it means your information was
> never collected, or has already been removed."

That converts a blank search into a recordable negative — **but only once you know
the search actually ran.** Confirm the results page rendered before trusting an
empty one, for the reason in Gotchas.

Keep the email thread: there is no ticket number, so the correspondence and the
acknowledgement reply are the only artifacts.

## A clear process, a silent form, and a second step that decides everything (updated 2026-08-19)

Support replied within a day, signed by a named person, with the most complete
process description in this project so far. Three parts are worth quoting.

**No account required — stated unprompted:**

> "You do not need to have an account with us to remove your listing."

**The null result is given a meaning**, which is unusual and genuinely useful:

> "If you are unable to locate your listing then it means your information was
> never collected, or has already been removed."

**And the step that actually decides the outcome:**

> "When you locate your listing, submit your email address to validate your
> ownership of the information. An acknowledgement email will be sent to you
> immediately. **Respond to the acknowledgement email to authorize removal of your
> listing. If you do not respond to the email, your listing will NOT be removed.**
> If you do not see your acknowledgement email, check your SPAM and TRASH folders."

> **A one-step opt-out that silently requires a second confirmation is the most
> common way a removal request dies.** The requester submits, sees a success page,
> and stops. The acknowledgement lands in spam. Nothing further happens, and
> nothing ever says so.

Credit where due: they wrote that sentence down. Most operators running the same
double-opt-in do not, and the failure is then invisible from both ends.

## The form does nothing, and the reason is a hidden field

The search page at `/api/helper/optOutLight/search` takes first name, last name,
city, a state dropdown, and optional zip / phone / email. Filled correctly and
submitted, it does **nothing** — no results, no error, no validation message. The
page simply sits.

The form posts to its own URL and carries:

    <input type="hidden" name="captchaId" value="">

Empty. So the submission is almost certainly being rejected for want of a CAPTCHA
token that was never issued to an automated session.

> **An invisible CAPTCHA fails by doing nothing at all.** There is no challenge to
> see and no error to read — and on *this* site that is especially bad, because
> "your search returned nothing" is a meaningful answer per their own message. A
> broken form and a clean record look identical.

Check for a hidden `captcha*` field before concluding a search found nothing:

    Array.from(document.querySelectorAll('input[type=hidden]'))
         .map(i => ({n: i.name, v: i.value}))

An empty one where a token belongs means the answer on screen is not an answer.

## What to hand off

The whole flow, because it cannot be split: press SEARCH (expect a challenge),
identify **your own** listing rather than a same-name stranger, submit the email
address, then **find and reply to the acknowledgement email**. There is a phone
fallback staffed 8am–11pm EST, which is worth knowing — a human who can locate a
record sidesteps the form entirely.

## What the reply did not cover

Nothing about scope: suppression versus one-time removal, whether multiple matching
records are handled together, whether removal reaches the subject's name where it
appears on **other people's** listings as a related person, whether any criminal or
court entry is attributed, or FCRA scoping. All re-asked.

The sibling-site question also went unanswered — and it had arrived as two mangled
`google.com/url?q=…` redirects rather than two domain names (see
[[_SILENT_FAILURES]] §51), so it may simply have been illegible. Re-sent as plain
text with no links.

> **When a broker ignores one question but answers the rest carefully, check how
> that question arrived before assuming it was dodged.**

## Confirmed — and they did it from the email, not the form (updated 2026-08-19)

> "From the information you provided, we have removed your information from our
> database at privaterecords [dot] net"

Recorded `confirmed`. What makes this worth reading twice is *how* it happened.

Their documented self-service route is a search form that is bot-gated and refuses
silently — a hidden empty `captchaId`, no error, no results (see the section above
and [[_SILENT_FAILURES]] §59). That route was impassable. So the request went
nowhere near it: a human read the identifiers in the letter and did the work.

> **When a self-service form is broken, say so plainly and leave the request
> standing.** Do not treat the form as the request. A support desk that has your
> identifiers in writing can act on them directly, and several will — the form is
> their preferred intake, not a precondition.

The bug report was sent explicitly *not* as a demand: *"I am not asking you to do
anything about my request as a result of this."* Two rounds later the removal was
done anyway. Reporting the fault and pressing the request are separable, and
keeping them separate is what makes the fault report land as help rather than as
leverage.

### The caveat they volunteered, and why to keep it

> "If your name still appears in our listings, it is possible we were unable to
> distinguish your listing across multiple similar listings, based on the
> information provided."

That is the common-name hedge, stated honestly rather than buried. It means the
confirmation is scoped to whichever listing they matched — so **re-verify**, and
use the phone line (staffed 8am–11pm EST) if a listing survives, because a human
can disambiguate where a form cannot.

### Still unanswered after two rounds

Suppression versus one-time removal; whether multiple matching records were handled
or only one; whether removal reaches the subject's name on **other people's**
listings as a related person; whether any criminal or court entry is attributed;
FCRA scoping; and the sibling-site question.

The sibling question has now failed to arrive twice — once as mangled redirect
links, once as bare domain names that the mail client linkified and wrapped anyway.
See the correction appended to [[_SILENT_FAILURES]] §51: write it as
`privatereports [dot] com` or describe it in words, because a bare hostname is not
safe either.

> **Update 2026-08-19: the family is SIXTEEN, not thirteen.** Mining the A-record
> sweep found `checksecrets.com`, `inmatessearcher.com` and `sealedrecords.net`
> sharing an address with an already-confirmed member, and the path test then held
> for all three. Note that these three are branded around **inmate searches, sealed
> records and mugshots** — so the criminal-record question in the standard letter
> stops being boilerplate for this family. See [[_BROKER_FAMILIES]].

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Private Records LLC
- **Registered address:** 1317 Edgewater Dr #1255, Orlando, FL
- **Filed contact email:** support@privaterecords.net
- **Website:** https://www.privaterecords.net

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
