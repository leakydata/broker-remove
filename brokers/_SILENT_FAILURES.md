# Silent failures — requests that look filed but aren't

The dangerous failure in this work is not the broker who refuses you. That one is
loud: you get a bounce, a "we don't accept email", a form that won't submit. You
know to try something else.

The dangerous failure is the one that **looks exactly like success**. You fill the
form, the page says thank you, the tracker says `submitted`, and nothing was ever
filed. Months later you are still listed, still being sold, and you believe you
opted out. Every hour spent on the loud failures is wasted if the quiet ones go
uncounted.

This file catalogues the ones actually encountered, so you can check for them
rather than discover them.

## The rule that catches all of them

**Record `submitted` only when the broker has handed you something.** A reference
number, a ticket ID, a confirmation email, a named human replying. Something that
came *from them* and that you could quote back.

Your own screenshot of a thank-you page is not that. It proves the page rendered;
it does not prove a record was created, and — as below — it does not even prove
the request said what you thought it said.

---

## 1. The form recorded a different request than you selected

**Seen on:** Epsilon (see `epsilon.md`)

A portal offering several request types (delete / do-not-sell / do-not-share)
where the wrong one silently stays selected. Three consecutive "Delete" requests
were logged as "Do not sell". The confirmation page is identical for every type,
so nothing on screen distinguishes them.

Root cause there: clicking a radio **by element reference** gave it a focus ring
without checking it, and the default option remained selected. A focused radio and
a selected radio differ by a few pixels.

**Check:** screenshot the radio group and confirm the circle is *filled*, not
merely outlined, before you fill anything else. If the broker emails a request ID
that names the request type, read it — that is your only independent confirmation.

**Why it matters beyond one broker:** delete and do-not-sell are not
substitutes. Opting out of sale while believing you requested deletion leaves the
record in place indefinitely.

## 2. The request needs a confirmation click you never made

**Seen on:** Epsilon (Delete), Affinity Solutions, PeopleFinders, Radaris

Deletion requests very often require email verification. The pattern:

> "One More Step! Your identity needs to be verified."

Until the emailed link is clicked, **the request does not exist**. The submission
page still congratulated you. Two ways this goes wrong:

- **Nobody clicks it.** The mail lands in a mailbox nobody watches, or arrives
  after you've moved on. One request sat unverified for a day, indistinguishable
  in the tracker from a completed one.
- **The link expires first.** PeopleFinders gives **24 hours**, states so plainly,
  and on expiry says: *"This link has already been used or has expired. Please
  restart the process."* Restarting there means solving a CAPTCHA again.
- **The link is corrupted in the plain-text part of the email.** Multi-part mail
  carries an HTML body and a plain-text fallback, and the fallback is where
  verification links get mangled. Two observed in this project: one lost the `=`
  and the first two characters of its signature, producing *"Security error,
  signature doesn't match"*; another lost the `=` from a `ticketid` parameter.
  Both look like a rejected or expired request rather than a truncated URL.

  **Always take the href from the HTML part**, not the text you can read. If a
  verification link fails with a signature or token error on first use, suspect
  the copy before you suspect the request.

  Across five verification mails from one sender, three were intact and two were
  corrupted, so it is not a property of the sender — it is per-message, and the
  corruption always ate the `=` plus the first character or two after it
  (`&signature=fFoY...` arriving as `&signature<garbage>oY...`). A truncated
  signature produces a confident-looking rejection, not an obvious parse error,
  which is what makes it worth knowing.

**A variant that is easy to miss: the step is a *reply*, not a click.** One
broker's flow ends:

> *"An acknowledgement email will be sent to you immediately. **Respond to the
> acknowledgement email to authorize removal of your listing. If you do not
> respond to the email, your listing will NOT be removed.**"*

There is no link. An acknowledgement that reads like a receipt is the thing you
must answer, and treating it as confirmation leaves the listing live while your
mailbox appears to say otherwise.

**Check:** if a broker mentions verification at all, the request is not filed
until you have seen a page that says something like *"Your request is confirmed!"*
— or, in this variant, until you have **sent a reply**.
Treat submission and verification as **one** step. Search the mailbox for pending
"confirm your email" mail before every session — an unclicked link is a request
you have already paid for and not collected.

## 3. The address bounced

**Seen on:** several — see `_DEFLECTIONS.md` and CONTRIBUTING.md

A bounce arrives in a *different* mailbox thread from the one you sent, so it is
easy to miss. A bounced request and a pending request look identical in a tracker.

- **Hard bounce (550, "address not found")** — the published address is dead. The
  real contact is usually in the privacy policy or a state data-broker registry.
  `privacy@<domain>` published in a directory bounced while the working address
  was an ordinary support mailbox.
- **Soft bounce ("delivery incomplete", retrying)** — not yet a failure; the
  provider retries for ~48h. Don't re-send immediately, but don't just wait it
  out either — check the domain (below), because some of these never arrive.
- **DNS failure ("domain couldn't be found")** — the company is gone. Mark
  `unreachable`; there is nothing to chase.
- **`550 5.7.133 SenderNotAuthenticatedForGroup`** — the published address is a
  Microsoft 365 **distribution group configured to accept internal senders only**.
  It is not dead; it is structurally unable to receive mail from the public:

  > *"The group privacy only accepts messages from people in its organization or
  > on its allowed senders list, and your email address isn't on the list."*

  A company can publish `privacy@` as its privacy contact and have it silently
  reject every consumer who writes to it. The real address is usually in the
  privacy policy — in one case `privacyrequests@` at the same domain. Worth telling
  them about the misconfiguration when you resend; they generally do not know.
- **Google Workspace equivalent** — same failure, different wording:

  > *"the group you tried to contact (privacy) may not exist, or you may not have
  > permission to post messages to the group"*

  A Google Group that is not open to external posting. Note the phrasing invites
  you to conclude the address is wrong ("may not exist"); it exists, it just will
  not accept you. Two of the brokers in this project published such an address —
  one on Microsoft 365, one on Google Workspace — so check the privacy page for a
  second address (`dpo@`, `privacyrequests@`, `legal@`) before assuming the company
  is unreachable.

**Both variants are worth reporting back to the broker when you resend.** A
published privacy contact that rejects every consumer is almost never deliberate,
and a company that fixes it stops turning away everyone else's requests too.

**The soft bounce that is really a dead domain.** A broker whose DNS returns
SERVFAIL produces a *soft* bounce, not a hard one: the mail provider cannot tell
a broken nameserver from a temporarily unreachable one, so it reports "Delivery
incomplete... will retry for 47 more hours" and keeps trying. For two days the
request sits in the tracker looking pending, and only then fails — if you are
still watching by that point.

Check any soft bounce that survives its first day:

```bash
host <domain>            # SERVFAIL or NXDOMAIN means it will never arrive
host -t MX <domain>      # no MX means no mail route even if the domain resolves
```

Two brokers in this project turned out to be dead this way. One announced itself
immediately with "the domain couldn't be found"; the other spent 24 hours looking
like an ordinary slow delivery. Same outcome, very different visibility.

**Check:** search for delivery-status mail *first* in every pass, before replies.

## 4. The form silently discarded what you typed

**Seen on:** Epsilon, Spokeo, LexisNexis, Acxiom, PeopleSearchNow

Several variants, all ending with a field that is empty when you thought it was
filled:

- **`form_input` reports success and leaves the box empty.** Common on
  React-controlled inputs. The tool says it worked. It did not.
- **The page moves between your click and your keystrokes.** Content loading below
  re-anchors the viewport; the click lands correctly, the text goes nowhere. Worse,
  with no field focused those keystrokes can land on *other controls* and change
  them.
- **An entry was typed but never committed.** Forms with "Add Person" / "+" buttons
  discard the typed value unless you press the button, and only complain at the
  very end.
- **An ad overlay resets the form.** A vignette interstitial wiped a completed form
  on one site; a layout shift invalidated element references on another.
- **Values shift down by one field.** Dismissing a cookie banner mid-form moved
  every entry into the next box — the city landed in the State dropdown and
  silently set the wrong state, which would have misstated residency on a legal
  request.

**Check:** screenshot and read the values back before submitting. For fiddly
forms, click *one* field by coordinate, confirm the caret is in it, then **Tab**
between the rest — tab order is immune to the page moving. Verify dropdowns
individually; they often accept programmatic input when text boxes don't.

## 5. The auto-reply was a gate, not a receipt

**Seen on:** Brandwatch

An automated acknowledgement that reads like confirmation, and is actually a
conditional. Buried below the reassuring opening:

> *"If you believe we have collected data on you as a Content Author, please reply
> to this email indicating your desire for us to proceed with your request."*

Nothing happens until you reply. The message opens with *"We confirm receipt of
your message"*, which is exactly the artifact you were told to wait for, so it is
easy to file as done and move on. The request then sits unprocessed forever, with
a receipt in the mailbox proving it was received.

The tell is a conditional in the auto-reply: *if you believe... please reply*, *if
this applies to you, complete...*, *should you wish to proceed, confirm...* Any
sentence putting the next move back on you means the request is parked.

**Check:** read auto-replies to the end rather than filing them on the strength of
the first line. If the body asks for anything at all — a confirmation, a category
choice, a form — the request is not filed until you supply it.

**Then check that your confirmation reached a person.** Replying to the address
the auto-reply came *from* can simply trigger it again: a confirmation sent to
`PrivacyAutoreplyBW@` returned the identical canned message, leaving no way to
tell whether anyone saw it. Send confirmations to the **monitored** address you
originally wrote to, not to the auto-responder, and say you are re-sending and
why. Two identical auto-replies in a thread is the tell.

**Related trap: the category fork.** The same reply split requests into "Users"
(indexed on business email) and "Content Authors" (indexed on social handle), with
different scopes and different answers. Picking the wrong one, or not picking, gets
a truthful "we hold no data about you" that only answers the category you did not
mean. Answer both explicitly.

## 6. The submission failed on their end

Not every failure is subtle. A correctly completed form can return a plain
server-side error:

> *"Error submitting URL — Your request could not be submitted at this time,
> please try again later or contact us by email or phone."*

Worth stating because the instinct is to assume you did something wrong and go
looking for the mistake. Nothing was wrong with the request. The fix is to
re-stage and submit again, and — if it fails twice — use the phone or postal route
rather than continuing to feed a broken endpoint.

**Record it as unfinished, not submitted.** A form that errored is exactly as
unfiled as one never started, and the CAPTCHA you just solved is spent.

## 7. The request was filed against the wrong identity

Brokers index on prior addresses and disconnected phone numbers as much as current
ones. A request naming only your current details can be honestly processed and
still leave several records untouched — the broker will tell you they found
nothing, and be telling the truth.

**Check:** list every email, prior address, and old phone number on every request.

**The sharper version: some brokers index on *nothing* you sent.** Several
categories are searchable only by a key the standard letter never contains —
social handles, phone numbers, VIN or plate, device or advertising IDs. There the
letter is not merely incomplete, it is unanswerable, and a truthful "no records
found" is the expected reply. Read what the broker says it indexes on, and send
that. See `_CATEGORY_VARIANTS.md`.

**The mirror failure: the identifier you cannot produce.** Some forms require a
key the consumer does not have — a device ID for a TV-advertising deletion, a
profile URL that the public search never exposes. Check whether a *different*
request type on the same form has a lower bar: one broker gated Access and Delete
behind a device ID while offering a full household opt-out on address alone.
Picking the achievable request beats abandoning the form, as long as you record
which right remains unexercised and why.

---

## 8. The answer was phrased more broadly than the question

A people-search site with an address-keyed index required city **and** state to
run a removal search. The search for one former city came back:

> *"We were unable to find any search results for &lt;name&gt;."*

That sentence names a person and nothing else. The query named a person **and a
city**, and the answer is only true of that city. Read at face value it says the
index holds nothing about you; what it actually says is that the index holds
nothing about you *there*.

This is worth its own entry because it does not feel like a failure mode. There
is no error, no bounce, no unanswered mail — just a clean negative result that
invites a conclusion one size too large. Somebody with eight former addresses who
searches one of them and stops has recorded `not_found` against seven addresses
they never checked.

The same shape turns up in confirmation emails: *"your information has been
removed"* when what was removed was one profile among several, and *"we do not
sell your personal information"* answering a request that also asked for
deletion.

**Check:** write down the query, not just the answer. If the answer is not
scoped as narrowly as the question was, it has been generalised for you — and
generalising back down is your job, not theirs.

**The fix is usually not more searching.** Where a search is gated per query — a
CAPTCHA from the second search onward is a common arrangement — running it once
per address is exactly the expensive path the gating is designed to create. Put
the whole list of localities in one email to the operator instead and ask for
suppression at the record level. One message covers what eight searches would.

## 9. The validation error that does not say anything

A privacy-request form rejected a telephone number formatted with dashes. What
happened on submit: the field acquired a **red outline**. No message, no text
under the field, no scroll to the error, no change to the button. The page simply
did not advance.

The field was optional. So the shape of the failure was: an optional field,
filled in helpfully, silently blocked a request that would have gone through if
it had been left empty.

Two things follow.

**For a person:** a form that does not advance and does not say why reads as
broken, and the reasonable response is to give up and assume the company's site
is at fault. The removal does not happen. Nobody records a failure, because from
the outside nothing failed.

**For automation:** this is why a submit must be followed by a screenshot and an
inspection, never by an assumption. A click that returns success at the tool
level tells you the click landed, not that the form accepted it. Look for the
confirmation you expected — and if you do not see it, look for what turned red.

**Check:** after any submit, confirm the page actually changed. If it did not,
re-read the form fields before re-reading your input. Try the most
machine-friendly format for anything with a format (`+1XXXXXXXXXX` for phone,
ISO dates), and when a field is optional and awkward, leave it out.

## 10. The guard that could not see the file it was guarding

Not a broker's failure — ours, and worth recording because the shape recurs.

This repository is public, so a scanner checks every file for values from the
profile before anything is committed. It ran. It reported **zero**. In the same
commit, a real telephone number went public inside a new playbook.

The scanner listed files with `git ls-files`, which lists *tracked* files. A
brand-new file is not tracked until the commit that adds it. So the check was
structurally blind to exactly one category of file: **the ones being published
for the first time** — which is where new prose lives, and where personal data is
most likely to have been typed in by hand.

The fix is one flag: also list `git ls-files -o --exclude-standard`, which is
untracked-but-not-ignored, i.e. precisely "what would be published if you
committed everything". Gitignored paths stay out of scope; those are where
personal data is supposed to live.

**The general lesson is about how a guard reports success.** A check that says
"0 problems" when it examined nothing is worse than no check, because it
manufactures the confidence that stops you looking. When writing one, ask what it
does when the input set is empty — and prove it can fail by feeding it something
that should trip it. A guard you have never seen go red is a guard you have not
tested.

## 11. The published privacy address belongs to a mailbox nobody reads

One people-search site publishes another company's support address as its privacy
contact. Write there and you get:

> *"This is an automated message from Whitepages support. If you are trying to
> contact us, please submit a ticket using this form..."*

Follow the chain: a consumer reads the site's own privacy policy, sends a deletion
request to the address it names, and receives a prompt, polite, branded reply. It
is not an acknowledgement — it is a redirect — but it arrives within seconds and
looks like the system working. Nothing is filed. Nobody is told.

This is worse than a bounce in every respect. A bounce is loud, immediate and
unambiguous; this is quiet, plausible and reassuring.

**Two checks follow.**

First: **an auto-reply is not a receipt.** Read what it actually says before
recording anything as submitted (see §5). "We have received your message" and
"please use this form instead" are different sentences with very different
consequences, and both arrive in the same second.

Second — and this is the one that scales — **consolidating onto a shared contact
multiplies the failure.** `scripts/family_scan.py` groups brokers by contact
address precisely to send one letter instead of a dozen. If that address is a
dead channel, one bad contact silently voids a dozen requests, every one of which
reads as `submitted`. The scan now flags any group whose shared address nothing
has confirmed, because the leverage that makes consolidation worth doing is
exactly what makes an unverified shared address dangerous.

**The right move when you find one:** do not keep writing to it. Find the route
that opened a real ticket for the parent brand and raise the sibling *there* —
an existing ticket already carries the identity verification, and a reply to it
cannot be silently dropped in the way a fresh message to a dead mailbox can.

## 12. The form made you choose which right to exercise

A large compiler's privacy form has one dropdown labelled **Privacy Choice**, and
its options are not categories of data but *rights*:

    Request to opt out of sale/sharing
    Request to correct inaccuracies
    Request to delete
    Request to access
    Request to limit use/disclosure of sensitive personal information

It is a single-select. So one submission exercises **one right**, and nothing on
the page says that the others were not requested.

A consumer who wants their record deleted *and* wants it to stop being sold picks
"delete", submits, and receives an accurate confirmation that their request has
been processed. It has been. The sale continues.

This is a variant of the wrong-request-type trap (§1), but it is worse in one
respect: there is no misclick to notice afterwards. The form did exactly what was
asked. The gap is between what the consumer wanted and what the interface let them
say in one pass, and no artifact anywhere records the difference.

**Check:** wherever a form asks you to *choose* a right, assume every other right
was declined by omission. Submit once per right you actually want, and keep the
confirmations separately — two receipts reading "your request has been processed"
are not interchangeable, and only the pair shows both were asked for.

The same shape appears as separate form URLs rather than a dropdown: one broker's
autoresponder supplies three distinct OneTrust links for opt-out, deletion and
access, and "the privacy form" is whichever one you happened to open.

## 13. Checkbox or dropdown: the same rights, one interface choice apart

Two brokers, the same five or six statutory rights, and a difference that decides
whether a consumer gets what they asked for.

One presents them as a **single-select dropdown**. Pick "Request to delete",
submit, receive an accurate confirmation. The opt-out was never requested, and
nothing anywhere records that.

The other presents them as **checkboxes**. Tick all of them, submit once, done.

Neither interface is described anywhere as a policy choice. Neither company is
doing anything a regulator would obviously object to. But one of them turns a
complete request into a partial one by default, silently, at zero cost to itself,
and the other does not.

**Check, on any rights form:** count the request types, and count how many you can
select. If it is one, submit once per right and keep the confirmations separately.
If it is a checkbox list, read to the bottom of it — the useful ones are often
below the fold, and "withdrawal of consent previously provided" in particular is
worth ticking even where you gave none, since some brokers assert consent through
the privacy policy itself.

## 14. Our own checker called a live company dead

The address-verification sweep fetches each broker's privacy and contact pages. If
nothing answered, it recorded **UNREACHABLE** and marked the address unverified —
which reads, to anyone using the registry later, as "this company is gone, stop."

Seven brokers were written off that way and were not gone. Their sites sit behind
a CDN that refuses scripted requests: the connection is reset before any HTTP
status exists, which looks identical to nothing being there. DNS resolved. MX
records resolved. Mail would have been delivered.

The distinction the check was missing is small and decisive:

| Observation | Meaning |
|---|---|
| DNS does not resolve | Nobody is there. This is the only case that means "stop". |
| DNS resolves, connection refused | A CDN is refusing **us**. Says nothing about the address. |
| Connection accepted, 403 | The server is refusing us politely. Same conclusion. |

Now only a DNS failure yields UNREACHABLE; a resolving domain that will not talk
to us is BLOCKED, and BLOCKED deliberately leaves the existing verification flag
alone, because being unable to read a website is not evidence about a mailbox.

**The general lesson is about which way a check fails.** This one failed toward a
confident negative — it did not say "I could not tell", it said "unreachable", and
that word closed the question. A checker that cannot distinguish *absence* from
*being refused* should report uncertainty, not absence. Where it cannot, the
verdict it emits must be the one that costs least when wrong.

## 15. The route is a photograph of a route

A background-check site's privacy policy, dated **effective March 1, 2025**, has
essentially every actionable link rewritten to point at **web.archive.org
snapshots from October 2024** — the opt-out page, the help page, terms, and the
`mailto:` for its own privacy address.

Click "opt out" and you land on the Internet Archive's photograph of a form. It
renders. It has fields. It cannot submit anything. Click the privacy contact and
the Archive opens instead of a mail client. Meanwhile the live opt-out URL
redirects back to the privacy policy, so arriving from any other direction is a
loop. The address on the home page hard-bounces.

The site therefore publishes **no working removal route at all**, while presenting
a policy that is current-dated, professionally worded and comprehensive.

The likeliest cause is a lazy restore — the page rebuilt from an archived copy of
their own site with the Archive's link rewriting left in — not a designed
obstacle. **The cause does not matter to the outcome.** Anybody who has tried to
opt out since March has failed, and almost none of them will know: the form looked
right, it accepted their typing, and nothing said otherwise.

**Check:** before recording a route as available, confirm the links go somewhere
**live**. An `archive.org` URL inside a privacy policy is a dead route, not a
quirk. And a page that looks maintained — recent date, careful prose — is evidence
about the writing, not about the plumbing.

**Read the policy's text for an address rather than following its links** — that
much is right, and it is how the second address was found here. In this case it
bounced too, with the same 550: both published addresses are dead and the site has
no route in of any kind.

**A postscript on how I got that wrong.** Seeing live Google MX records for the
domain, I concluded mail was being delivered and wrote that down. It was not. An
MX record means the domain accepts mail *routing*; whether a given mailbox exists
is decided by the receiving server afterwards, which is exactly what a 550 is. §14
above is about not treating a refusal as an absence; this is the same error
inverted — treating infrastructure as evidence of a mailbox. Neither DNS nor MX
tells you an address works. **Only a delivered message does.**

## 16. Deleting the record can un-suppress the phone number

A perverse case, and one that produces the exact opposite of what was asked for.

If a telephone number sits on a marketing company's internal do-not-call or
do-not-text list, that entry is frequently **a property of the consumer record**
rather than a standalone row. Delete the record and the suppression goes with it.
The number becomes eligible for calling again — *because* the consumer asked for
their data to be deleted.

Nothing in the confirmation reveals this. The deletion was performed exactly as
requested, the reply is accurate, and the first sign anything is wrong is a call
some weeks later.

**Ask for both, as separate operations:** delete the record, **and** add the
telephone numbers to the do-not-call and do-not-text suppression lists as
standalone entries that survive the deletion. Then ask the confirmation to state
both separately — one sentence covering "your request has been completed" is not
enough, because these are different operations on different tables and only one of
them is the one you would notice missing.

The same shape applies to email addresses and unsubscribe lists, where the
consequences are milder but identical in kind: an unsubscribe flag attached to a
deleted record is a deleted unsubscribe flag.

**The general form:** where a suppression is stored *as an attribute of* the thing
being deleted, deletion destroys the protection. Any time you ask for both
deletion and suppression, ask which table each lives in.

### One broker publishes this in its own opt-out form

Not an inference — a B2B prospecting company states it on the form itself:

> *"Please note that if you would like to request deleting all information we may
> have connected to your email, we may not be able to keep a record of your opt-out
> preference and **add information to the database again**."*

And describes the alternative correctly:

> *"we will remove the profile and business information linked to this email from
> our database, **keeping the email address for purposes of respecting your
> opt-out preference in the future**"*

So there, **asking for deletion makes you re-addable and opting out does not.**
The usual advice inverts, and it is only safe to invert because they said so.

**Do not generalise it.** At a broker with no persistent suppression list, deletion
remains the stronger request; the point is that the right choice depends on how
suppression is stored, which is invisible from outside unless the broker says.
So: **read what the route tells you before choosing which right to exercise.** The
information is occasionally right there, and where it is, it changes the answer.

## 17. The negative that answers a narrower question than you asked

A market-research company replied within half an hour:

> *"upon checking no records or data found connected to this account."*

A written negative, promptly given, and it looks like a clean close. Read the last
two words again.

**"This account"** is not what was asked. The letter did not ask whether the
subject had an account — at a panel business you would expect not — and an account
lookup returning nothing is entirely consistent with data existing. Panel and
survey records are commonly held against a **panellist ID** with identifying
details in a separate table, and firms of this kind also hold third-party-acquired
data about people who never registered for anything.

So the reply may be completely true and completely uninformative. Nobody is being
evasive; somebody typed a name into the system they administer and reported what it
said.

**Check the noun.** A negative is only as broad as the thing it was searched
against, and the reply usually names it: *this account*, *our customer database*,
*your profile*, *the name and email provided*. Each of those is narrower than "any
record about this person", and the gap is where the record sits.

**How to press without being unreasonable.** Ask the narrower question back, and
offer a form of words that would close it:

> *"If the answer is still none, please say so in those terms — 'we hold no record
> corresponding to this person, under any identifier' — and I will treat the matter
> as closed and not write again."*

That is easy to grant if true, and it converts an account lookup into a real
answer. It also makes the second request obviously reasonable rather than
persistent for its own sake.

**Do not record `not_found` on a scoped negative.** `not_found` should mean the
operator says they hold nothing; a reply that says they found nothing *in one
place* is a partial answer, and filing it as an outcome retires a broker that was
never actually searched.

## 18. The mailbox was full

A third bounce class, and the only one that is **temporary**:

> *"Delivery has failed to these recipients or groups: css-support@... The
> recipient's mailbox is full and can't accept messages now. Please try resending
> your message later."*

Not a dead address and not a dead domain. The mailbox exists, the domain is
healthy, the company is trading — the message was refused for want of space.

Three bounce classes now, and they call for three different actions:

| What the DSN says | What it means | What to do |
|---|---|---|
| `550 address not found` | Domain lives, mailbox does not | Find another address |
| `domain couldn't be found` | No DNS at all | Record `unreachable`, stop |
| **`mailbox is full`** | **Address is real, temporarily refusing** | **Retry later — do not re-route** |

**Why it deserves naming.** The instinct on any bounce is to go looking for a
different address, and here that is the wrong move: the published address is
correct and will start working again. Re-routing to some other mailbox found on
the site sends the request somewhere worse.

**And it is the easiest of the three to lose.** A full mailbox is a transient
state, so the retry has to be *diarised* — nothing will remind you, and a request
recorded as `failed` and never revisited is indistinguishable from one that was
refused. Record it as failed with the reason, and set a date.

One more thing this DSN gave away: the address written to was `privacypolicy@`,
and the bounce came back naming `css-support@`. The published privacy address is
an alias forwarding into a customer-support queue — so privacy requests land in
the same tray as billing questions, which is worth knowing even after the mailbox
empties.

## 19. The same reply, twice — you are talking to a template

A site's support desk answered a detailed request with a canned message. The reply
was answered point by point: it had asked for a page URL, so the follow-up
explained that the URL patterns 404, supplied eleven addresses to search instead,
and pointed out that their own form's title showed they had searched by *name*
while the pages are keyed to an *address*.

The response was the **same message again**. Word for word. Same greeting, same
request for a URL, same closing.

**Two identical replies mean nobody read either one.** Not indifference —
mechanism. Somewhere between the mailbox and the person there is a template that
fires on inbound, and the thread will produce that template indefinitely. A third
message will get a fourth copy.

**Check:** before writing a considered reply, compare it with the last one you
received. If they are byte-identical, the channel is a loop and the effort is
wasted. Diff them; do not skim them — canned replies are designed to read as
personal, and the tell is exactness rather than tone.

**What to do instead:**

1. **Switch channel.** A form, a phone number, a postal address, a regulator
   complaint — anything that is not the mailbox that is looping.
2. **Use whatever the template gave you.** The canned reply is usually not
   worthless: this one contained a working self-service form URL that the first
   message would never have produced.
3. **Record it as `manual_required`, not `submitted`.** A request sitting in a
   template loop has not been received by anyone, and filing it as in-flight means
   it is never revisited.

**And keep both copies.** Two identical replies to substantively different
messages is good evidence that a company's stated privacy channel does not
function, which is precisely what a regulator complaint needs.

## 20. The state dropdown that omits your state — and picks another one for you

An education-data company's privacy request form has a required **State of
Residence** dropdown. Its options are only the states with comprehensive consumer
privacy statutes: the list runs Oregon straight to Rhode Island. A Pennsylvania
resident has nothing to select, so the form cannot be submitted at all.

That much is the residency gate in its most concrete form — not a policy argued in
a reply, but a control that will not accept you (`_DEFLECTIONS.md` §3, §23).

**The second half is worse.** The field is a type-ahead. Typing "Pennsylvania" did
not reject the entry and did not say the state was unavailable. It silently
resolved to **"Colorado"** and left that sitting in the box.

Follow what that does to somebody filling the form at normal speed: they type their
state, the box accepts *something*, they move on, they submit. The form now records
a Pennsylvania resident as a Colorado resident — on a privacy request, under a
notice saying the information is used to verify identity, where state of residence
decides which statute is applied. Nobody intended it and nobody would notice.

**Check, on any form with a state or country selector:**

- **Read the option list before typing.** If your state is missing, that *is* the
  answer, and no amount of filling in the rest will change it.
- **Re-read the field after typing.** A type-ahead that substitutes rather than
  refuses is not rare, and the substitution looks exactly like a successful entry.
- **Never submit a state you do not live in**, even where the form leaves you no
  other option. These forms frequently carry a certification, and a false statement
  of residence turns a lawful request into a defective one — and hands the company
  a reason to void it later.

**What to do instead:** report both faults in writing, and ask them to process the
request as a matter of company policy while stating the basis they applied. A
non-discrimination notice on the same form is worth quoting back: declining a
deletion request solely because of where somebody lives sits oddly beside it.

## The pass that catches these

1. **Bounces before anything else.** A bounce invalidates a request you have
   already recorded as sent.
2. **Unclicked verification links.** Search for pending "confirm your email" mail;
   these expire.
3. **Request IDs against intent.** Where a broker names the request type back to
   you, read it rather than assuming.
4. **Re-check listings after the stated window.** See `verify_removals.py`. A
   submission is not a removal, and records reappear.

---

## Not every privacy email is a broker reply

Removal **services** — the paid subscriptions that offer to opt you out of
hundreds of sites — send mail that looks superficially like broker
correspondence: "N data broker sites expose your information right now",
scan results, progress reports.

They are not data brokers and do not belong in the registry or the tracker. Two
reasons to keep them out deliberately:

- **They inflate the numbers.** A scan result claiming a hundred exposures is
  marketing, not evidence, and mixing it into a tracker built on broker-issued
  artifacts corrupts the one thing that tracker is for.
- **An account may exist as a side effect.** Some broker opt-out flows funnel
  through a removal service and create an account in your name along the way. That
  account is worth dealing with — but as an account to close, not a broker to file
  against.

During an inbox pass, skip their mail the same way you skip newsletters. If a
removal service needs attention, it is a separate task with a separate goal.

---

## The "verified" flag that verified nothing

Worth recording because it happened here, in this project's own data, and it is
the same shape as everything else in this file.

The registry has an `email_verified` field, and `validate.py` warns when a
guessable address (`privacy@`, `support@`, `info@`) is used **without** it. Sound
design. But the bulk import set `email_verified: true` on every scraped entry —
**504 of 536 addresses claimed a verification nobody had performed.** The check
keyed off the flag, so it passed on all of them and reported zero warnings.

The cost showed up in a single afternoon: **four of thirteen** such addresses
hard-bounced with 550, and in three of those cases the site published no
alternative address at all. Each bounce is a request that never existed while
looking, in the tracker, exactly like one awaiting a reply.

**The general rule: a boolean that defaults to the reassuring value is worse than
no boolean.** It converts "unknown" into "fine" everywhere at once, and it does so
silently, which is precisely when nobody looks again.

**The fix, and what makes it stick:**

- `email_verified` now means *there is positive evidence this address accepts
  mail* — a reply, an acknowledgement, a ticket reference — derived from the
  tracker rather than asserted at import.
- A companion field, `email_verified_by`, records *how*: `delivery_evidence`,
  `privacy_policy`, `state_registry`, `broker_reply`, or `bounced`. `validate.py`
  now warns when `email_verified` is true with no `email_verified_by`, so the flag
  cannot be set again without saying on what basis.
- Rerunning that gave 166 verified on evidence and 368 honestly unverified, and
  turned 0 warnings into 281.

**When you inherit a dataset, check what its confidence fields were populated
from before trusting them.** A field named `verified` invites you to skip exactly
the check it was meant to prompt.

---

## Ranking that inverted its own purpose

The address-verification sweep proposed replacing these:

| Held | Proposed |
|---|---|
| `dataremoval@` | `info@` |
| `removalrequests@` | `info@` |
| `consumerchoice@` | `info@` |
| `americas.dpo@` (a Data Protection Officer) | `hello.marketing@` |

Every one is backwards. The last would have sent a deletion request to a
marketing team.

The cause was a one-line assumption. Local-parts were ranked by matching against
a preference list **anchored to the start of the string**, and the list contained
none of the purpose-built removal terms. So `dataremoval`, `removalrequests`,
`consumerchoice`, `delete_mydata` and `americas.dpo` all fell through to
"unrecognised" — which scored *worse* than a bare `info@` that did match. The
tool then confidently recommended the downgrade.

**What makes this the same failure as the rest of this file:** the output looked
authoritative. A verdict called `REPLACE`, with an arrow and a plausible address,
reads as a considered judgement rather than a fallthrough. Nothing said "I did not
recognise this."

**Three fixes, all worth copying:**

1. **Rank by intent, matched anywhere in the string.** `americas.dpo` is plainly a
   DPO address; `privacyanddatacompliancereview` is plainly a privacy one.
   Prefix-anchored matching cannot see either.
2. **Put purpose-built removal addresses at the top.** A broker publishing
   `dataremoval@` or `consumerchoice@` has built a channel for exactly this
   request. That beats a general mailbox even though both certainly exist.
3. **Never trade down.** A swap is only an improvement if the new address ranks at
   least as well. Where the published address is *worse* than the one held, keep
   the good one and record the published one as `email_alt` — a fallback, not a
   replacement. A deletion request to `sales@` is worse than one to an unpublished
   `privacy@` that might bounce, because **a bounce at least tells you it failed.**

Fifteen records now carry a fallback address instead of having lost one.

## 21. The only contact is an unsubscribe alias

A broker with no privacy page and no opt-out URL sometimes carries exactly one
published address, and it is an **unsubscribe** alias -- often on a mail-sending
domain that is not theirs, with a per-brand tag in the local part.

Three failures hide in that one address, and they look identical from outside:

- The alias may not exist. `unusubscribcfmf@seememail.net` -- note the misspelling
  -- is either the broker's own typo, faithfully copied, or a transcription error
  introduced upstream. One of those bounces and one does not.
- It probably reaches a **service provider**, not the company holding the record,
  so even a delivered message may never meet anyone who can delete anything.
- Unsubscribing and deleting are **different systems**. An unsubscribe suppresses
  mailings, frequently by *keeping* your address on a suppression list. A cheerful
  "you have been unsubscribed" therefore reads as success while the record stands.

**The fix is one paragraph in the letter**, naming the ambiguity and refusing the
narrow reading: say that if this is an unsubscribe alias rather than a privacy
mailbox, it should be forwarded or redirected, and that it is not to be treated as
a mailing preference. Silence afterwards still means nothing -- but a reply now has
to pick one of the three, and every one of those is a usable answer.

## 22. The click that lands somewhere else

Filling a form by clicking a coordinate and typing assumes the page is still where
the screenshot said it was. On several privacy forms it is not: focusing a field
scrolls it into view, a sticky header collapses, a cookie banner appears and
reflows the body. Every one of those moves the *next* field by tens of pixels
between the screenshot and the click.

The failure is silent in the worst way, because the typing still succeeds -- into
whatever is now under the cursor. One staged form ended up with the first name in
the **email** field and five other fields empty. Had it been submitted, it would
have been a well-formed request for a person who does not exist, and the response
would have been a truthful "no records found".

Three habits that fix it:

- **Prefer `form_input` with an element reference over click-then-type.** It
  addresses the field by identity rather than by position, so scrolling cannot
  misdirect it. It is also immune to the cookie banner that appears mid-batch.
- **Never batch more than one click-and-type on a page that scrolls on focus.**
  Coordinates inside a batch all refer to the screenshot taken *before* the batch.
  The first action can invalidate every coordinate after it.
- **Screenshot before submitting, and read the values, not the layout.** A form
  that looks filled is not the same as a form that is filled correctly.

The same reasoning applies to checkboxes. Three request-type boxes reported
"clicked" and were still unchecked, because the page had shifted under each one.

## 23. The form collects eight identifiers and the answer names one

A removal form asks for name, email, phone, address line 1, address line 2, city,
state and zip. It then answers:

> *"We have no record of <email address> in our service."*

Six of the eight fields do not appear in the answer. Two readings, and no way to
distinguish them from outside:

- the lookup really is keyed on email alone, and everything else was collected for
  a purpose other than the search; or
- the lookup used everything, and only the *message* is narrow.

Either way the negative covers less than it looks like it covers, and the more
identifiers a form collects, the more confident its negative sounds.

**The tell is arithmetic**: count the fields the form asked for, then count the ones
the answer mentions. When those numbers differ, the answer is scoped to the smaller
set until somebody says otherwise.

**It gets worse when the identifier is a poor key for that broker.** A directory of
government and corporate leadership, searched by a personal webmail address,
returns no match almost by construction -- the record, if it exists, is filed under
a work address and an employer. A negative is only as strong as the identifier it
was run against, so ask what this particular broker would file you under before
believing it.

## 24. Setting a type-ahead's value is not choosing from it

OneTrust privacy forms render the state field as a **type-ahead combobox**, not a
`<select>`. Writing a value into it programmatically -- the thing that works
perfectly on every ordinary text input -- puts the right text on screen and leaves
the widget's internal selection unset.

The failure is not a blank field, which would be caught. On submit the widget
**resolves to a different entry entirely**. Typing "Pennsylvania" into Arity's form
this way produced **"Arkansas"** after submission. An earlier form produced
"Colorado" from the same input. The substituted value is not adjacent
alphabetically, not a prefix match, and not predictable -- it is whatever the
component falls back to.

Read that again, because the consequence is worse than a failed submission: it
files a **false residency claim**, on a form whose whole purpose is to establish
which state's privacy law applies, under a declaration you are signing. And the
screenshot taken a moment earlier shows the correct state, so it looks verified.

**The rule: for a type-ahead, click the option out of the dropdown.** Type one or
two characters to filter, screenshot, click the row, then screenshot again and read
the field. Never `form_input` it, and never trust the value you see before submit.

Note the diagnosis matters as much as the fix. The first time this happened it
looked like "Pennsylvania is not in their list", which would have been a finding
about the broker -- PA has no comprehensive privacy law, so it is entirely plausible
a form would omit it. It was not that. Typing a single "P" showed Pennsylvania
present alongside Mississippi and New Hampshire. **A tool failure had been about to
be recorded as a fact about the world.**

## 25. The route they name has nothing on it

A broker refuses email and names a URL instead. The URL loads, looks official, and
carries a heading like "Data Rights and Privacy" -- and contains no form, no request
types and no submit control. In one case the footer link literally labelled
**"Opt-Out Form"** pointed at that same empty page.

This is the most complete dead end in the collection, because both halves look like
progress. The refusal is polite and specific. The page exists and is on-topic. Only
by reading the page for **interactive elements** rather than for text does it become
clear there is nothing to do there.

**Check what a page can do, not what it says.** An accessibility-tree read that
returns only an Exit button and an outbound marketing link is the finding.

**The usual cause is jurisdiction configuration, not breakage.** Consent-platform
privacy centres commonly render rights options only for visitors whose state matches
a configured regulation and fall back to informational prose otherwise. So the page
works perfectly when the company tests it, and shows nothing to a consumer in a
state with no comprehensive statute -- while the refusal email sends everyone there
regardless.

That distinction changes how to report it. "Your form is broken" gets answered with
a screenshot proving it is not. "Your page renders no form for a visitor outside a
covered jurisdiction, and your email directs those visitors there anyway" cannot be.

## 26. The confirmation that is a reply, not a click

Nearly every broker confirms an opt-out by **clicking a link**. At least one requires
you to **reply** to the acknowledgement email instead, and says so plainly:

> *"Respond to the acknowledgement email to authorize removal of your listing. If
> you do not respond to the email, your listing will NOT be removed."*

A reply is much easier to leave undone than a click. A link is one action in the
mailbox you are already looking at; a reply means composing a message. Worse,
anyone habituated to the click pattern will open the acknowledgement, scan for a
link, find none, and close it -- having done the exact thing that leaves the request
void.

**Read the acknowledgement for the verb.** "Click", "confirm", "respond" and "reply"
are not interchangeable, and the one broker in twenty who wants a reply will not
send a link for you to find.

## 27. The error message that blames the wrong thing

A stage-two opt-out link, opened nine minutes after it was issued, returned:

> *"Opt-Out Request Expired — The data in the request seems to have some errors,
> visit the Opt Out Form to start the process again."*

It had not expired. The link carries two query parameters -- a base64 `key` and a
separate `ticketid` -- and only the `key` had been used. Adding the `ticketid` back
loaded the form immediately.

**Two ways this wastes a request.** The message names the wrong cause, so the
obvious response is to go back to step one and burn another round trip. And it says
"expired", which is plausible on a flow that genuinely does expire in 24 hours --
the true explanation is available and wrong.

**The cause was upstream, in the email.** The plaintext rendering of the message had
mangled the separator: `&amp;ticketid` with the `=` replaced by a replacement
character. Anyone reading the plaintext part, or any tool extracting the URL from
it, silently loses the second parameter.

**Take the link from the HTML part, not the plaintext part.** And when a
freshly-issued link claims to be expired, check the URL against the one in the email
character by character before accepting the diagnosis -- the site is guessing at why
its own validation failed, and it guessed the most reassuring reason.

## 28. Automation attachment can make a bot check unpassable

One broker's opt-out page entered an endless loop -- Cloudflare challenge, page,
challenge, page -- that only occurred while a browser-automation tool was attached
to the tab. The challenge cannot be satisfied because the thing being detected is
the debugger connection, not the visitor.

This is worth separating from the ordinary bot gate. A normal challenge is a
hand-off: stage the form, a person clears it, work continues. This one **cannot be
handed off in the same tab**, because the loop resumes the moment the page reloads
under automation. Detaching -- closing the tab entirely -- is what stops it.

**When a challenge loops rather than blocks, suspect the tool before the site.**
Then look for the route that does not involve the browser at all. In this case the
broker's own support email had already offered one: *"If you are unable to remove
your listing from [the opt-out URL] please call us... and we will be happy to assist
you in locating and removing your listing."* The fallback was in hand before the
loop started.

## 29. The dead link that is dead in every copy of the message

A broker's reply carried two links to its rights portal. Both were unusable: the
`?sysparm_id=` separator had been replaced by a stray character and at least one
further character eaten with it, leaving a 30-character identifier where the platform
uses 32.

The important detail is that the corruption was present in **both the plain-text and
the HTML parts** of the message. That rules out the usual explanation -- see §27,
where taking the link from the HTML part fixed it -- and points upstream, to the
sender's own template or mail pipeline.

**Which makes it a fault worth reporting rather than a puzzle worth solving.** If the
corruption is in their outbound mail, every consumer who receives that reply gets a
dead link, and not one of them will be able to explain why. They will click, get
nothing, and give up. From the company's side that looks like a queue of people who
did not follow through, which is exactly the wrong lesson.

**Do not try to reconstruct the identifier.** Guessing a 32-character sys_id from a
30-character fragment is not going to work, and a wrong guess either 404s or -- worse
-- lands on somebody else's request.

**Do load the bare form URL**, because what it does is diagnostic. Here it reached the
portal, rendered the broker's branding, and then displayed an **empty red error banner
with no text**: enough to prove the endpoint is live and the parameter is the only
thing missing, which is what makes the report specific rather than "your link does not
work".

## 30. Our own checker asked the wrong question, again

`verify_emails.py` decided whether a broker was reachable by looking for an **A
record** on the apex or `www`. It found none for one domain and reported
**UNREACHABLE** -- the verdict that writes a broker off.

The domain published a **Microsoft 365 MX record** and was registered until 2027. Its
mail worked. What had actually happened was that the `www` CNAME pointed at a CDN
distribution that no longer resolved, and the apex had never carried a web host at
all.

**The script verifies email addresses. For that purpose an MX record is the relevant
signal and an A record is a proxy at best.** Asking "does it have a website?" to
decide "can I email them?" conflates two things that come apart routinely: a company
with no website on the domain it receives mail on is ordinary, not suspicious.

This is the **second** time this check has been wrong in the same direction. The first
was CDN-fronted hosts refusing the connection, fixed by separating BLOCKED from
UNREACHABLE. That fix covered *"the host did not answer"* and left uncovered *"there
is no host to answer"* -- a narrower repair than it looked.

The check now consults MX before condemning anything, and when the mail record cannot
be determined it returns **unknown rather than no**, resolving to BLOCKED. That
asymmetry is deliberate: a broker wrongly marked reachable costs one bounced email,
which is visible and recoverable. A broker wrongly marked unreachable is never
contacted again, and nothing ever surfaces the mistake.

**A correction to this entry, made ninety minutes after writing it.** The fix above
consults MX before condemning a domain, and that is right — but MX is **necessary, not
sufficient**. `matchandappend.com` publishes a healthy Zoho MX and rejects both
`privacy@` and `info@` with a hard 550: the exchanger answers and refuses every
recipient, because the records are configured and no mailboxes are provisioned.

So the corrected rule is the one this project already learned once, from a different
direction: **neither DNS nor MX tells you an address works. Only a delivered message
does, and only a bounce naming the address tells you one does not.** MX is a reason not
to condemn a domain prematurely; it is not evidence anybody is there.

**Generalising: when a tool of ours condemns a broker, verify the condemnation by
hand before acting on it.** Every verdict that closes off future work deserves the
scepticism we apply to a broker's own negatives -- ours are not better evidence
merely because we wrote them.

## 31. Verifying a removal against your own browser cache

Two brokers volunteered the same warning on their confirmation page, and it is the
clearest statement anyone has given of how a removal check goes wrong:

> *"Please make sure you clear your browser cache before attempting to confirm
> removal, or your device may pull up an old, stored version of our website. Also
> make sure you initiate a new search. Please do not attempt to verify removal by
> clicking on a saved link."*

Three distinct traps in one paragraph:

- **A cached page** shows the listing after it is gone. Read as "the removal failed",
  or worse, as a REAPPEARED, which is the finding we treat as escalation-worthy.
- **A saved link** returns the old record URL directly, bypassing the search index
  that was actually updated.
- **A repeated search** may be served from the site's own result cache rather than
  re-run.

**So a verification is only worth something if it is a fresh search, from a clean
session, on the live site.** Anything else can report either direction wrongly.

**And the inverse trap is worse**, because nobody warns about it: a cached *empty*
result, or a search-engine result that has not yet re-crawled, reads as a successful
removal when the record is still there. Kids Live Safe flagged the search-engine lag
explicitly -- *"several days to several weeks"* -- which is why the rule is to verify
against the broker's own site and never against a search engine.

**Practical consequence for `verify_removals.py`:** the re-check interval exists to
let the removal happen, but it must also outlast the caches. Three days is what these
brokers quote for the removal itself; the seven-day re-check is the right order of
magnitude, and a listing still present at seven days is meaningful in a way that one
present at one day is not.

## 32. Your own identifier list is the thing most likely to be incomplete

Every letter in this project asserts a set of identifiers, and every negative it
receives is bounded by that set. A broker that searches diligently on what it was
given, and finds nothing, produces a `not_found` that is only as wide as the list.

**The list was materially short.** A single broker profile the subject happened to
find carried **six addresses, three telephone numbers and four email addresses** that
were not in it — including a street address last reported in 1999, an out-of-state
address, and three email addresses on providers that no longer exist as consumer
services. Nobody had withheld them; they had simply been forgotten, which is the
ordinary case. Broker files reach further back than personal recall does, and that is
precisely what they are for.

**So a broker's own listing is a SOURCE, not only a target.** The profile tells you
what *other* brokers will have keyed you under — and those are the keys most likely to
survive a removal, because they are the ones nobody thinks to name.

Two consequences worth acting on:

- **Every negative already received is provisional.** It was answered against the
  short list. That does not make it wrong, but it means "no record found" should be
  re-tested against the enlarged set rather than treated as closed.
- **Feed found profiles back into the identifier set before the next batch.** The cost
  is a few minutes; the benefit applies to every letter sent afterwards, and it
  compounds — each new profile can surface identifiers that unlock the next.

There is a real tension here, and it should be named: sending more identifiers to more
companies is itself a disclosure. The justification is that these are identifiers the
industry demonstrably already holds — they were read off a broker's own page — so
naming them buys a wider search without revealing anything the recipient could not
already buy.

## 33. The privacy address that is a closed mailing list

A request to a published `privacy@` address bounced with this, from the broker's own
domain administrators:

> *"the group you tried to contact (privacy) may not exist, or you may not have
> permission to post messages to the group... This group may not be open to posting."*

The address is not dead. It is a **Google Group configured to accept mail only from
inside the organisation** — published for consumers, and refusing the only people it
exists to serve.

**This is worse than a 550 in two ways.** The bounce is ambiguous by design: it offers
four possible causes, three of which blame the sender ("you might have spelled the group
name incorrectly", "you may need to join the group"). Someone acting in good faith reads
that as their own error and retypes it. And because the failure is a *permission* rather
than a *missing recipient*, it will not appear on any list of dead addresses — the group
resolves perfectly well.

**Report it explicitly, because the company almost certainly does not know.** A closed
group is a default, not a decision: somebody created an internal alias and never
switched on external posting. Saying so in one paragraph is more likely to fix it than
any amount of escalation.

## 34. The carve-out that hides inside an offer

A broker replied with two working opt-out routes and one refusal:

> *"At this time, we are unable to remove data from the unclaimed money feature."*

Followed by detailed, genuinely helpful instructions for removing from Property Search
and from the resident search.

**The shape is the risk.** Two thirds of the reply is cooperative, specific and
actionable, and the refusal is a single clause near the top. Work through the two flows,
receive two confirmations, and the natural conclusion is that the removal is done — while
the product that was refused carries on unchanged.

**So separate the offer from the scope every time.** Count the surfaces the company has,
count the ones the reply covers, and name the difference back to them.

And ask **which kind of "unable"** it is. "We cannot" spans a technical limitation — a
live external lookup with nowhere to store a suppression — and a policy position that
the data is public record. Those need different follow-ups: the first invites asking for
**display-level suppression** even where the source cannot change; the second is a
position to record and stop pressing. A single word covers both, and only the company
knows which it meant.

## 35. A null MX is a refusal, and a resolving domain hides it

`verify_emails.py` was taught in §30 to consult MX records, because a domain with
no A record can still publish a perfectly healthy mail exchanger. Today the same
check ran into the opposite shape and would have missed it.

The registry carried `contact@nprofile.com` for a broker whose site is
`npiprofile.com`. Two separate problems, one address:

**The domain was wrong by one character.** `nprofile` is `npiprofile` minus the
`i`. It is not a typo anybody notices in a list of six hundred contacts, and it
does not look like a guess — it looks like a real address at a plausible domain.
The right domain, `npiprofile.com`, publishes healthy Google MX records; the wrong
one resolves too. Nothing about either fact distinguishes them.

**The wrong domain publishes a null MX.** `dig +short MX nprofile.com` returns:

    0 .

A single dot as the exchange is RFC 7505: *this domain accepts no mail.* It is
not a misconfiguration and not an outage. It is an explicit, deliberate
declaration, and it is the strongest negative available short of a bounce — far
stronger than "no MX at all", which is merely an absence.

The trap is that every cheap check passes. The domain resolves. It has an MX
record — one row, returned by `dig`, non-empty. A checker that asks *"are there
any MX records?"* and treats a non-empty answer as healthy will call this address
fine, because the code is asking whether the list is empty rather than what is in
it.

> **A null MX is a positive statement of refusal that a truthiness test reads as
> a positive statement of health.** Check for the value `.`, not for a non-empty
> list.

And the third-order lesson, which is the one that keeps recurring: §30 concluded
that MX is necessary but not sufficient. This is the other half — MX can also be
*present and yet a refusal*. Neither DNS nor MX tells you an address works. Only
a delivered message does.

## 36. Two unrelated vendors froze identically, so it was neither of them

A OneTrust webform stopped responding to every read the moment a key was pressed.
Screenshots timed out, the accessibility tree never settled, `document_idle` never
arrived. The obvious reading was a heavy tenant running a long-poll or a
never-settling script, and the write-up was half-drafted: *the form is
unverifiable under automation, hand it off.*

Then the same thing happened, in the same tab, on a completely different vendor's
portal — a different company, a different framework, a different domain. A third
navigation to an ordinary page could not screenshot either. At that point the
common factor was not the sites.

**The tab was wedged.** Closing it and opening a fresh one fixed everything
immediately: the same OneTrust form filled, read back, and verified without a
single timeout.

Two things worth keeping:

- **When two unrelated vendors fail in exactly the same way, stop diagnosing the
  vendors.** Identical symptoms across independent systems are evidence about the
  thing they share, which is the harness. The instinct to explain each site's
  behaviour is what wastes the time.
- **The cost of being wrong here is asymmetric and quiet.** The half-written
  conclusion would have entered the playbook as a fact about the broker — *"their
  form cannot be automated"* — and would have sent every future pass straight to a
  human handoff for a form that works fine. Same shape as the TruePeopleSearch
  `/removal` error that cost three days: a transient local failure recorded as a
  permanent property of somebody else's site.

Closing the tab costs one call. Try it before writing anything down.

## 37. The portal that offers fewer rights than the letter asked for

A broker's auto-reply pointed at a OneTrust webform. The form worked, was
straightforward, and asked for a sensible amount of information. Under *"Select
the Rights You Want to Exercise"* it offered exactly one option:

> *Opt-Out: Do Not Sell/ Share Request*

There was no deletion option anywhere on it.

The letter had asked for deletion, opt-out, downstream direction and suppression.
The portal accepts one of those four. A requester who does the sensible thing —
follows the auto-reply, uses the official route, abandons the email thread as
superseded — has **downgraded their own request from *delete* to *do not sell*,
and has not been told that is what happened.** The confirmation they get back will
be perfectly genuine.

This is not the same as a broker refusing deletion. Nobody refused anything. The
request simply cannot be made through the channel they direct you to, and the
channel does not say so.

> **Read the rights menu before treating a portal as the better route.** A form
> is not a superset of a letter. Where it offers less, send both and say in the
> letter that the form is a supplement, not a replacement.

Related: §34, the carve-out that hides inside an offer. Same mechanism — the
narrowing is in the shape of what is offered rather than in anything anyone says.

## 38. The add-a-row modal, and how to know a row actually landed

A self-service opt-out took names, addresses, phone numbers and email addresses
as repeatable rows: click **+ ADD**, fill a small modal, click **Add**, and the
value appears in a table. Forty items went in this way. Several did not.

Nothing announced the failures. The click tool reported success on every Add. The
modal simply stayed open, and the next **+ ADD** click — landing on a modal that
was already open — did nothing, so the next value was typed *over* the one that
had not yet committed. Two items were lost this way before the pattern was
visible, and one more later.

**Two distinct causes, both silent:**

**A required field lost its default.** The Address modal's State selector was
pre-filled on first use and **blank on every subsequent use**. A blank required
field made Add do nothing at all — no error text, no red outline, no shake, no
console message. The modal just sat there looking ready. Set every required
field explicitly on every iteration; never rely on a default you saw once.

**Speed.** Batched click-fill-Add sequences with no pauses failed almost every
time. The modal needs a beat to close and to reopen. Roughly two seconds after
opening and three after Add made it reliable.

### The commit detector

This is the part worth carrying to every other add-a-row form:

> After clicking Add, re-open the modal and write the next value. If the tool
> reports the field's **previous content as empty**, the modal was freshly
> opened — which means the last Add committed. If it reports the **previous
> item's text**, the modal never closed: the last Add failed silently, and you
> are in the act of overwriting the lost value.

`form_input` returns `(previous: "...")` on every call, and that string is a free,
per-item receipt. It caught `[ADDRESS] St` going missing in a batch of five
that otherwise looked perfect, and it distinguished the two names that committed
from the two that did not in an earlier batch of four.

Belt and braces: extract the page text every few rows and read the committed
table. It costs one call and it is the only ground truth. **Never submit a
multi-row form without reading back the rows.**

The general shape, which is §22 and §23 again in a new costume: *a tool reporting
that it clicked something is not evidence that the something happened.*

## 39. The address named for the thing it refuses

Two in one night, at unrelated companies:

- `ccpa@paramountdirectmarketing.com` — published for CCPA requests — bounced
  **Recipient Unknown**. It does not exist.
- `CCPARequests@pbinfo.com` — published for CCPA requests — auto-replies:
  *"Please note that this email address cannot accept consumer privacy rights
  requests."*

Both addresses are named after the exact function they cannot perform. Neither
failure is visible from the published page, and one of them is not visible from
the *bounce* either: an autoresponder returns a 250, so delivery succeeded, the
tracker records a sent letter, and the request is nonetheless nowhere.

> **An address's local part is a claim about what it does, not evidence.** The
> only proof is a substantive reply. `privacy@`, `ccpa@`, `dpo@` and
> `CCPARequests@` are the addresses most likely to be published without being
> wired to anything, precisely because they exist to be published.

This is the third distinct way a contact can be dead while looking healthy,
after §35 (null MX) and §30 (no MX at all). The taxonomy so far:

| Symptom | Detectable by | Verdict |
|---|---|---|
| No MX record | `dig MX` | Undeliverable |
| Null MX (`0 .`) | reading the MX *value* | Refused by policy |
| MX healthy, mailbox absent | hard bounce only | Recipient unknown |
| Delivers, autoresponder refuses | reading the auto-reply | **Accepted and discarded** |
| Delivers, template loop | reading the reply's *From* | Never reaches a human (§31) |

Only the last two look like success in a tracker.

## 40. Read the postmaster domain on every bounce

The Paramount bounce was more useful than the letter would have been. The
non-delivery report came from **`postmaster@paramountlists.com`** — a domain that
appears nowhere on `paramountdirectmarketing.com`, and which is the Office 365
tenant hosting their mail.

> **A non-delivery report names the sending infrastructure, and infrastructure is
> owned.** The tenant is on the envelope even when the website says nothing about
> who owns the brand.

This belongs in `_BROKER_FAMILIES.md`'s ranked signal list, roughly alongside "a
privacy address on another brand's domain" — it is the same evidence arriving
from the opposite direction, and it costs nothing because the bounce is already
in the inbox.

The habit to build: **when a letter bounces, read the whole report, not just the
status code.** The error tells you the request failed. The `From` and any
`Reporting-MTA` header tell you who they are.

## 41. The catch-all 200, and the opt-out sentence that stops

Probing a site for a removal page produced nine hits in a row:

    200  /optout.php        200  /opt-out.php      200  /optout
    200  /opt-out           200  /remove.php       200  /removal.php
    200  /do-not-sell.php   200  /contact.php      200  /ccpa.php

Every one of them was the homepage. The site serves a **catch-all 200** — any
path renders the index page rather than a 404. A probe loop that keys on status
code reports nine opt-out routes where there are none, and each one looks like a
find.

> **Compare titles or content, never status codes, when probing for a page you
> have not seen.** One extra field in the loop — `grep -oiE '<title>[^<]*'` —
> turns nine false positives into an obvious pattern.

### And the thing the probe was looking for does not exist either

The same site's privacy policy says, in full:

> *"phonenumberinfo.us also provides a quick and easy process to allow
> individuals to remove their information from our People Search results, whether
> or not they are a user of the Site. If you would like to opt out of our People
> Search results."*

The sentence ends there. No link, no address, no next step — the paragraph whose
entire job is to carry the removal route is a dangling conditional, the residue
of a template copied without the link pasted in.

Meanwhile the domain publishes **no MX record**, so the one address it does
publish — obfuscated behind Cloudflare's `data-cfemail` on two pages — cannot
receive mail either.

> **A promised process is not a process.** Directories of brokers routinely
> record "has an opt-out" from exactly this kind of sentence. The claim and the
> mechanism are separate things and only one of them can be tested. Test it.

### Decoding `data-cfemail` while you are there

Cloudflare's email obfuscation is a hex string XORed with its own first byte:

    b = bytes.fromhex(cfemail); key = b[0]
    addr = ''.join(chr(c ^ key) for c in b[1:])

Here it only confirmed a dead end, but scraping a page for `@` will never find an
address hidden this way — and on a site that *does* have working mail, this is the
difference between a contact and a `NO_EMAIL` verdict.

## 42. The apex and the www host are different records

Two agents checked the same broker minutes apart and reported different things.
One said the privacy page returned **503**; the other said the domain **failed to
resolve entirely**. Both were right.

    $ dig +short A matchandappend.com
    (nothing)

    $ dig +short A www.matchandappend.com
    34.106.169.43

The apex has no address record at all. The `www` host does. So a check against
`https://matchandappend.com/` gets a resolution failure, and a check against
`https://www.matchandappend.com/` reaches a server — which may then error, or
serve a page, or time out.

> **`example.com` and `www.example.com` are two independent DNS records.** Either
> can exist without the other. Checking one and reporting on "the domain" is a
> category error, and it produces exactly the disagreement above: two truthful
> observations that cannot both be about the same thing.

### Why this matters more than it sounds

The conclusion at stake was **"this broker has no website at all"** — which is
the kind of finding that ends an investigation. Recorded from an apex-only check,
it would have been wrong in a way nobody would revisit, because a documented dead
end does not get re-checked.

It is also the mirror of §35 and §30: a domain's DNS is not one fact. `A` on the
apex, `A` on `www`, `MX`, and the MX *value* are four separate questions, and a
broker can be alive on any subset of them.

### The check to run

    for h in example.com www.example.com; do
      echo "$h A: $(dig +short A $h | tr '\n' ' ')"
    done
    dig +short MX example.com

And when two sources disagree about whether something is reachable, **assume both
are honest and look for the asymmetry** — vantage point, host, protocol, or
timing — before deciding which one was wrong. Here neither was.

## 43. 5.7.1 is not 5.1.1, and the difference decides what to try next

Three addresses at one broker, all published on its own privacy policy, all
bounced:

    550 5.7.1 <info@rpmleader.com>: Recipient address rejected:
    User email address is marked as invalid.

Gmail's wrapper says "Address not found", which reads exactly like a missing
mailbox. It is not.

| Code | Means | What to do |
|---|---|---|
| `5.1.1` | **User unknown** — no such mailbox | Try another local part; `privacy@`, `legal@`, `dpo@` may exist |
| `5.7.1` | **Policy rejection** — the system knows the address and refuses it | Stop guessing local parts; the failure is not about which mailbox exists |
| `5.7.1` from a filtering gateway (Proofpoint, Mimecast, Barracuda) | Recipient not on the allowed-recipient list | The domain accepts mail only for addresses on a list the published ones are not on |

The practical difference is what you do next. On `5.1.1` it is worth trying two
or three other local parts. On `5.7.1` **every** address at that domain will fail
the same way, and probing is wasted effort — as it was here, where three
different published addresses produced three identical policy rejections.

> **Read the enhanced status code, not the mail client's summary.** "Address not
> found" is Gmail's paraphrase of at least two different failures that call for
> opposite responses.

The same message also carries the `Remote-MTA` line, which names the receiving
gateway — useful on its own (see §40 on reading the postmaster domain). Here it
was `mx1-us1.ppe-hosted.com`, i.e. Proofpoint Essentials, whose default posture
is exactly this: reject anything not on the customer's recipient list.

## 44. The "temporary" delay that is permanent

Gmail sent this about a letter to a broker:

> *"Delivery incomplete. There was a temporary problem delivering your message to
> privacy@example.com. Gmail will retry for 45 more hours."*

Everything about that is reassuring. It says *temporary*, it says *retry*, and it
implies the problem is at the far end and will pass. The tracker, meanwhile,
still says `submitted`.

One `dig` said otherwise:

    $ dig +short NS  keyopinionleaders.com     (nothing)
    $ dig +short SOA keyopinionleaders.com     (nothing)
    $ dig +short A   keyopinionleaders.com     (nothing)
    $ dig +short MX  keyopinionleaders.com     (nothing)

No nameservers, no SOA, no address, no mail exchanger — on the apex and on `www`
alike (§42). **The domain does not resolve at all.** The registration has lapsed
or been withdrawn, the retries cannot succeed, and the message will hard-bounce
in two days.

> **A soft bounce can mask a permanently dead domain.** Sending MTAs cannot
> distinguish "the far end is briefly down" from "there is no far end", so both
> produce a delay notice and a 48-hour retry window. For those two days a request
> that has nowhere to go looks exactly like one in flight.

### What to do

**Treat every delay notice as a prompt to check DNS, not as news that can wait.**
The check is one command and it is decisive:

    dig +short NS example.com

**No NS is the strongest possible negative.** It outranks everything in the
taxonomy at §39, because a domain without nameservers cannot have an MX, a null
MX, a mailbox, or an autoresponder — there is no zone at all. Compare:

| Symptom | Verdict |
|---|---|
| Delay notice, NS present, MX present | Genuinely transient — wait |
| Delay notice, **no NS / no SOA** | Domain gone. Downgrade now, do not wait |

**Downgrade the status immediately rather than waiting for the bounce.** Waiting
buys nothing: the outcome is already determined, and two days of a false
`submitted` is two days in which the entry looks handled and nobody re-checks it.

---

## §45 The registered contact the registrant has quietly retired

State data-broker registries exist so that a consumer can find a company they
have never heard of and write to it. The address in the entry is therefore the
only route that is both discoverable and authoritative.

A registered broker answered a letter to its registered address like this:

> "BDO has previously registered as a data broker under certain state laws using
> the email address privacy@bdo.com. **Please note that this email address is no
> longer used for that purpose.**"

The mailbox is not dead. It resolves, it accepts mail, a human reads it. Nothing
bounces. The route failed anyway — it just failed politely, and only for the
people who did not get forwarded.

> **A stale registered contact is invisible in a way a dead one is not.** A bounce
> is a signal you can act on. A courteous internal forward is a signal only if
> somebody chooses to send it, and you have no way of knowing whether they did.

**What to do.** Take the working address they gave you, use it, and *tell them the
registry entry is wrong* — separately from your request and without making it a
condition of anything. You are in a position to see the failure; the next consumer
using the same registry entry is not.

**What this means for the tracker.** A `submitted` against a registered address is
weaker evidence than it looks. It proves the letter was accepted, not that it
reached the function. Where a reply names a different address, record *both*, and
treat the new one as authoritative for follow-ups.

---

## §46 The reply that arrives from an address which cannot receive a reply

A broker answered a privacy request from `no-reply@<their domain>`. Replying
produced a hard "Address not found". No `Reply-To:` header, and no line in the
body saying where to write instead.

> **A `no-reply` From: on privacy correspondence is a one-way valve.** The
> consumer does the obvious thing — hits reply — and gets a bounce. From their
> side that is indistinguishable from a company that has refused to continue, and
> a fair number will stop there.

**The fix is free, and it is the habit that matters more than the instance.**

> **Reply to the address you wrote to, not to the `From:` of the answer.** The
> outbound template is broken; the inbound route you already proved is not.

More generally: when a broker answers from a *different* address than the one you
used, treat the new address as **additional**, never as a replacement. Two
candidate routes beat one, and the one with a delivery receipt behind it is the
one to fall back to when the new one fails.

This is the mirror image of §39 (the address named for the thing it refuses) and
§40 (read the postmaster domain on every bounce): in all three, the address a
message *appears* to come from is not the address that works.

---

## §47 Grey is not evidence — `.value` versus `.placeholder` is

The standard trap is a field that renders grey text and is actually empty, because
grey means placeholder. So the standard reflex is: grey → empty → retype it.

One opt-out form inverts the convention. The fields pre-filled from a verified
emailed link render **grey**; everything typed afterwards renders **black**. The
colour marks *provenance*, not emptiness. Every grey field held a real value and
an **empty** `placeholder`.

Checking costs one line, and it settles the question outright:

    Array.from(document.querySelectorAll('form input'))
         .map(i => ({n: i.name, v: i.value, ph: i.placeholder}))

> **Do not infer field state from colour.** Retyping a field that was already
> correct is harmless. Concluding "this form lost my data", abandoning a
> single-use link with a 24-hour expiry, and starting the whole route again is
> not.

The general rule this belongs to: **the rendered page and the DOM are two
different sources, and where they disagree the DOM is the one that gets
submitted.** The same principle recovers addresses split across `mailto:` tags,
reversed in CSS, or emitted from a `data-cfemail` attribute (§41).

### A related defect in the same form

Its inputs collide on `name`: three separate boxes were `name="firstName"` (first,
middle *and* last) and two were `name="address"` (street *and* date of birth). The
site's own submission works, presumably reading nodes positionally — but the form
cannot be reconstructed from its field names, and anything that serialises by name
loses data with no error.

---

## §48 A machine-read email can corrupt the link it is carrying

A broker mailed a single-use, personalised, 24-hour opt-out URL. Retrieved through
an API, the ticket parameter came back as `ticketid` + U+FFFD + a partial number.

It was not the sender's fault. The same corruption appears in the message's own
`<head>`: `content="width<?>vice-width"` for `width=device-width`, and
`content="IE<?>ge"` for `IE=edge`. The transport was eating `=` plus the two bytes
after it, everywhere in the message.

> **Calibrate against a string you can predict before trusting one you cannot.** A
> boilerplate meta tag is a free test: if `width=device-width` is mangled, every
> other `=` in that message is suspect — including the one carrying your ticket,
> your token, or your request ID.

**Practical recovery, in order:** try the URL with the damaged parameter dropped
(it worked here — the form loaded and accepted input); if that fails, open the
message in a normal client; if that fails, ask for a fresh link and start the
clock again.

And note the second, unrelated defect in the same URL: `mn=undefined` — not empty,
the literal seven-character string, leaked out of the site's own JavaScript into
the query string and pre-filled into the Middle Name box, where it would have been
submitted as a middle name if nobody looked.

---

## §49 The option grid that looks multi-select and behaves single-select

A rights portal presented seven request types as a grid of rounded buttons:
Access, Delete, Do Not Share or Sell, Correct, Limit Use of Sensitive Information,
Opt-Out of Targeted Advertising, Opt-Out of Profiling.

Buttons, not checkboxes and not radio pips. So the natural move — pick Delete, then
add the opt-outs to be thorough — reads as accumulating selections.

It is a radio group. Each click **replaced** the last. Four clicks later the form
was set to the narrowest right on the grid, and nothing on screen said so: the
previously-chosen button simply stopped being highlighted, which looks identical to
never having chosen it.

> **Buttons that look like checkboxes and act like radios are common in these
> portals, and the interface will not correct the belief that you selected
> everything you wanted.**

The DOM is unambiguous where the styling is not:

    Array.from(document.querySelectorAll('[role="option"]'))
         .map(b => ({t: b.textContent.trim(), sel: b.getAttribute('aria-selected')}))

Exactly one `true` in a group means radio. Check it **before** submitting, because
after submission the only artifact is a request ID, and the request ID does not say
which right it carries.

This is the same family as §47 (grey is not evidence): in both, the rendered page
and the submitted state are different sources, and only one of them is real.

**A note on why it matters more here than it looks.** These grids sit on deletion
forms. The failure is not cosmetic — it is the difference between a deletion and a
do-not-sell, and the confirmation email will cheerfully confirm whichever one
actually went.

---

## §50 The one-time code that expires faster than the handoff

A portal comment could only be read by signing in. Signing in required passing an
image CAPTCHA, which mails a one-time access code. Fine — stage the CAPTCHA, hand
off one human action.

Except the code said:

> "For security purposes, this code will expire in **15 minutes**."

The human cleared the CAPTCHA. The code arrived. By the time anything looked at the
mailbox again the code was thirty minutes dead, and the portal was no closer to
being open than before.

> **A handoff can only carry a step that is atomic.** If the human action produces
> a short-lived secret that a *second* step must consume, the two are one action,
> and splitting them across an automation boundary guarantees the timer wins.

**What to do instead.** Write the queue entry as a single sitting with the sequence
spelled out and the expiry stated in the first line — enter email, solve CAPTCHA,
Send, go to inbox, click "Already have an access code?", paste. And say plainly
that the gap cannot be bridged, because a browser tab does not survive between
passes and a fresh code will be needed otherwise.

The general shape, worth checking for whenever a route is queued for a human:

> **Ask what the human action *produces*, not just what it costs.** A CAPTCHA that
> unlocks a page is one action. A CAPTCHA that mints a fifteen-minute token is two,
> and the second one has a clock on it.

---

## §51 Your mail client rewrites the URLs in your own letters

A broker's reply contained a line that looked like ordinary friction:

> "I was unsuccessful in accessing the information from these links."

The links in question were two bare site names typed into the letter. What arrived
at the far end was neither:

    https://www.google.com/url?q=http://usatrace.com&source=gmail&ust=<mangled>&sa=E

The webmail client had silently rewritten every plain URL in the outgoing message
into its own click-tracking redirect, and a parameter in the wrapper did not
survive the round trip — so the recipient got an address that neither resolved nor
obviously corresponded to the site being discussed.

> **The letter you compose is not the letter that arrives.** Bare URLs are
> linkified and wrapped on send. The recipient sees the wrapper, not what you
> typed, and a broken wrapper reads as a malformed or evasive request rather than
> as a client-side artifact.

This matters more than it sounds, because URLs in these letters are load-bearing:
profile links a broker asks for, sibling-site names in a family request, a
registry entry cited as evidence. A support agent who cannot open the link
reasonably concludes there is nothing there.

**What to do.**

- **~~Do not put a bare URL in an outbound letter when the plain domain name will
  do.~~ THIS MITIGATION DOES NOT WORK — see the correction below.**
- **Where a real link is unavoidable** — a profile URL the broker asked for —
  say in the same sentence what it points at, so a mangled wrapper is still
  actionable: *"the results page for <name> in <city>, at <domain>/…"*.
- **Read your own sent copy**, not your draft, when a reply says a link failed.
  The evidence is in the sent message, and it will not match what you wrote.

**And when it has already happened, say so.** The broker above had spent real
effort on links that were never going to work. A short "that was my mail client,
not you, and here is what I actually meant" costs nothing, closes a false trail,
and is the difference between a cooperative correspondent and one who has quietly
written you off as a time-waster.

### Correction (2026-08-19): a bare domain name gets rewritten too

The advice above was tested and it failed. A later letter deliberately avoided
URLs and wrote the two sites as **plain domain names in running prose** —
`privaterecords.net` and `privatereports.com`, no scheme, no path, no anchor.

The broker's quoted copy of that letter shows both rewritten into
`google.com/url?q=…&source=gmail&ust=…` redirects anyway.

> **The client linkifies anything that *looks* like a hostname, then wraps the
> link it just created.** Removing the scheme does not help, because the
> linkifier is matching on the dotted label, not on `https://`.

So the same message that apologised for mangled links contained freshly mangled
links, in the sentence doing the apologising.

**Mitigations that actually survive**, in rough order of preference:

- **Break the dot.** `privaterecords [dot] net` is not a hostname to a linkifier
  and is unambiguous to a human. Ugly, and worth it.
- **Insert a zero-width or ordinary space** before the TLD — but check the sent
  copy, because some clients strip it and re-linkify.
- **Describe rather than name.** "the sibling site whose name is yours with
  *reports* in place of *records*" carries the question with no hostname at all.
- **For opaque tokens** — a request ID, a ServiceNow `sysparm_id`, an
  order number — there is no dot, so plain text is genuinely safe. Ask the broker
  to send those *unlinked*, and send yours the same way.

**And the general rule this belongs to:**

> **Verify a workaround against the sent copy before recommending it.** The draft
> is not the artifact. This entry confidently prescribed a fix for four days
> before anyone checked whether it worked, and it did not.

---

## §52 "We have no record of you" from a business you were never a customer of

A property marketplace answered a deletion request:

> "We attempted to process your Request to Delete. However, we do not have a record
> of you in our system. **If you previously interacted with us using a different
> email address**, please [tell us]."

That closing clause is the whole thing. It reveals what was searched: **interactions
keyed on email address**. A customer-account lookup.

For a people-search site, "do you have a record of me" and "have I interacted with
you" are the same question, so the answer is complete. For a marketplace,
aggregator, or any business that compiles data about non-customers, they are
different questions — and the compiled data is precisely the part a consumer
request is about.

> **Read a null result for the key it was searched on.** "No record of you" scoped
> to customer interactions says nothing about listing data, agent records,
> address-keyed records, or anything acquired from a third party about someone who
> never visited the site.

**The follow-up that resolves it** accepts the negative for what it covers and asks
the narrower question rather than re-asserting the original one:

> *Did you search only customer interactions, or also any listing, agent, or
> address-keyed records you hold about people who are not customers?*

That is answerable in one line, it does not accuse anyone of anything, and it
distinguishes a genuine `not_found` from a search that never looked in the right
place. Until it is answered, the negative is real but partial.

### The second axis: whose records were searched

The key is one way a negative can be narrow. **Role** is the other, and it shows
up wherever the recipient is an agency, a bureau, or any firm that handles data
on behalf of clients.

A fundraising and marketing agency answered:

> "After searching our records, we did not identify any information in our
> databases associated with your name and/or address."

Both halves are narrow, and independently so:

| clause | what it silently excludes |
|---|---|
| "your name and/or address" | records keyed to email or phone — usually *the* key in a fundraising or marketing file, where the postal address is often absent or stale |
| "our records ... our databases" | client lists the agency **processes** rather than owns |

The second is the harder one, because the sentence can be completely true and
still leave the subject's data sitting in the agency's systems under a client's
name. An agency's own controller records are frequently empty; its clients' donor
and supporter files are the reason it was on a broker list in the first place.

**Ask it as a fork with an acceptable exit**, so the answer costs nothing:

> Does your answer cover data held for clients as well as data you hold in your
> own right? If those are your clients' records rather than yours, just say so
> and tell me it's their request to action — I'll take that as the answer and go
> to them instead.

Offering "it's the client's, go to them" as a complete answer is what makes it
answerable. It is also genuinely useful: a named client is a new, correctly
addressed request, which is a better outcome than an argument about who
controls what.

**Also worth flagging without making it the argument:** this reply described the
request as an *access* request when it was a deletion and opt-out request. That
mislabel is harmless while the answer is "we hold nothing" and stops being
harmless the moment a recheck finds something, because it determines which
process gets run. Note it, do not lead with it.

#### Correction: the wording was boilerplate, and the search was already broad

The agency answered the follow-up in six minutes, from a named analyst:

> "the response is a standard email reply, so I can understand the confusion. To
> clarify, we did check our records **and** client records we hold for all of
> those email addresses and phone numbers, and did not find any matches on any of
> those data points. We also treat all request as deletion requests, so if we had
> found any of your data, it would be deleted."

Every inference drawn above about *what they searched* was wrong. They had
searched their own records and client records, across every email address and
phone number, before the first reply went out. The "name and/or address" phrasing
was a template. So was "access request" — they treat every request as a deletion
request regardless of what the template calls it.

**Keep the follow-up. Drop the conclusion.** The asking was right and cost six
minutes to resolve. What was wrong was treating the wording as evidence about the
search rather than as evidence about the *template*. Those are different claims,
and only the second one is supported by a boilerplate reply:

> A canned negative under-describes the search that was run. It tells you what
> the template says, not what the analyst did. Ask which — do not record "they
> searched only X" as a finding.

This matters because the register of the ask changes with it. "Did you also
search email and phone?" is a fair question to a template. "You only searched
name and address" is an accusation, and it would have been false here.

The mirror-image risk is real too, and §11 covers it: a broad-sounding reply is
equally weak evidence that a broad search happened. **In both directions, the
wording of a canned reply is evidence about the canned reply.** The only thing
that resolves it is a person answering a specific question, which is exactly what
happened here — and what makes the one-line, everything-is-an-acceptable-answer
follow-up worth sending every time.

Recorded as a genuine `not_found`.

---

## §53 A bot-gated route is a snapshot, not a property

An entry here carried a flat verdict: *"no working self-service route — every route
fails"*, with `/opt-out` recorded as **"Cloudflare challenge on page load — never
reaches the form"**. That was accurate when written, and it had been true across
repeated attempts.

Re-tested six weeks later, the same URL loaded with no interstitial at all,
rendered the form, and accepted input.

> **Cloudflare posture is configuration, not architecture.** Bot-fight mode,
> challenge thresholds and path rules get turned up during an attack and quietly
> turned down afterwards. A route that blocked every attempt one month can be wide
> open the next, and nothing announces the change.

The failure mode this creates is a slow one: a `failed` or `manual_required` entry
looks settled, so nobody re-tries it, so it stays settled. The record outlives the
condition that produced it.

**What to do.**

- **Re-test bot-gated routes on a schedule**, not only when something prompts you.
  They are the cheapest re-checks available — one page load answers it.
- **Keep the old finding as history rather than deleting it.** The failures were
  real, and if the route re-gates you want the previously-discovered alternative
  door (here, a rights form on a different path that was never gated) still written
  down.
- **Date the verdict in the file.** "Every route fails" with no date reads as a
  permanent property. "Every route failed as of <date>" reads as what it is.

The same caution applies in reverse: a route that works today can gate tomorrow, so
a staged form left half-finished may not be resumable at the same URL.

---

## §54 The removal form hosted on a platform that revoked it

A broker's removal page is well written. It explains the process, carries an FAQ
promising completion *"between 24 to 48 hours"*, and says:

> "To remove your info, please submit your request by filling out this form."

The form is a **Google Form**. Following it returns:

> "We're sorry. You can't access this item because it is in violation of our Terms
> of Service."

Not a broken link. Not an expired document. Google assessed the form and took it
down — and the broker's page is unchanged, still instructing people to use it.

> **A rights route hosted on someone else's platform can be revoked without the
> broker noticing or caring.** The page keeps its confident wording, the link keeps
> its shape, and the failure lives one click away where the operator never looks
> and the consumer assumes they did something wrong.

**Check the destination, not the page that points at it.** This is the same lesson
as a published-but-dead mailbox (§39), one layer out: the difference is that a
third party can break this one unilaterally.

Two things follow.

**Test the outbound link as a separate step.** A playbook entry recording "removal
form at `/remove-my-info`" is recording the page, not the route. Record the
destination and re-test *that*.

**And it is the one failure that can silently repair itself.** A 404 stays a 404
until someone fixes it; a platform suspension can be lifted, or the broker can
create a new form and update the link. So this class of `failed` deserves a
shorter re-check interval than most — it costs one page load.

---

## §55 The required field the site will not issue

A sibling of the above has a form that genuinely works. It is unusable anyway,
because one required field cannot be filled:

    URL (Please paste the URL you request to remove) *

The site's own people search accepts a name and then **does not navigate** on
submit. Guessed profile paths in the obvious shape return a 404 — into a page
monetised with competitor advertising.

So the only removal route demands an artifact the site itself refuses to produce.

> **Distinguish this from the ordinary "send us the profile link" deflection.**
> That one is satisfiable with effort: search, find, copy. This one is a locked
> door with no key issued — and the broker never has to refuse anything, because
> the request simply never arrives.

It is worth recording as `manual_required` rather than `failed`, because the
blocker is specific and might be cleared by a human who can work the search UI
interactively, or by finding the profile through an external search engine rather
than the site's own box.

**And say so in writing to the operator.** A support desk being told "your form
requires a URL and your search does not return one" is being handed a fault report
they can act on. It is also the sentence that makes a later escalation coherent:
the route was not refused, it was impossible.

---

## §56 Two identical replies in one thread means you are talking to a machine

A support address answered a consumer request with a template asking for five
specific fields. The reply supplied **every one of them** — name, aliases, date of
birth, current and prior addresses, current and prior phone numbers, a dozen email
addresses.

The same template came back, quoting the reply it was answering.

> **A support address that re-sends the same text in response to a message
> containing everything it asked for is not a queue with a backlog — it is an
> autoresponder.** Replying again only re-triggers it, and the thread can run
> forever without a human ever reading it.

**The test is cheap: two byte-identical messages in one thread.** One is a template
sent by a person who has not read closely. Two is a machine. Three of four sites in
one family did it within the hour.

**What to do at the second one:**

- **Stop replying.** Every further message is free ticket volume for them and
  nothing for you.
- **Change channel.** Web opt-out form, a privacy address published elsewhere on
  the site, a registry contact, a postal address.
- **Record it as the finding it is.** "support@ is an autoresponder loop" is a fact
  about the route, and it belongs in the file next to the address so nobody spends
  another hour on it.

A useful corollary: because the loop fires on *every* inbound message, an
autoresponder tells you nothing about whether the original request was received or
read. Do not treat it as an acknowledgement.

---

## §57 The search box that is an affiliate funnel

A removal form required a profile URL. The obvious way to obtain one is the site's
own people-search box. Submitting it appeared to do nothing — the page stayed
where it was, no results, no navigation.

It had not done nothing. It had opened **two third-party brokers in background
tabs**, each carrying the query in the URL:

    truthfinder.com/search/?…utm_campaign=<this site>…firstName=…&lastName=…
    intelius.com/phone/search/?…utm_campaign=<this site>…phone=…

The name went to one, the **telephone number** to the other, both tagged with the
referring site's affiliate campaign and sub-ID.

> **A consumer searching for their own profile — in order to satisfy the same
> site's removal form — instead hands their identifiers to two further brokers as
> paid traffic.** The removal route and the leak are the same click.

**What this changes about how to work these entries:**

- **Never use a people-search site's own search box to locate your profile for an
  opt-out.** Use an external search engine with a `site:` restriction; the query
  then never reaches the broker or its partners.
- **"The search did nothing" is a conclusion to distrust.** Check the tab list, not
  the page. A search that navigates *away from the domain* is an affiliate handoff,
  and the original page sitting unchanged behind the new tabs is exactly what a
  broken form would also look like.
- **Treat anything that appears in an outbound affiliate URL as disclosed** to that
  partner, and add the partner to the removal list if it is not there already.
- Close those tabs rather than interacting with them. Continuing the flow on the
  partner site is a second disclosure, and the partner has no idea the visit
  originated in a privacy request.

A darker reading is available and is not necessary: whether or not the funnel is
deliberate, the effect on the requester is identical, and that is what the file
should record.

---

## §58 The percent-encoded value that a form reads back verbatim

A two-step opt-out mailed a personalised link with the requester's address encoded
into the **path**:

    /opt-out/removal-identification/<uuid>/jane%40example.com?fn=…&mn=…&ln=…

The form parsed the path and pre-filled its Email box — **without decoding**. The
field arrived containing the literal string `jane%40example.com`.

> **A `%40` in an email field is a valid-looking value that is not an email
> address.** It survives a glance. It may survive the form's own validation, since
> `%` and `40` are legal characters in a local part. And the request is then filed
> against an address nobody owns — so the confirmation goes nowhere, and the
> requester's evidence that they ever filed is a page they saw once.

Same family as §47 (grey is not evidence) and §38 (the field that looks committed
and is not): **a pre-filled field is a claim, not a fact.** Read the value, do not
read the fact that the box is non-empty.

**Where to look for this generally:** any flow that puts user data in a URL and
reflects it back. Encoded `@` (`%40`), spaces (`%20` or `+`) in a street address,
and apostrophes (`%27`) in a surname are the common ones. A surname arriving as
`O%27Brien` fails to match a record filed under `O'Brien`, and the removal then
returns "no record found" for a reason that has nothing to do with the data.

---

## §59 The invisible CAPTCHA that fails by doing nothing

An opt-out search form took a name, a city and a state, accepted them, and on
submit did **nothing**. No results. No error. No validation warning. The page sat
exactly as it was.

The form posted to its own URL and carried one hidden field:

    <input type="hidden" name="captchaId" value="">

Empty. The submission was being rejected for want of a token that was never issued
— and the rejection was silent.

> **A visible CAPTCHA announces itself and can be handed to a human. An invisible
> one has no challenge to see and no error to read, so its failure is
> indistinguishable from a form that is simply broken.**

What makes this worse than an ordinary dead form is what the silence *means* on a
people-search site. That operator's own reply had said:

> "If you are unable to locate your listing then it means your information was
> never collected, or has already been removed."

So an empty result is a **meaningful negative** — and a silently-rejected search
produces exactly the same screen. A requester following the instructions in good
faith would record a clean bill of health that was never issued.

**The check, before concluding a search found nothing:**

    Array.from(document.querySelectorAll('input[type=hidden]'))
         .map(i => ({n: i.name, v: i.value}))

A hidden field named `captcha*`, `token`, `nonce`, `csrf` or similar sitting
**empty** where a value belongs means the page on screen is not an answer.

**And check the form's own target while you are there** — `form.action` and
`form.method`. A form that posts to the URL it is already displaying, and returns
that same URL unchanged, is being rejected rather than answered.

> **Never record `not_found` off a search whose submit you did not see complete.**
> The evidence for a negative is a results page that says so, not the absence of a
> results page.

---

## §60 Do not accuse a broker of a fault in your own pipeline

Twice in one day I told a company something was wrong on their side, and twice it
was wrong on mine.

**Case one.** A broker's satisfaction survey arrived with no resolution message. I
had just documented that exact pattern as a silent close, matched on it, downgraded
a settled `not_found`, and emailed asking them to redo work. They had answered
fully the previous day; the survey was an ordinary auto-close *after* a resolution.
I had matched the pattern without reading the thread.

**Case two.** A broker's rights-portal links arrived with the query parameter
destroyed. I told them the links were "corrupted in transit" and offered proof: the
damage appears in **both** the plain-text and HTML parts, so it could not be my
client reading the wrong half. They replied: *"Both links are working links."*

They were right. Both MIME parts come through the same retrieval path, so a fault
in that path corrupts both identically.

> **"It's broken in both parts" cannot distinguish the sender's outbound mail from
> your inbound processing.** That is precisely the question at issue — and I
> offered it as the answer to it.

The disconfirming evidence was already in this file. Unrelated messages arrive with
boilerplate `<meta content="width=device-width">` reduced to `width` + `<?>` +
`vice-width`. Same signature, in text no broker wrote (§48).

### The rule

> **Before telling a broker their system is broken, ask what your own tooling would
> look like if it were the thing at fault — and check whether you can tell the
> difference.** If the evidence is identical under both hypotheses, you do not have
> evidence. You have a hypothesis you like.

**Cheap discriminators, all of which were available and unused:**

- **A control string.** Find something in the same message that the sender did not
  author — a boilerplate meta tag, a standard footer, a vendor's tracking
  parameter. If *that* is damaged too, the fault is downstream of the sender.
- **A second retrieval path.** Open the message in a normal client. One look
  settles it.
- **Read the thread before matching a pattern.** A survey with a resolution behind
  it and one without look identical; only the history distinguishes them.

### Why it matters more than being embarrassing

These exchanges depend on goodwill. A support desk that gets a confident, detailed,
wrong accusation learns that this correspondent is unreliable — and the next
message, the one that is right, gets read accordingly. Both companies here were
patient; one took the trouble to correct me in four words rather than ignoring it.

> **When you are wrong, withdraw the claim explicitly, name the reasoning error,
> and do it before asking for anything else.** "My argument was worthless and here
> is why" costs one paragraph and buys back the credibility the next request needs.

And record it in the file. A playbook that only contains the times the technique
worked is a playbook that will produce the same false positive again.

---

## §61 The link whose text and target disagree

A broker's site displays a contact address in its announcement bar. Rendered, it
reads correctly. The markup behind it does not:

    <a href="mailto:info@attritbits.com">
      <em>info@attribits.com</em>
    </a>

The **displayed text** is the real address, on a domain with working Google MX.
The **`mailto:` target** transposes two letters, and that domain has **no NS and no
MX at all** — it does not exist.

So the failure mode splits by how a person uses the page:

- **Read the address and type it** → the mail arrives.
- **Click the address** → the mail client composes to a domain with no zone, and
  the message hard-bounces.

> **A published contact can be simultaneously correct and broken.** Every automated
> scraper, every "copy the link address", and every ordinary click takes the
> `href`. Only a human reading with their eyes takes the text — and they are the
> minority.

This is the inverse of §41 (an address obfuscated in `data-cfemail` where the
*source* is right and the rendering is missing). Here the rendering is right and
the source is wrong, which is worse, because nothing looks amiss at any point.

**How to catch it.** Never harvest a contact address by reading the rendered page.
Pull the `href` and compare:

    Array.from(document.querySelectorAll('a[href^="mailto:"]'))
         .map(a => ({shown: a.textContent.trim(),
                     target: a.href.replace(/^mailto:/, '')}))
         .filter(x => x.shown !== x.target)

Any row that survives that filter is a bug — usually harmless (a display name), and
occasionally this.

**Then check both domains resolve**, because the disagreement alone does not tell
you which side is wrong. Here a `dig NS` on each settled it in one command: one had
nameservers and mail, the other had nothing.

**And report it.** A neighbouring field in the same CMS record held the *correct*
mailto URL, so this is a data-entry slip rather than anything deliberate. The
company almost certainly does not know that every consumer who clicks their privacy
contact is bouncing — and unlike most findings in this file, it costs them one
character to fix.

> **When a contact route is broken by a typo rather than by policy, say so
> plainly and separately from the request.** It is the one kind of fault report
> that is unambiguously good news for the recipient.

---

## §62 The contact form that is pure markup

A site's only surviving contact route was its Contact page form: a reason
dropdown, name, email, message, and a **Send Message** button. It accepted input
normally. Clicking Send did nothing — no navigation, no spinner, no success
banner, no validation error. The page simply sat there with the fields still
populated.

Three checks settled what was happening, and the third is conclusive:

    document.querySelector('form')            // → null
    button.outerHTML                          // → <button type="button">Send Message</button>
    String(button.onclick)                    // → "null"

**There is no form element on the page.** The button is not a submit button, and
nothing is bound to its click. No script on the page even references the field
ids. The whole thing is styled markup.

> **This is not a form that failed. It is a form that never existed.** A person
> fills it in, clicks Send, sees the page unchanged, and concludes either that it
> worked quietly or that they did something wrong. Nobody at the company ever
> learns they have a contact page that cannot be contacted.

### How it differs from the invisible-CAPTCHA case (§59)

Both look identical on screen — fill, click, nothing happens. But there a real
request was made and **rejected**; here **no request is made at all**. The
distinction matters because it changes what to try next: a CAPTCHA-gated form may
work for a human, so it is worth handing off. A form with no handler will not work
for anyone, so handing it off wastes someone's time.

**Tell them apart before queueing anything for a human:**

| check | gated form | decorative form |
|---|---|---|
| `document.querySelector('form')` | an element | `null` |
| button `type` | `submit` | `button` |
| `onclick` / listeners | present | `null`, none |
| network tab on click | a request appears | nothing |
| hidden `captcha*` field | present, empty | absent |

### What it means for the record

This site's other two published routes — both email addresses, one printed on the
Contact page itself — hard-bounced with 550. So every published route failed, and
the entry is `unreachable` rather than `failed`: there is nothing left to retry
except a telephone number.

> **Record "unreachable" only after checking whether each route is broken or
> merely gated.** The status is a claim about the company, and it should not rest
> on a form you did not inspect.

One mitigating note worth keeping alongside it: this particular operator's own
homepage states plainly that it is a directory of links to government sources and
holds nothing about individuals. So the likely exposure is nil — what is
unreachable is the ability to have that confirmed for a specific person.

---

## §63 The rights portal that renders no form

A company's autoresponder named its Privacy Choices Portal as *"the most efficient
way for you to submit your verified request"*, and refused the email route without
an extra identifier.

The portal loads. It shows a heading, and two lines of explanatory text — *"You can
use this form to submit a request regarding your personal information"* and
*"Please note that all requests for deletion are permanent."*

Then nothing. Below the text sits an embedded HubSpot frame, **680 × 1310 pixels,
with an entirely empty document body**: no fields, no labels, no submit control.
The host page has no input elements of its own either.

    document.querySelectorAll('input,select,textarea').length   // → 0
    iframe.contentDocument.body.innerHTML.length                // → 0

Reloaded, waited, re-checked. The frame stays empty.

> **The layout reserves 1310 pixels for a form that never arrives, so the page does
> not look broken — it looks like a form that has not scrolled into view yet.** A
> person who lands here scrolls, finds nothing, and is far more likely to conclude
> they are doing it wrong than that the company's rights portal is dead.

### Why this one is worse than a dead link

A 404 is honest. This page is confident, well-designed, and describes a form that
is not there — and it is the route the company's own autoresponder pushes you
toward, *while simultaneously refusing the alternative route* unless you hand over
an additional identifier.

> **When one route is broken and the other is conditional, check whether the
> condition is the only thing standing between the consumer and their right.** Here
> it was: the portal presented no form, and email was refused without an identifier
> the request did not require. Neither fact alone is remarkable; together they
> close the door.

**Say that plainly, and separate it from the argument.** The fault report lands
better when it is explicitly not leverage — *"I would have reported it regardless,
and I would rather it were fixed for everyone who reaches it than get an exception
for myself."* Then offer more than one way out, so fixing the embed is not the only
path to closing the request.

### Three form-failure modes, all identical on screen

This is the third distinct one in a single day, and they need different responses:

| mode | what happens | what to do |
|---|---|---|
| **gated** (§59) | request made, silently **rejected** — hidden empty `captcha*` | hand off to a human; it may work for them |
| **decorative** (§62) | **no request at all** — no `<form>`, button has no handler | do not hand off; it works for nobody |
| **absent** (§63) | form **never renders** — empty embed frame | report as a fault; ask for a second route |

The diagnostic order is cheap: count inputs on the page and in any frame, look for
a `<form>` element, check the submit control's `type` and handlers, then look for
an empty hidden token field. Four checks, and they separate "try again as a human"
from "stop and write to them instead".

## §64 The working address is the one your scraper cannot see

ROC Advertising's registry entry pointed at a compliance-service mailbox on a
third party's domain. It hard-bounced:

> `550 5.1.1 ... the address couldn't be found, or is unable to receive mail`

Their own privacy policy does publish a working address. But it is not in the
page text. It is written as HTML character entities:

```
&#112;&#x72;&#x69;&#118;&#x61;&#x63;y&#x40;&#x72;o&#99;&#x61;d&#118;&#x65;r&#116;&#x69;s&#105;&#x6e;g&#46;&#x63;&#x6f;&#109;
```

That is an ordinary anti-harvesting trick, and it works — it defeated it on the
first two passes of my own tooling, which greps the fetched HTML for something
shaped like an address. The browser renders it perfectly; the regex sees a wall
of `&#x` and moves on. The same page encodes the address a second time with a
*different* mix of decimal and hex escapes for the same characters, so even a
naive "unescape the one pattern I saw" fix would have missed the second one.

**The general shape.** A machine-readable address and a working address are
different properties, and they are anticorrelated in exactly the place it hurts:
a company that cares enough about harvesting to obfuscate its real contact often
leaves a plain-text address on some directory listing, and that plain-text one is
the stale one. So the address your pipeline finds most easily is disproportionately
likely to be the dead one.

**The fix is one line.** Unescape entities before extracting:

```
sed 's/<[^>]*>/ /g' page.html \
  | python3 -c "import sys,html; print(html.unescape(sys.stdin.read()))" \
  | grep -oiE '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}'
```

Do this on **every** privacy-page fetch, not only when the plain scrape comes
back empty — because the failure mode that costs you is not "no address found",
which is visible, it is "found a different, dead address", which is not.

**Two adjacent variants to check while you are there.** Addresses split across
elements (`privacy` `<span>@</span>` `example.com`) survive tag-stripping only
because the strip inserts a space — so also match `name ?@ ?domain`. And
addresses written `name [at] domain [dot] com`, which no email regex will ever
catch; grep for `\[at\]` and `\(at\)` separately.

**Related:** §45 (the registered contact quietly retired), §55 (the required
field the site will not issue), §61 (the link whose text and target disagree).

## §65 Both published addresses are dead and the domain is fine

Search Systems publishes `info@` on its own `/contact` page. It hard-bounces
550 5.1.1. So does `webmaster@`, the address listed for them elsewhere. The
domain itself is healthy — it has live Zoho MX records and answers on 443.

This is worth separating from §45 because the diagnosis is different. In §45 a
human told me the mailbox had been retired. Here nothing tells you: a live MX
with no live mailboxes behind it produces a bounce that looks exactly like a
typo on your side, and the natural next move — guess another local part — is
the wrong one. Two 5.1.1 rejections from a domain that is otherwise healthy is
not bad luck about local parts; it means **nobody is reading mail at that domain
at all**, and the published address is decoration left over from an earlier
staffing arrangement.

Stop guessing after the second bounce. The signal to distinguish:

| observation | reading |
|---|---|
| `5.1.1` on one guessed local part | try the published one |
| `5.1.1` on the **published** local part | the page is stale — look for a form |
| `5.1.1` on two or more, incl. published | the domain accepts no mail; email is not a route |
| `5.7.1` on any | policy rejection — stop immediately, they see you |
| no MX / null MX | the domain never accepted mail; do not try |
| NS delegated, but no A **and** no MX | the domain is a shell; there is no site and no mailbox |

When you land in row three, the remaining route is whatever is not email: a
contact form, a rights portal, or a postal address. Record the domain as
email-dead in the registry with the evidence, so a later pass does not spend the
same three sends rediscovering it.

**A note on row six, added after Trustoria.** `trustoria.com` returns four
`nsone.net` nameservers and nothing else — no A record, no MX. `curl` reports
exit code 0 bytes, which is the same thing it reports for a timeout, a TLS
failure and an aggressive bot block. Those four states look identical from the
fetch layer and only one of them means "give up", so **resolve before you
conclude**. A domain with NS and no A is registered and delegated but not
serving: somebody is still paying for the name and nothing is behind it. That is
`unreachable`, and unlike a bot block it will not come back with a better User-Agent.

The general rule: a failed fetch is a question, not an answer. `dig A`, `dig MX`
and `dig NS` cost nothing and turn four indistinguishable failures into four
distinguishable ones. §68's Tymax diagnosis needed the same three commands to
find a parking page behind live Outlook MX.

**Related:** §45, §46, §64, §68.

## §66 The mailto: href and the link text are different mailboxes

SourceIT's privacy policy presents its contact address as an ordinary hyperlink.
Here is the whole anchor:

```html
<a href="mailto:dataprivacy@sourceitmarketing.com">dataprivacy2026@sourceitmarketing.com</a>
```

Those are two different mailboxes. The one you *see* is live. The one you
actually mail when you click is dead — rejected by their own Office 365 tenant:

> "Your message to dataprivacy@sourceitmarketing.com couldn't be delivered.
> dataprivacy wasn't found at sourceitmarketing.com... Recipient Unknown"

So the page works for anyone who retypes the visible address by hand, and fails
for anyone who does what the page invites them to do.

**What actually caused it — the company told me.** Having reported the broken
link in the letter, the operator replied the same morning:

> "Thanks for letting us know. We corrected the page, it was failed change in
> wordpress."

A botched WordPress edit. The visible text was updated and the link target was
not, which is the ordinary failure mode of editing a hyperlink's label without
editing its href.

### Correction: the year stamp was not a rotation signal

The original version of this section reasoned from the year in
`dataprivacy2026@` to a *policy* of annual rotation — a `dataprivacy2025@` now
retired, a `dataprivacy2027@` not yet created, and therefore an expiry date on
every address cached from a site like this. That was inference dressed as a
finding, and it was wrong. There is one mailbox, someone typed a year into it,
and a later edit broke the link around it.

The mechanism I invented was more interesting than the truth, which is exactly
why it should have been flagged as a guess. **A pattern that explains the
evidence is not thereby the cause of it.** The same visible symptom — href and
text disagreeing — is produced by a rotation, a botched edit, a stale cache, or
a copy-paste error, and nothing in the page distinguishes them. Reporting the
fault gets you the answer; theorising about it gets you a plausible story.

The practical advice survives the correction, for a duller reason: **record when
you verified an address, not just that you did**, because addresses go stale for
many reasons and none of them announce themselves.

**And report the fault in the letter.** This one was fixed within hours because
the request opened by describing the broken link plainly and without accusation.
That costs two sentences, it is useful to a small operator who cannot see their
own bounce log, and it visibly buys goodwill — the same reply answered every
substantive question asked.

*It defeats naive verification twice over.* My checker extracts addresses from
the fetched HTML and confirms the registry entry if it appears. Both addresses
appear — one in the href, one in the text — so the dead one verified as
`CONFIRMED` and stopped me looking. **A false CONFIRMED is worse than a
NO_EMAIL**, because NO_EMAIL sends you to look and CONFIRMED tells you to stop.

**Diagnosis.** Compare href against text explicitly; do not extract from the raw
HTML and treat the union as one pool:

```
grep -oiE '<a[^>]*mailto:[^"]*"[^>]*>[^<]*</a>' page.html
```

If they disagree, **both are candidates and neither is authoritative.** The
tie-break is the surrounding prose: whichever address the policy also states in
running text, unlinked, is the one a human wrote on purpose. Failing that, mail
the visible one — a person maintaining a page looks at what renders.

**This is §61 with the polarity reversed.** There (attribits) the displayed text
was correct and the href carried a typo'd domain that had no NS or MX at all,
which is easy to spot. Here the href is a perfectly well-formed address on a
live domain with live MX — it just has nobody behind it. The general rule that
covers both: **a link is two independent claims, and a page can be right about
one and wrong about the other.**

**Related:** §45, §61, §64, §65.

## §67 The source that is not a data broker, and that no name search will lead you to

A people-search page turned out to carry, alongside the usual addresses and
relatives, a block headed "websites and domain names" — thirty domains with the
registrant's name, contact postal address and telephone number, drawn from
**historical WHOIS registration records**.

That data has a specific and unusual history. For roughly two decades, the price
of registering a domain was publishing your name, postal address, telephone
number and email in a public directory. Redaction is now the registrar default,
so a WHOIS query today returns a privacy service — but **the archives outlived
the practice**. Snapshots taken while the records were open are held and resold
by domain-intelligence firms, and resurface inside people-search profiles years
later.

**Why this is a silent failure rather than just another broker.** A removal
project can be complete across a thousand people-search sites and this data will
still be standing, for three compounding reasons:

1. **It is keyed to whoever you were at registration time.** The address on a
   registration made fifteen years ago is an address that may appear in no other
   dataset you are working through — so it survives every removal keyed to your
   current details, and it is invisible to any verification that searches your
   current details.
2. **You cannot enumerate it.** WHOIS history is not searchable by person
   without a paid account at one of the intelligence firms. You cannot audit
   what exists about you; you can only ask them, which is why "tell me what you
   hold, in categories" matters more here than in an ordinary deletion letter.
3. **It is downstream-only where you find it.** Removing it from the
   people-search site that surfaced it does nothing to the archive it was
   licensed from. This is the one case in this project where the *discovery* and
   the *fix* are reliably at different companies.

**Where to write.** DomainTools was already tracked; ViewDNS, WhoisXML API,
SecurityTrails, Whoxy, DomainIQ and DomainBigData were not, and are now. Only
ViewDNS publishes a contact address in page text — three of the others return
403 or a Cloudflare 530 to scripted fetches, and two serve privacy and contact
pages with no address on them at all.

**The defence to expect, and the answer.** "That data was lawfully public when
it was published." Two responses, and the second is the stronger:

- The publication was **a condition of registering a domain**, not a decision
  about publicity. And the industry itself concluded the practice was wrong —
  which is why redaction is the default now. Pointing at their own sector's
  reversal is more persuasive than pointing at a statute.
- Whatever the position on the original publication, **the republication and
  commercial supply of it today is a separate act, done by them, now.** Being
  lawfully published in 2006 is not a licence to sell it in 2026. Keep the
  argument on the present act; it is the one they control and the one a statute
  actually reaches.

**Worth checking on yourself.** Search a people-search aggregate page for
"registered by", "Registrar:", or a registrar name (GoDaddy, Tucows, eNom,
Network Solutions). If a domain you registered appears with an old address next
to it, this category applies to you.

**Related:** §52 (no record of you from a business you were never a customer of),
and `_CATEGORY_VARIANTS.md` on identity graphs.

### §67 — correction, and the mistake worth keeping

Within thirty minutes of the first letter, a named person at ViewDNS replied:

> "I'd be interested to know where you saw historical WHOIS data on our site? We
> currently don't offer such a tool. Given this, I would also be interested to
> know where suggested we do?"

He was right. **ViewDNS does not offer a historical-WHOIS tool, and the section
above should not have implied that any specific firm on that list does.** The
list was assembled by reasoning from a category — "who sells this kind of data?"
— and then written to as though it were a finding about each company. I had
evidence that the *data* exists and is republished; I had no evidence about
*their* product line, and I did not check it before writing.

Note carefully what the error was, because it is subtler than a false accusation
and easier to repeat. The letter never claimed to have found the data on their
site; it said, accurately, that it was found on a third-party people-search
aggregate. The fault was **tone and aim, not a false statement**: a letter built
on a category inference was written in the register of a letter built on
evidence. The recipient cannot tell those apart from the outside, and is
entitled to read the more accusatory one.

**The rule.** A category letter must announce itself as one. "I found this data
republished elsewhere and I am writing to firms that may hold the underlying
records — do you?" costs one sentence, is completely honest, invites the same
answer, and cannot blow up in your face. Reserve the confident register for the
company you actually have evidence about.

**And the correction is where the request got better.** ViewDNS does run a
**Reverse Whois Lookup**, which their own page describes as: "Simply enter the
email address or name of the person or company to find other domains registered
using those same details." That is person-keyed by construction — a human's name
or email in, facts about that human out — which implies an index mapping
registrant identities to domains, and *that* is what the letter should have been
about from the start. The question that replaced the original four asks is one
their database can answer: does that index retain registrant details from
records now redacted at the registrar, or only reflect currently-published
WHOIS? An "only current" answer closes the matter.

**One asymmetry worth recording.** Their reverse lookup requires an account. So
the subject of a reverse-whois result is the one party who cannot see it without
registering, while anyone else can. That pattern — *the data subject is the only
person who has to identify themselves to learn what is published about them* —
is worth naming wherever it appears.

**Standing correction to the list above:** the six firms named are targets in a
category *hypothesis*, not confirmed historical-WHOIS providers. Their registry
entries record this. Verify each one's actual product line before writing to it.

**Related:** §60 — do not accuse a broker of a fault in your own pipeline. This
is its sibling: do not accuse a broker of a business you inferred.

## §68 The outsourced compliance route that outlived its vendor

Twice in one day, on unrelated brokers:

| broker | published privacy contact | result |
|---|---|---|
| ROC Advertising | `dataprivacy_rocadvertising@` **simpleoptoutcompliance.com** | `550 5.1.1` |
| Tymax Media | `privacyofficer@` **datacomplianceportal.com** | bounce; site returns Cloudflare **522**, origin down |

Both are third-party "compliance portal" vendors, hired to be the address a
consumer writes to. Both are gone. Neither broker updated the listing.

**Why this fails silently and specifically.** A vanity compliance domain is
built to look like an endpoint that will outlast staff turnover — which is
exactly what makes its failure invisible. The broker's *own* domain still
resolves, still has MX, still passes every registry health check you would
think to run, because the dead thing is somebody else's domain. Check the
broker's domain and you learn nothing about whether the request arrives.

**The tell in the address itself.** `dataprivacy_<brandname>@<vendor>.com` and
`privacyofficer@<vendor>.com` are both shaped like a shared mailbox partitioned
by client. When you see a privacy contact on a domain that is neither the
broker's nor a household-name platform (OneTrust, DataGrail, Ketch, Transcend),
treat it as **unverified until it delivers**, whatever the aggregator listing
says.

**Tymax is the fuller version of the failure** and worth reading as a diagnostic
sequence, because the first three checks all say "healthy":

```
dig A tymaxmedia.com      -> resolves
dig MX tymaxmedia.com     -> live Outlook MX
registry entry            -> looks complete
https://tymaxmedia.com/   -> TLS cert does not match the hostname
http://tymaxmedia.com/    -> 200, 62 bytes: "This website is for lease."
dig SOA                   -> serial 2017…
```

A resolving domain with live MX and a for-lease parking page is a company that
has stopped existing without telling its DNS. **A privacy contact is only as
alive as the least-alive hop in the chain**, and the chain here is broker →
vendor → mailbox, with the registry only ever showing you the first link.

**What to do.** When a compliance-vendor address bounces, do not go looking for
another local part at the vendor — go to the broker's own domain and start
again. If the broker's own site is a parking page too, record `unreachable`
with the evidence rather than leaving it `pending`, because a pending entry
invites a future pass to spend the same three sends rediscovering this.

**Related:** §45, §64, §65 (the four bounce cases), §67.

---

## §69 The confirmation that names a record you do not recognise

Search Public Records answered a removal request with a clean, unambiguous
confirmation:

> "This email is to confirm that we have removed the public record information
> for [FIRST LAST] of [TOWN], ME, age [NN] from the search results of
> SearchPublicRecords.com."

(Name, town and age masked here; the repo is public. The shape is what matters:
they named a *specific* record, with a locality and an age.)

That is a broker-issued artifact. It names a person, a place, an age and a
site. By every rule in this repo it is the thing you have been asking brokers
for: not "we received your request", not "we are reviewing", but a past-tense
statement that a specific record is gone. It is the strongest class of evidence
a people-search site produces, and the temptation is to mark it `confirmed` and
move on.

**The age matched. The location did not.** The subject is 47. No address in the
request — sixteen of them, across three states and twenty-five years — is in
Maine, and the subject has never lived there.

So one of two things is true, and they have opposite consequences:

| | What happened | Consequence |
|---|---|---|
| **A** | They matched on name + age and hit a *different* person of the same name and age | A stranger's listing was suppressed. The subject's records are untouched and still live. |
| **B** | The record genuinely is the subject's, and their source data has the locality wrong | The removal worked, but the upstream source is feeding a wrong-locality record that will return on the next ingest. |

Under **A**, the confirmation is worse than no reply, because it closes the
ticket, closes the loop, and closes the file. The next verification sweep looks
for the subject's name on the site, and if the site's search is flaky or the
cache is warm it reads as removed. Under **B**, the removal is real but the
useful information is the source name, which the confirmation does not give.

Both readings share one instruction: **do not mark it confirmed.**

**The general rule.** A confirmation is evidence about the broker's *action*,
not about *whose record it acted on*. Those come apart whenever the subject has
a common name, and they come apart silently, because nothing in the workflow
compares the identifying details in the confirmation against the ones in the
request. Most confirmations do not name a record at all — "we have removed your
information from our database" identifies nobody — so the failure is invisible
by default. This one was catchable only because the broker was unusually
specific.

**Check to add.** When a confirmation names *any* identifying detail — a city,
an age, a middle initial, a former address, a relative — diff it against the
request. Treat a mismatch on locality as disqualifying and a match on age alone
as meaningless: age is a one-in-eighty coincidence, and for a common name in a
national database there are many people who match on name and age together.

**What to write back.** Ask for three things, and ask for the third one plainly
even though it works against the immediate goal:

1. Re-run the removal against the *addresses* supplied, not against a name-and-age
   match, and say how many records matched.
2. If the named record is not the subject's, **restore it.** Nobody asked for a
   stranger's listing to be taken down, and a privacy project that quietly
   accepts collateral suppression of third parties has stopped being a privacy
   project. This is the ask that costs nothing and is worth making every time.
3. If the record genuinely is the subject's with a wrong locality, name the
   source, so the error can be corrected upstream rather than hidden here.

**Why this is worth its own section.** Every other pattern in this file is a
broker doing less than it claimed. This is a broker doing *exactly* what it
claimed, competently and promptly, to the wrong person — and reporting success
to both of you. The tell is not in the language of the confirmation. It is in a
field the confirmation happened to include.

**Related:** §11, §40, §65, §70.

---

## §70 The ticket that closed without a reply, and the survey that proves it

Three sibling sites — publicinfoservices, publicdatacheck, publicrecordreports —
each acknowledged a request within minutes:

> "Your email has been received and is being reviewed by ... support staff."

Then, thirty hours later, from all three at once:

> "We'd love to hear what you think of our customer service. Please take a
> moment to answer one simple question ... How would you rate the support you
> received?"

Nothing in between. No outcome, no refusal, no request for more information.
The ticket went from Open to Solved and out the other side, and the only
evidence that anyone touched it is a satisfaction survey asking how the support
went.

**The survey is a real artifact, and it is the wrong one.** Zendesk fires CSAT
on transition to Solved, so its arrival is proof that a human (or a macro)
moved the ticket to Solved. It is proof of *closure*. It is not proof of
*removal*, and it does not distinguish between "we removed the records",
"we found nothing", and "we bulk-closed a queue". Those three outcomes produce
byte-identical mail to the requester.

This is the mirror image of §69. There, an artifact named a record and told you
something false. Here, an artifact confirms activity and tells you nothing at
all — while looking, in a status column, exactly like progress.

**The family tell, again.** The three ticket numbers were 3421272, 3421273 and
3421281, issued across three different Zendesk subdomains. Sequential IDs on
what are nominally three unrelated companies mean one shared queue, and one
queue means one bulk close (see §40 and the family-detection notes). It also
means the three follow-ups below are read by the same person, so send one
question, not three arguments.

**Update: a fourth survey arrived, and the counter turned into the answer.**
The next day quickpublicrecords closed its ticket the same way — #3421287, from
a fourth Zendesk subdomain. Four numbers, 3421272 / 3421273 / 3421281 / 3421287,
issued out of one sequence across four brands.

This is worth separating from the closure problem it arrived attached to,
because it is a *discovery* technique and it works on any Zendesk-hosted family.
Zendesk numbers tickets per account, not per brand or per help-centre subdomain.
So if two nominally unrelated companies hand you IDs a few apart on the same
day, they are one account. The evidence is unusually strong: not a shared host,
not a shared registrar, not a template — a shared monotonic counter, which
nothing but a common instance produces.

The useful part is that **the broker generates this evidence itself, in the
course of refusing to answer the question it settles.** I had asked all four
whether they shared an operator. None answered. All four then proved it by
sending automated mail. The nameserver evidence I opened with was suggestive;
this is close to conclusive.

**How to use it.** Put the four numbers in the reply, say plainly what they
imply, and then — this is the part that keeps it usable — ask only for the thing
that still isn't known. The operator question is settled; what remains is
whether one removal covered one index or four. Offering "they are four separate
indexes and you need four removals" as an equally acceptable answer keeps it a
question rather than an accusation. See the §52 correction for why that register
matters.

**Collect ticket IDs even when nothing is wrong.** They are cheap to record and
they cross-reference later. A number on its own means nothing; the fourth one is
what turned three into a sequence.

**Do not rate the survey.** Clicking a rating resolves the CSAT and gives the
desk a metric without giving you an answer. Rate nothing.

**What to do instead: reply into the ticket thread, not the survey.** Replying
to a Solved Zendesk ticket reopens it, which is the point. Reply to the
*acknowledgement* email — that is the ticket thread; the survey is a separate
notification and its reply path goes to a rating endpoint.

**What to say.** Make it cheaper to answer than to ignore, and make every
possible answer acceptable:

> I have just received a "how would you rate the support you received" survey
> for request #NNNN, which I take to mean the ticket has been closed. I never
> received a reply telling me what was done, so I have nothing to rate and
> nothing to record.
>
> I am not complaining about the closure. I would just like one line, and any of
> these is a complete answer as far as I am concerned:
> "Removed" / "We hold no record matching what you sent" / "We need something
> more from you".

Offering "we hold nothing" as a *complete and accepted* answer matters. A desk
that bulk-closes tickets does so because answering feels like work with a
downside; removing the downside is what makes the one-line reply happen.

**Status handling.** A CSAT survey does not move a broker to `confirmed`. It
does not move it to `failed` either — the ticket was worked, we simply do not
know how. Leave it `submitted`, record the survey and the ticket number in the
note, and let the reply or the next verification sweep decide.

**Related:** §11, §40, §69.

---

## §71 The rights page with no rights form on it

Terminus's privacy links redirect to demandscience.com, and
`terminus.com/privacy-rights/` returns 404. So the live route is
`demandscience.com/privacy-rights/`, a page whose `<title>` is
"California Consumer Privacy Act (CCPA)".

A scripted check of that page finds **three `<form>` elements**. By §62's test —
does a form exist and does it have handlers — the page passes. It is not
decorative, it is not an empty embed, the forms are real and they submit.

They are two copies of the site-search box and a newsletter signup.

```
form 0  .kb-search-form      action=demandscience.com/       [ s ]
form 1  .kb-search-form      action=demandscience.com/       [ s ]
form 2  #newsletter-subscribe action=b2bleadgen.demandscience.com/l/811663/...
```

**The rights mechanism is not a form on the page. It is one anchor:**

> Click here to submit a Data Subject Rights Request

pointing at a `portal.privacyengine.io` URL. One link, in body text, on a page
otherwise occupied by product marketing — the extracted page text runs through
"Ionic", "Labs", "VID", "Content-IQ", "AI Visibility Studio" twice before
reaching anything about privacy.

**Why this defeats the existing tests.** §62 asks whether a form exists. §63
asks whether a portal renders. Both are *presence* checks, and both are
satisfied here by forms that have nothing to do with rights. Counting forms is
not the same as finding the one that matters, and a page can be simultaneously
form-rich and rights-empty.

**The check to add.** After counting forms, classify them. A rights form has
some subset of: a request-type selector, a state-of-residence field, an
identity field beyond email, an attestation. A form whose only control is named
`s`, or whose action points at a marketing-automation host
(`b2bleadgen.`, `pardot`, `hs-sites`, `list-manage`), is not it. If no form
classifies, **then** sweep anchors and buttons for rights-shaped link text
before concluding anything:

```
[...document.querySelectorAll('a,button')]
  .filter(e => /click here|submit|request|exercise|rights|do not sell/i.test(e.innerText||''))
  .map(e => ({txt: e.innerText, href: e.getAttribute('href'), onclick: e.getAttribute('onclick')}))
```

Note this is the same sweep §62's companion test uses for the Ketch modal case,
run for the opposite reason. There the link had `href="javascript:void(0)"` and
opened a modal in place; here it is an ordinary `href` to a third-party host.
**Two failure modes, one probe** — which is the argument for running the anchor
sweep unconditionally rather than only after the form check fails.

**Also: an initial scrape for `trustarc` on this page hits.** It is the cookie
banner. The rights vendor is PrivacyEngine. Matching a vendor name anywhere in
the HTML tells you which consent tools the site loads, not which vendor handles
rights — resolve that from the link the rights text actually points at.

**Related:** §59, §62, §63, §68.

---

## §72 The privacy address that is a mailing list you are not a member of

`privacy@venpath.net` did not bounce 5.1.1. It bounced like this:

> "We're writing to let you know that the group you tried to contact (privacy)
> may not exist, or you may not have permission to post messages to the group."
>
> — signed `venpath.net admins`

That is Google Workspace rejecting a post to a **Group**, not a mail server
rejecting an unknown mailbox. The distinction matters because the two failures
have opposite meanings and identical consequences if you misread them:

| bounce | what it means | what to do |
|---|---|---|
| `550 5.1.1` unknown user | there is no such mailbox | find another address |
| Groups "may not exist, or you may not have permission to post" | there may well be a mailbox — but it is a distribution list closed to external senders | there is no address to find; the route is closed by policy |

The second one is a **configuration**, not an absence. Somebody set up a
`privacy` group, pointed the privacy policy at it, and left it restricted to
members of the domain. Every consumer who follows the published instructions is
rejected by design, and the rejection text blames the sender ("you might have
spelled the group name incorrectly").

Do not go hunting for `privacy1@`, `dataprivacy@` or `legal@` after this bounce.
Guessing local parts is the right move after a 5.1.1 on a *guessed* address
(§65, row one). It is the wrong move here, because the failure is not about
which name you used.

**The DNS makes the picture worse, and is worth checking every time:**

```
dig +short A  venpath.net   →  (nothing)
dig +short MX venpath.net   →  aspmx.l.google.com. and friends — live
```

**No website. Live mail.** The company's site is gone and its Workspace tenant
is still being paid for. This is the exact inverse of the Tymax case in §68,
where live MX sat in front of a "this website is for lease" parking page. Both
are the same underlying fact wearing different clothes: **infrastructure
outlives the business, and DNS keeps answering long after anyone is listening.**
A registry entry that records only "has a privacy address" cannot distinguish
either case from a healthy company.

**Recording it.** `unreachable`, with the bounce text and the DNS in the note.
Not `failed` — nothing was refused. Not `pending` — there is nothing left to
try. The evidence is what stops a later pass spending three sends rediscovering
a closed mailing list at a company with no website.

**Related:** §45, §65, §68, and `_DEFLECTIONS.md` §29 (when a privacy alias is a
distribution list — the same structure, seen from the inside).

---

## §73 The answer to the letter you superseded

Two messages went to the same mailbox, eleven hours apart, in one thread:

1. **18 Aug, 10:15** — the request. Four email addresses, name, DOB, current
   address, phone.
2. **18 Aug, 21:33** — a follow-up that widened it: cover both brands served by
   this mailbox, and search for records keyed to something *other* than a name —
   hashed email, mobile advertising identifier, cookie or CTV identifier,
   IP-derived household association — and delete the **edges**, not only the row
   carrying the name.

**Two days later the reply came back quoting message one.** Verbatim, in full,
with message two nowhere in it:

> "We have reviewed our systems, and the information you provided is not
> present. No further action is required at this time."

"The information you provided" is doing quiet, enormous work in that sentence.
It is true. It refers to four plaintext email addresses. It says nothing
whatsoever about hashed keys, device identifiers, or the sibling brand — because
the message that raised those was never the one being answered.

**Why this is a silent failure and not a brush-off.** Nobody ignored anything.
A support desk opens a ticket from the message that created it, works the fields
in that message, and replies. A follow-up arriving into the same thread lands as
a comment on an open ticket, and comments on open tickets are read far less
reliably than the ticket body — especially where the reply is composed in Outlook
from the original rather than from the thread tail. The requester sees a complete
answer in a thread containing both messages, and has no way to tell which one was
worked.

**The tell is in the quoted text.** Whatever a reply quotes underneath it is the
message that was actually answered. Check it every time. It costs a glance and it
is the only reliable signal available:

| what the reply quotes | what you learned |
|---|---|
| your most recent message | the full scope was in front of them |
| an earlier message in the thread | **the reply is scoped to that message only** |
| nothing | unknown — ask which identifiers were searched |

**Do not treat this as a refusal, and do not re-argue the finding.** The negative
they gave is honest for what they searched. If the original letter promised —
as it should have — that an unqualified "we hold nothing" would be accepted as a
complete answer, **honour that promise.** The technique of pre-accepting the
unflattering answer only works because it is kept; a project that pockets the
cheap answer and then argues anyway poisons the well for the next person.

**What to do instead: use the door they open.** Replies of this kind very often
end with an invitation, and this one did:

> "If you believe your data may exist under a different email address/company or
> spelling variation, please feel free to share it, and we will be happy to
> recheck."

Accepting an explicit invitation is not re-litigating a finding. Send the
identifiers the first letter omitted, and re-ask the scope questions **as
questions about how the check was run, not about whether it was right**:

> Does "not present in our systems" cover identifier-keyed records as well as
> contact records, or was the check a lookup on the addresses I gave? Either
> answer is fine and I will record it as given. I ask because the two produce the
> same sentence and mean different things.

That framing is the load-bearing part. It concedes the result, isolates the
mechanism, and offers both answers as acceptable — so answering costs the desk
nothing and refusing would be conspicuous.

**Status handling.** Not `not_found` yet. The negative is real but partial, and a
recheck is outstanding. Leave it `submitted`, record what the reply did and did
not cover, and flip when the recheck comes back.

**Prevention.** Do not send scope in a follow-up if it can go in the first
letter. A second message is not an amendment to the first — operationally it is
a lower-priority note attached to a ticket that has already been framed.

**Related:** §11, §40, §69, §70.

---

## §74 The privacy mailbox that the removal industry killed

SourceIT's privacy policy named `dataprivacy2026@` in its text and linked
`dataprivacy@` underneath it — §66, and the year-stamp turned out to be a
botched WordPress edit rather than the annual rotation I had inferred. But the
operator volunteered *why* the old address existed to be linked at all, and it
reframes a whole category of dead privacy mailboxes:

> "Hard part I built the portal for self service, probably was one of the
> earliest ones following CA CCPA, but some privacy removal sites would send
> tens of thousands of emails (sometimes with pdfs) to delist which would
> overload mail server, so retired the old email address which was originally
> just for CA Coppa."

Read that again from the consumer's side. A small broker set up a CCPA mailbox
early — earlier than it had to. Paid removal services then pointed automated
senders at it, tens of thousands of messages, some with PDF attachments, until
the mail server fell over. The broker retired the address and moved everything
to a self-service portal.

**So the dead mailbox was not neglect and not evasion. It was load-shedding.**

**Why this matters for diagnosis.** A hard bounce on a published privacy address
looks the same whoever caused it. Up to this point I had been reading dead
privacy mailboxes as one of three things: abandonment, a company that no longer
exists, or deliberate obstruction — a channel published for the look of it and
quietly unplugged. There is a fourth cause, and it is the opposite of the third:
*a channel that worked, was used at industrial volume by intermediaries acting
for consumers, and was closed under the weight of that*.

I cannot tell these apart from outside, and neither can anyone else. That is the
silent failure. But it changes what to do about it:

- **Do not open with an accusation about the dead address.** "Your published
  privacy contact bounces, which I assume is deliberate" is a bad opening and
  may well be false. Report it as a fault — see §66 — and let the reason come
  back on its own. It did here, unprompted, along with a same-morning fix.
- **Prefer the portal when one exists**, even though a portal is more work than
  an email. The operator's own reason for preferring it is legitimate: a form is
  authenticated-ish, structured, and rate-limitable, and it does not collapse
  under a vendor's send queue. A portal is not automatically a dark pattern.
- **Treat a "retired" address differently from an abandoned one.** If the policy
  text and the link disagree, one of them is usually the survivor of exactly
  this kind of migration. Try the one in the visible text, not the one in the
  href.

**The uncomfortable second-order point.** The bulk removal services doing this
are acting on behalf of consumers, and one of them may well be acting for the
person reading this. Their volume closed a working channel for everyone who
would rather write one careful letter. This is not an argument against those
services — most people have no other realistic route — but it is a reason for
individual requesters to behave unlike them: one message, addressed, specific,
no attachments, no retries on a timer. The channel you are using stays open
partly because few people use it the way a vendor would.

**What the operator actually wants.** Also unprompted:

> "I understand the burden for a user and would prefer a single site to
> unsubscribe from all."

Which is California's DELETE Act (SB 362) and its DROP platform — one consumer
submission, brokers registered in California pull the list on a cycle, and the
suppression is standing rather than point-in-time. Telling a cooperative broker
this is worth doing: it is the thing that ends the volume problem for them and
the letter-writing problem for everyone else, and a broker who does not know it
exists cannot opt into it early. Give something back to the ones who answer
properly. It costs a paragraph.

**Related:** §64, §65, §66, §68, §72.

---

## §75 Thirteen privacy addresses, none of them yours

LiveRamp's privacy pages publish, between them:

`privacy.ar@`, `privacy.be@`, `privacy.br@`, `privacy.de@`, `privacy.es@`,
`privacy.it@`, `privacy.nl@`, `privacy.no@`, `privacy.pl@`, `privacy.ro@`,
`privacy.se@`, `ukprivacy@`, and `cil@` (the French CNIL contact).

Thirteen addresses. Every one of them is a real, monitored privacy mailbox
staffed by people whose job is to answer exactly this kind of letter. Not one of
them is unqualified, and not one of them is the United States.

**Why this is a silent failure rather than an inconvenience.** A letter to
`privacy.ro@` is not bounced and is not refused. It arrives at a desk with no
authority over the requester's records, which forwards it, or closes it, or
answers about the wrong legal regime — and every one of those outcomes reads,
from the requester's inbox, as the same thing: nothing came back. The address
was published, the mail was delivered, the tracker says `submitted`. The failure
is invisible at both ends.

It also inverts the usual worry. The normal fear about a scraped address is that
it is stale or fake. Here every candidate is live and correct; the defect is
*jurisdictional scope*, which no reachability check can see. `dig`, an SMTP
probe and a delivery receipt all pass.

**How the tooling gets this wrong.** `verify_emails.py` ranks addresses by what
the local-part signals — `privacy` outranks `support` outranks `info`. Every one
of those thirteen contains `privacy` and ranks identically, so the pick fell to
set iteration order, and the first run proposed the Argentinian desk, the second
the German one, the third the UK one, on identical input. A ranking with a tie
it cannot break is a random choice wearing a justification.

**The fix, in two parts.**

1. *Break the tie toward the general address.* At equal rank, prefer the shorter
   local-part: `privacy@` beats `privacy.de@` beats `emea.privacy.dpo@`. The
   unqualified form is the general one almost by construction.
2. *Detect the case where there is no general address at all,* and say so rather
   than silently picking a country. Implemented as `region_of()`, which
   subtracts the intent tokens and asks whether what remains is a region:
   `ukprivacy` − `privacy` = `uk`; `americas.dpo` − `dpo` = `americas`; plain
   `privacy` leaves nothing. Subtracting beats pattern-matching here — a regex
   for a trailing country code reads `privacyadmin` as the Indian privacy desk.

When every rights-shaped address on a site carries a region and none matches the
requester's, the verdict is `DISCOVERED_REGIONAL`: the address is still recorded,
because a wrong desk beats no desk, but it is flagged rather than called
verified.

**What to do in the letter.** Name the problem in the first paragraph instead of
hoping. Being explicit converts a misroute into a routing request, which is
something a regional desk can actually action:

> I am writing to your [region] privacy contact because it is the only privacy
> address published on your site. I am a United States resident and my request
> is made under US state law, so I expect this is the wrong desk. If there is a
> US or global privacy contact, please forward this and tell me where it went —
> or reply with the address and I will write there directly.

**Do not read the absence as evasion.** A company with thirteen European privacy
contacts and no American one is far more likely to have built its privacy
function around GDPR, where naming a per-country contact is ordinary practice,
than to be hiding from CCPA. The correct inference is about org structure, not
motive. Ask for the routing.

**Status handling.** `submitted`, with the region recorded in the note. If the
regional desk forwards it, the reply comes from the right one and the note
becomes the audit trail for how it got there.

**Related:** §64, §65, §68, §72, §74.

---

## §76 A guessed domain, then an address scraped off it: two derivations, one confident wrong answer

`resolve_optery_domains.py` turns a broker slug into a domain by deriving
candidates and requiring each to resolve and to serve a page mentioning the
slug's distinctive words. `verify_emails.py` then reads an address off whatever
that domain serves. Each step is checked. Neither step can check the other, and
the second one launders the first one's mistake into something that looks
verified.

Two cases, both major background-screening companies:

**First Advantage.** Registry domain `firstadvantage.com`. It resolves, serves a
page, and passes every check — because it redirects to `erafirst.com`, **ERA
First Advantage Realty**, a real-estate brokerage with no connection to First
Advantage Corporation. The address sweep read that site and proposed
`support@moxiworks.com` — MoxiWorks, a real-estate software vendor — as First
Advantage's privacy contact. Two independent derivations, both internally valid,
producing a confident route to a company three steps removed from the target.
First Advantage Corporation is at `fadv.com`, which publishes nothing at all.

**HireRight.** Registry domain `hireright.io`. Live site, resolves, serves
pages, publishes `support@hireright.io`. The real HireRight LLC is
`hireright.com`, and it publishes eight addresses including
`hirerightprivacy@` and `dpo@`. The `.io` was never theirs.

**Why this is worse than a wasted send.** These letters carry a complete
identifier set: every prior address, every prior telephone number, a date of
birth, a dozen email addresses. Mailing that to a company that is not the broker
is a disclosure of personal data *caused by the removal effort*. It is the only
failure mode in this file that leaves the requester worse off than having done
nothing, and it arrives wearing an `email_verified: true` flag.

**The structural point.** A derived value used as the input to another
derivation needs a check that does not come from the same chain. Both scripts
verify their own step honestly; neither is positioned to notice that the thing
it was handed is wrong. Confidence multiplied along a chain does not survive the
first bad link, but the *appearance* of confidence does.

**The signal that catches most of it.** If a site publishes **no address on the
broker's own domain**, something is going on, and it is one of two things:

- an acquisition or rebrand, where the parent's privacy desk is the correct and
  frequently better route — CoreLogic → Cotality, Aberdeen → Spiceworks,
  FindLaw → Internet Brands, Intentgine → PharosIQ;
- a wrong domain, where the address belongs to a stranger — `datalead.io`
  serving `hello@fruits.co`, `firstadvantage.com` serving MoxiWorks.

These are indistinguishable from outside, so the verdict `DISCOVERED_OFFDOMAIN`
records the address (the acquisition case is common and the lead is worth
keeping) but never marks it verified, and `queue_batch.py` holds it out of the
send queue until a human confirms the corporate relationship. Nineteen addresses
from one sweep landed in that state.

**What must not be done here is quietly drop them.** A queue that silently
excludes work reads as "nothing left to do" — the same illusion that hid 304
routable brokers behind "0 brokers still to contact by email". The hold prints
the count and the ids every time it runs.

**A narrow exception, and only a narrow one.** Some off-domain addresses are
plainly the same company under a different legal or TLD form: `scribdinc.com`
publishing `privacy@scribd.com`, `salesintel.com` publishing
`support@salesintel.io`. `same_entity()` clears those by stripping corporate
noise words (`inc`, `group`, `holdings`, `media`) and comparing what is left.
It is deliberately unable to detect acquisitions — inferring a corporate
relationship from a name is exactly the kind of plausible reasoning §66 was
written about. A shared stem is evidence. A shared industry is not.

**Prevention.** Where a slug-derived domain and a curated domain disagree, the
curated one wins — that rule already exists. What was missing is the case where
there is no curated value at all and the derived one is simply wrong. The tell
is cheap to check by hand and expensive to miss: **follow the redirect and read
the company name.** `firstadvantage.com` announces itself as a realty firm in
the first line of its own homepage.

**Related:** §64, §65, §66, §75.

---

## §77 The identifier and the mailbox are the same field, so the record outlives the access to it

Growbots' opt-out form refuses public-domain addresses:

> *"we are not able to identify a person by public domain email addresses such as
> '@gmail.com' or '@yahoo.com'. For this reason please use your professional
> email here."*

Reasonable: a personal webmail address does not identify anyone in a B2B contact
database. Then, having been given the professional address, the form emails the
confirmation link **to that same address**. Also reasonable, taken alone.

Together they can only be satisfied by someone who still controls the mailbox
their record was built around. An institutional address that has since been
closed is simultaneously the only key that can find the record and the only
channel that can confirm the request. The opt-out submits, says something
reassuring, and is permanently unverifiable.

**The population this excludes is the population that most needs the form.** A
stale B2B record is stale *because* the role ended. The people with the strongest
reason to opt out — left the employer, left the university, changed careers — are
precisely the ones who can no longer receive mail at the address the broker
indexed them under. The form serves current employees, who are the least likely
to be looking for it.

Leadership Connect fails the same way from the other direction. Their opt-out
returned a negative scoped to a single personal address; the obvious next step
was to re-run it with the institutional one, since a leadership directory keys to
work identity. But their confirmation link also goes to whatever address is
typed, so a second address is only testable by someone who can read its mail.
The right key is unusable for the same reason it is the right key.

**The general shape.** Wherever a broker uses one field as *both* the record key
*and* the proof of reachability, everyone whose relationship to that identifier
has ended is locked out — and locked out silently, because the form's success
message is issued at submission, before the link is sent.

**Ask for them to be separated.** They do not have to be the same string, and
saying so is a one-line fix a support desk can act on:

> Key the suppression to the professional address, and send the confirmation to a
> separate contact address I nominate. The identifier and the proof of
> reachability do not have to be the same field.

**What to do meanwhile.** Take it to email and ask for manual completion. State
that the mailbox is closed and why, and ask them either to honour the submitted
request without the round trip or to re-issue the confirmation elsewhere. This is
one of the few situations where a support desk can straightforwardly help and has
no reason not to — nothing about it is adversarial, and the requester is not
asking for an exception to a rule, only for two rules to stop colliding.

**Operational rule that came out of this.** Before staging any form, establish
**where its confirmation goes**, not merely which address it searches. A dead
mailbox in the identifier list is harmless and useful — it is still a correct
identity assertion and the best join key for workforce and B2B datasets. A dead
mailbox in the *confirmation* field voids the request while every status
indicator on both sides reads `submitted`. Recorded in the profile notes so a
later pass cannot make the same substitution.

**Status handling.** Not `submitted`. The request does not exist until confirmed,
which is §1 of this file. Where a human could rescue it, it belongs in the
handoff queue; where no click can rescue it, take it off that queue entirely
rather than leaving a permanent no-op in a list of things a person is asked to
do.

**Related:** §1, §64, §75.

---

## §78 The corporate family is a sworn filing, and nobody reads it that way

Everything else in this project is inferred. Optery's list is a competitor's
research. Domains are derived from slugs. Contact addresses are scraped off
privacy pages. Sibling relationships are argued from shared nameservers and, in
§70, from a shared Zendesk counter.

California requires data brokers to register annually and to publish a primary
contact email address. That is not an inference — it is a legal filing with a
statutory contact, and it had never been imported here. Four files
(2020–2023 under the DOJ, then 2024, 2025 and 2026 under the CPPA) hold **942
distinct registrants**, of which **517 were entirely absent** from a registry
built from every other source combined. Every one of the new ones arrived with a
contact address already attached.

The provenance ranking that follows from this:

    ca_data_broker_registry  >  privacy_policy  >  derived_from_optery_slug

A scraped address is one somebody left on a page. A registry address is the one
the company nominated to receive exactly this kind of letter.

**But the list is the smaller half of what the registry is for.**

### Registrants grouped by contact address are corporate families

The sibling problem is hard from outside because nothing on four sites says they
share an index. Inside a filing, the family declares itself: the entities file
under **one contact address**.

> **BeenVerified, Inc.** registered with `privacy@moneybot5000.com`.

Nothing on either site connects them. I had been corresponding with MoneyBot5000
as an unrelated broker for days. The filing says otherwise, in a document signed
under penalty of perjury.

Grouping the 942 registrants by the domain of their contact address yields **99
families covering 226 filings**. Some are unsurprising once seen and impossible
to guess beforehand:

| Contact domain | Filings | What it turns out to be |
|---|---|---|
| `equifax.com` | 7 | Equifax, The Work Number, PayNet, Ansonia Credit Data, Austin Consolidated Holdings |
| `altrata.com` | 6 | Altrata, WealthEngine, Wealth-X, RelSci, BoardEx |
| `ignitevisibility.com` | 5 | EverConnect trading as 33 Mile Radius, Best Pick Reports, Keyword Connects, Remodeling.com, Five Star Rated |
| `alescodata.com` | 3 | Alesco Data, Response Solutions, Statlistics |

It also confirms, from the state's own records, the optOutLight family this
project worked out the hard way: `peoplesearcher.com`, `checksecrets.com`,
`weinform.org` and `privatereports.com` each file for several brands at once.

**This evidence is stronger than anything in §40 or §70.** A shared nameserver is
suggestive. A shared ticket counter is close to conclusive. A shared statutory
contact address in a sworn annual filing is the company saying so.

### The name field is a brand list

Registrants routinely put their whole portfolio in the name cell:

> *"Private Reports, Mugshot Look, Public Searcher"*
> *"Checksecrets, PeopleSearchUSA, inmate searcher, Sealed Records"*
> *"Alesco Data LLC; Response Solutions LLC; Statlistics"*

The website cell does it too — `weinform.org--www.truthrecord.org` is two sites
in one field. Splitting both surfaced **443 brand names that appear in no broker
list**.

**Those are leads, not brokers, and the distinction is load-bearing.** They are
written to `data/broker_leads.json` and go no further until each has a domain and
a contact address. Importing a name with no route would recreate exactly the
condition that left 304 registry entries unroutable while the queue reported
nothing left to do — see §76.

### Deregistration is a signal, not a deletion

A company that filed in 2024 and not in 2026 has been acquired, wound up, or
simply not filed — and the third case is the interesting one, because the
obligation did not lapse with the paperwork. So every year a registrant appears
in is recorded on the row, and nobody is dropped for being absent from the newest
file. A stale contact address is worth trying; an unexamined absence is worth
noticing.

### What is still unmined

California is the largest but not the only registry. **Vermont, Texas and Oregon**
also require registration and publish their lists, and the overlap is partial —
a broker with no California nexus can appear in Vermont and nowhere else. Same
importer, different column names.

**Related:** §40, §67, §70, §74, §76.

---

## §79 A verification link that works and tells you nothing

ROR Partners' OneTrust request needed an emailed confirmation click. Fetching the
link with a plain HTTP fetch returned a page whose entire readable content was
the words "Trust Center Portal" — no confirmation text, no error, no reference
number. Nothing to record and no way to tell whether the request had been
verified or not.

Opening the same link in a real browser showed a green tick and:

> *"Your request is confirmed! We will review your request and contact you
> shortly."*

**The portal is a JavaScript application.** The fetch retrieved the shell before
the app rendered anything into it. The verification very likely *did* fire on
that first fetch — the browser landed on `.../verify/verifySuccess/...` — but
that is an inference, and from the fetch result alone the two possibilities
(verified silently, or not verified at all) are indistinguishable.

**Why this is a silent failure and not merely an inconvenience.** §1 of this file
is that an unconfirmed request does not exist. The whole point of clicking the
link is to move a request from "does not exist" to "exists", and this is a class
of link where the tool used to click it **cannot report which state resulted**. A
pass that fetched the URL, saw no error, and marked the broker `submitted` would
be recording an outcome it never observed.

**Rule.** A verification link whose fetch returns no confirmation text is
**unverified**, not verified. Re-open it in a real browser and read the page
before recording anything. The cost is one browser tab; the cost of the
alternative is a request that silently never existed, discovered months later
when the listing is still there.

**Tell for this shape:** the fetched page has a title but effectively no body,
or the body is a bare product name. Any OneTrust, Ketch, DataGrail or similar
`my.<vendor>.com` portal path is a candidate.

**Related:** §1, §64.

---

## §80 One mailbox, several rows, and a second letter that undoes the first

Importing the state registrations added 517 brokers, and some of them are the
same company twice. "Alliant" and "Alliant Cooperative Data Solutions LLC" are
one business on one mailbox — `compliance@alliantdata.com` — which had **already
confirmed** a deletion under reference A6PP4DHC2W. The queue was about to write
to it again as a fresh first contact.

A sweep for rows sharing a contact address found **37 brokers queued behind an
address that already has an open thread**. Among them: `ansonia_credit_data` and
`austin_consolidated`, both behind `usprivacy@equifax.com`, which the Equifax
letter had *explicitly asked to treat as covering those entities*. Writing again
would have contradicted the letter already sent.

**Why a duplicate letter is worse than a wasted one.** It is not a free retry:

- To the desk it reads as either not having read their reply, or as pressure. The
  technique in `_DEFLECTIONS.md` — pre-accept the unflattering answer, make the
  honest one-line reply cheap — depends entirely on the sender appearing to read
  what comes back. A second identical request is the clearest possible signal
  that nobody did.
- It spends a slot from the daily cap on a broker already handled.
- Where the first thread produced a confirmation, the second reopens a settled
  matter and invites it to be re-decided.

**Fix.** `queue_batch.py` now skips any broker whose contact address already
belongs to a broker in a non-pending state, and prints what it held and why. The
earlier thread is the live one; a sibling discovered later should be raised
*inside* it — "your registration also lists X, does this cover them?" — rather
than opened as a new request.

### Two classes, and only one is a duplicate

The same sweep produced 77 name-stem matches, and most were not duplicates at
all:

| Pattern | Example | Treatment |
|---|---|---|
| One company, two rows | `alliant` / `alliant_cooperative_data_solutions` | **Duplicate.** One thread. |
| One operator, genuinely separate sites | 50+ `*courtrecords.us` state sites behind one contact | **Not duplicates.** Separate rows are correct; one letter, scoped to all. |
| Brand-list registration vs a tracked brand | `stirista` / the Stirista row naming 13 brands | **Not a duplicate.** The brand-list row is the *family* record — see `mississippi_tornado_alley.md`. |

**And a bug worth recording, because it is the kind that looks like a result.**
The stem matcher used raw substring containment, which made `kansas` a match for
`arkansas` and `virginia` a match for `westvirginia` — different states,
different sites, reported as the same company. A matcher whose false positives
are *plausible* is more dangerous than one that misses, because the output reads
as a finding. Compare §76: two honest derivations producing a confident wrong
answer.

**Related:** §40, §76, §78.


---

## §81 Six unrelated brokers, one redirect service, and a check that would have hidden them

§80 stopped the queue writing twice to one contact address. It did not stop the
other shape: **one company registered twice, under two domains and two contacts.**
`app_science` (appscience.inc, `privacy@appscience.inc`) and `appscience`
(appsci.io, `privacy@appsci.io`) share nothing matchable — and both redirect to
`www.appscience.ai`. A letter had already gone to the first when the second came
up in the queue.

So `find_duplicate_domains.py` resolves every registry domain and groups rows by
the host they actually land on after redirects. Across 1,369 domains it grouped
**96 rows**, and most were right: `alliant_cooperative_data_solutions` behind
`alliant`, `iqvia_digital` behind `iqvia`, four Deep Sync acquisitions behind
`deep_sync`, `terminus` behind `demandscience`.

**And it was wrong about ten of them, in the direction that costs the most.**

| Landing host | Rows grouped | What it actually was |
|---|---|---|
| `safebrowse.io` | 6 | A redirect service none of them owns |
| `accounts.google.com` | 2 | A sign-in wall |
| `audiense.com` | 2 | Unrelated landing |
| `gbg.com`, `kalibrate.com` | 2 | Parent-company sites |

Six unrelated brokers — forager.ai, malvern media, pickmedicare, reachdata,
ventiveiq and one more — were grouped because all six resolve to `safebrowse.io`.
Marked as duplicates, every one of them would have been **silently withheld from
the send queue**. That is the asymmetry to design around: **a duplicate letter is
embarrassing and visible; a suppressed one is invisible and permanent.** Nothing
in the tracker would ever have shown those six as skipped.

**The fix is a rule, not a blocklist.** Enumerating parking services and sign-in
walls only covers the ones already encountered. Instead the landing host must be
**claimed**: at least one member's own registry domain must be the host exactly,
or share its second-level label. `deepsync.com` groups four rows and is claimed
by `deep_sync`; `mtalley.zendesk.com` groups two and is one member's literal
domain; `safebrowse.io` is claimed by nobody, so the group is reported and
skipped rather than acted on.

**The rule deliberately errs toward sending.** It also rejected `gbg.com`
(GBG plc really did acquire both Acuant and IDology) and `kalibrate.com`. Those
are genuine relationships the guard now misses, and the consequence is at worst
two letters to one corporate group — which the recipient can say so about. That
trade is the right way round and was chosen deliberately, not conceded.

**83 rows now carry `duplicate_of`** and are held out of the queue, which fell
from 520 to 470. Nothing is deleted: a second registration is a real filing and
its contact may be the better route, so the row stays and points at the live
thread.

**General lesson.** A deduplication check is a suppression mechanism wearing a
tidiness costume. Before adding one, ask what happens when it fires wrongly — and
if the answer is "work silently disappears", it needs a positive test for
inclusion rather than a negative list of exclusions.

**Related:** §76, §78, §80.


---

## §82 The sample addresses on a marketing page

Scraping a broker's site for a contact address turns up whatever is on it, and on
a B2B vendor's site a lot of what is on it **is not a real address at all**.

Cloudlead's pages yielded five:

| Address | What it is |
|---|---|
| `support@cloudlead.co` | Published support address — **dead**, 550 5.1.1 |
| `support@cloudlead.io` | Published support address — **dead**, domain has no MX |
| `hello@cloudlead.co` | The only live candidate |
| `john@company.com` | A **placeholder** in a product screenshot |
| `[named individual]@meridianops.com` | A **sample record** in a demo of their data |

The last two are the interesting ones. A company that sells contact data
demonstrates the product by showing contact data, so its marketing pages are
full of realistic-looking addresses at realistic-looking companies that belong
to nobody — or worse, to somebody uninvolved.

`verify_emails.py` already refuses to record a named individual's address as a
broker contact (`is_role_address`), and that rule caught both here: `john@` and
`r.richards@` are person-shaped, not role-shaped, so neither was ever proposed.
The rule was written to stop publishing a real person's work address in a public
registry. It turns out to catch demo data for the same reason — **both are cases
where the local-part is a human name rather than a function**, and neither is a
route to the company.

**Do not relax that rule to fill a gap.** When a broker publishes no role
address, the temptation is to take the person-shaped one that is there. That is
exactly when it is most likely to be a placeholder.

### The bounce is the more useful finding

`support@cloudlead.co` returned `550 5.1.1` in seconds, while the domain
publishes healthy Google MX records. Per §65 that pair means: **the domain is
fine, the mailbox is not there.** Not a dead company, not a policy rejection —
an address published on their own website that was never provisioned or has been
removed.

That is worth reporting to them as a fault, because unlike the requester they can
fix it, and every person who reads their site and writes to the address on it is
currently reaching nobody and never learning that.

**Operationally:** on a hard 5.1.1, do not mark the broker `unreachable`. Check
whether the *domain* has MX. If it does, there is a live mail system and the job
is to find the mailbox that exists — `hello@`, `info@`, `privacy@`, or a named
contact from a state registration filing. `unreachable` is only for a domain with
nowhere to deliver at all.

**Related:** §64, §65, §74.


---

## §83 The registered contact that is not a privacy contact

Altair Data Resources declined a request sent to the address **named in their own
California data broker registration**:

> *"This email address is intended solely for direct business communications and
> is not monitored for opt-out or privacy-related requests. As such, we are
> unable to process your submission because it was not submitted through one of
> our authorized request channels."*

They cited CCPA Regulations §999.312(e)(2) and directed the request to a Jira
Service Management portal, which turned out to be a proper one with separate
forms for individuals, authorised agents, corrections and access.

**The regulation citation is roughly fair.** That provision lets a business
either treat an off-channel request as validly submitted *or* direct the
requester to the correct method — it does not permit simply refusing. They took
the second option, which is what the rule contemplates. Do not argue this point;
it is a losing argument and it spends credibility.

**But the underlying fact is worth recording**, because it undermines an
assumption running through `_FAMILIES.md` and the whole registry import: **the
statutory contact address is not necessarily a privacy contact.**

The state registration exists so consumers can find where to send exactly this
kind of request. A registrant naming a business-development or sales mailbox —
one it will later say is "not monitored for privacy-related requests" — has
satisfied the form while defeating its purpose. Every consumer who does the
correct thing, looks up the registration, and writes to the address in it, gets
turned away.

### What this changes operationally

- **A registry-sourced address is a strong lead, not a guaranteed route.** It
  still outranks a scraped address, because a company nominated it under a legal
  obligation. But `email_verified_by: ca_data_broker_registry` should not be read
  as "this address accepts privacy mail".
- **Expect the redirect and do not treat it as a refusal.** Status is
  `manual_required` or `submitted` depending on what the redirect leads to —
  never `failed`. Altair's portal is better than their email would have been.
- **Say in the letter that you used the registered contact**, as these letters
  already do: *"I am writing to the contact nominated in your California data
  broker registration; if privacy requests are handled by someone else, I would
  be grateful if you would forward this rather than return it."* It costs a
  sentence, it makes the redirect polite rather than adversarial, and where a
  company *does* forward internally it saves a full round trip. Altair's reply
  came from a different person than the one addressed, so an internal forward did
  happen even though the outcome was a redirect.

### The related trap: pick the right form

Altair's portal offers five forms, and the second one in the list is
**Authorized Agent**. That is not the consumer's form. Submitting on your own
behalf through an agent form is a false statement about the capacity in which
you are acting, and the individual form contains an explicit affirmation that you
are *not* acting as an agent. Read the list before clicking; the ordering is not
a guide.

**Related:** §71, §78; `_DEFLECTIONS.md` §45, §46.


---

## §84 The per-record form that trips its own bot protection

Sync.me's removal form takes **one telephone number at a time**. This requester
has twelve, so a complete removal means twelve submissions of the same name and
email with a different number in one field.

Three went through. On the fourth, Cloudflare escalated from a passive check to
an interactive *"Verify you are human"* challenge.

**Nothing malfunctioned.** Three near-identical submissions in a few minutes look
automated to a bot detector — because structurally they *are* the same request
repeated, which is exactly what the form's design requires. The honest way to use
it is the thing that trips it.

**The people this excludes are the people who need it most.** A caller-ID
directory's stale entries cluster on numbers someone stopped using years ago. So
the requester with the most entries to remove is the one with the most numbers,
and therefore the one most likely to be stopped partway through and left with a
partial removal they cannot see the shape of.

### What to do

1. **Stop at the challenge.** Do not solve it — hard rule — and do not slow down
   and retry to sneak under the threshold. That is working around an anti-bot
   control, which is the same act however gently it is done.
2. **Count what landed.** Three submitted, nine not. A partial removal recorded
   as complete is worse than no removal, because it stops anyone looking again.
3. **Send the remainder by email, and say why.** The bounce back to email is not
   a failure — it reaches a human who can process all nine at once, and it
   carries the questions no per-number form can express.
4. **Report the design honestly, as a user rather than a complainant.** A single
   multi-number field, or an "add another number" control, fixes it completely
   and *reduces* their abuse-detection load. That framing gets read; an
   accusation does not.

### The general pattern

**A form scoped to one identifier plus rate-based bot protection equals a cap on
how much of yourself you can remove.** Neither component is objectionable alone.
The interaction is, and nobody designed it — which is why it is worth telling
them rather than routing around it.

Watch for this wherever a removal form takes a single email, phone number or
address and the subject has many: per-number opt-outs at caller-ID and
reverse-lookup sites, per-address forms at property data brokers, per-email forms
at list businesses.

### The same shape at a postal broker, and it is worse there

Altair's removal form has **one address field**. Their completion notice then
says, accurately:

> *"Data removed is specific to the name and mailing address provided... An
> additional request must be submitted if the name and/or address changes."*

So a form submission covers **one address out of sixteen** — and the fifteen
omitted are the ones that matter most. A consumer marketing file is built largely
from addresses a person no longer lives at, and a change-of-address append is
precisely the mechanism by which an old record follows someone to a new house.

This is more dangerous than the Sync.me case because **the confirmation is
correct**. Nothing in it is misleading; the scope limitation is stated outright.
A requester who skims it reads "Completed" and stops, having cleared a sixteenth
of the surface. §40's scoped-confirmation problem, arriving through a form field
rather than a hostname.

**Ask once in the ticket rather than submitting fifteen more forms.** Jira
Service Management tickets accept email replies, so the prior addresses can go
back on the same thread — one request instead of sixteen, and it avoids the
rate-based bot problem above entirely.

**Related:** §1, §40, §77; `_DEFLECTIONS.md` §45.


---

## §85 The registered contact that answers "this inbox is not monitored"

§83 covered a company declining a request sent to its own registered contact and
**directing the requester elsewhere**. This is the version with no elsewhere.

Experian's California data broker registrations nominate `ca_drop_fsd@` for
Experian Information Solutions and `ca_drop_audigent@` for Predictive Pop
(Audigent). A request to the second auto-replied:

> *"This inbox is not monitored and cannot process or respond to requests.
> Messages sent to this inbox will not be reviewed or fulfilled."*

No alternative address. No portal. Nothing.

The first had received a full request three days earlier and produced no reply of
any kind — almost certainly the same condition, silently.

### The likely innocent explanation, which should be stated first

The `ca_drop_` prefix suggests these mailboxes exist to receive **batch deletion
lists from California's DROP platform** under the DELETE Act, not individual
consumer mail. If so they are working exactly as designed for their actual
purpose, and nobody did anything wrong in operating them that way.

**Say that in the letter.** It is probably true, it costs nothing, and a fault
report that begins by conceding the benign reading is far likelier to be acted on
than one that begins by alleging obstruction.

### Why it is still a real failure

The registration field is the **published consumer contact**. A person who does
the diligent thing — looks the company up in the state's own registry rather than
guessing — is routed to an address that announces it will not act, and is given
nowhere else to go. The more correctly the consumer behaves, the worse the
outcome.

And the silent variant is worse than the auto-replying one. `ca_drop_audigent@`
at least *told* me. `ca_drop_fsd@` simply consumed a complete request and said
nothing, and the tracker read `submitted` for three days.

### What to do

1. **Find a live address on the company's own site** and resend there. Experian
   publishes `optout@experian.com`; that is where both requests went.
2. **Write one letter covering both entities**, quoting the auto-reply verbatim
   and asking for three things: route the stalled request, give the correct
   channel, and consider whether the registration or the auto-reply should be
   changed. The third is the one only they can do — *"a single added sentence,
   'for individual consumer requests please use X', would resolve it entirely."*
3. **Restate the substance briefly** so nothing is lost in the routing. A
   forwarded complaint about a mailbox is easy to close; a forwarded complaint
   that still contains the actual request is not.
4. **Do not mark the broker `unreachable`.** The company is plainly reachable —
   one specific mailbox is not a channel. Status stays `submitted` against the
   new address.

### The registry consequence

`email_verified_by: ca_data_broker_registry` has been the strongest provenance in
this project, on the reasoning that a company nominated the address under a legal
obligation. Between this and §83, that needs qualifying: **a registered contact is
a legally nominated address, not a demonstrated working consumer channel.** Both
affected rows now carry `registry_verified_unmonitored` and point at the live
address instead.

### What to do when the filed contact is a person, not a desk

A large share of registry filings publish an individual's work address — a named
employee, a `dev@`, an `admin@`. Writing to one of those is not wrong; it is the
only contact the company has published, and off-channel submission is
contemplated by CCPA Reg §999.312(e)(2). But the letter arrives in the inbox of
someone who did not expect it and may have no idea what to do with it, and the
cheapest thing for them to do is nothing.

Opening the letter by saying **where the address came from and what you want done
if it is the wrong desk** costs three sentences and removes that excuse:

> *"I have used this address because it is the contact your company published in
> its data broker registration filing; if it is not the right desk, I would be
> grateful if you would forward this internally rather than discard it, and tell
> me where to write in future. If the filing is out of date, correcting it would
> spare the next person this step."*

It does three things at once: it explains an otherwise baffling email, it names
forwarding as the expected action rather than leaving the recipient to invent
one, and it asks for a correction that benefits everyone who writes after you.
The last clause matters — a stale filing is a defect the company can fix once,
and the person reading your email is often exactly the person who filed it.

**Related:** §83, §85.

### The good version of the same thing

Blackbaud's registered contact also refuses requests, but the refusal is
everything Experian's was not:

> *"This email address is intended for the handling of questions and complaints
> regarding Blackbaud's privacy practices and is not a mechanism for the
> submission of privacy rights requests... Your email to this inbox will not be
> considered a valid submission of a privacy rights request, and the recipients
> of emails to this address do not have the ability to action any such
> requests."*

It **names the limitation precisely**, says plainly that the request has not been
received, and **gives a working destination**. Nobody is left believing a request
is in flight when it is not.

That is the whole difference. Both mailboxes decline; one tells you and points
onward, the other consumes the letter or says only that it will not be read. When
reporting this class of fault to a company, Blackbaud's autoreply is the model to
point at — a single added sentence naming the real route converts a dead end into
a redirect.

**Also read such a page for what it does *not* restrict.** Blackbaud's form page
says fulfilment of **correction and access** is limited to states with a
comprehensive privacy law. It says no such thing about **deletion or opt-out of
sale** — so those are the two to ask for from a state without one. The scope of a
stated limitation is itself information.

**Related:** §64, §65, §78, §83; `_DEFLECTIONS.md` §45, §46.


---

## §86 A registered address is only as good as the typing

B.I Science (2009) Ltd registered `dpo@bisceince.com` with California. Their
actual domain is `biscience.com` — the `e` and `i` are transposed. The registered
domain publishes **no MX and no A record**; the real one runs Microsoft 365.

Nothing in the existing tooling caught it, and it is worth being precise about
why. The address is well-formed. The local-part `dpo@` is a near-perfect privacy
contact. The provenance is `ca_data_broker_registry`, which this project ranks as
the strongest signal it has. **Every quality check passed except the only one that
mattered: can anything be delivered there?**

§83 and §85 already qualified registry provenance — a nominated contact may be
the wrong desk, or an unmonitored batch mailbox. This adds the dumbest failure of
the three and possibly the most common: **the filing has a typo in it.** These
forms are typed by hand once a year.

### What makes it invisible

A domain with no mail records does not bounce immediately. The sending MTA cannot
distinguish "this zone does not exist" from "the far end is briefly down", so it
reports a **temporary delay** and retries for roughly 48 hours before the final
failure. For two days the tracker reads `submitted` and the inbox shows a
reassuring "Gmail will retry" notice. Same mechanism as §65, arriving through a
typo rather than a lapsed registration.

### The check, and what it found

`check_email_domains.py` asks the crude question before the clever one: does the
contact domain have an MX, or failing that an A record? One DNS lookup per
broker, 959 distinct domains, and it surfaced **15 undeliverable contact
addresses**.

Five were repairable typos where the broker's own domain was live:

| Registered | Actual |
|---|---|
| `dpo@bisceince.com` | `biscience.com` |
| `hello@adttrbution.com` | `adttribution.com` |
| `chad@idengine.ai` | `idengine.com` |
| `contact@join5x5.com` | `5x5data.com` / `5x5coop.com` |

The other ten had a dead contact domain **and** a dead company domain — no route
by mail at all. Those were marked `unreachable` without ever being written to,
which is the point: the check runs before the send, not after two days of silent
retries.

### The third verdict: a website with no mail server

A domain with **no MX but a live A record** is a distinct case, and folding it
into either answer is wrong.

RFC 5321 says a sender falls back to the A record when no MX exists, so such a
domain is not *formally* undeliverable. But in practice a company that runs a
website and no mail server has nothing listening on port 25 — and the sender does
not learn that quickly. It reports a **delivery delay** and retries for two days
first.

Observed exactly that way:

| Domain | What happened |
|---|---|
| `structure.ac` | Three days of delay notices, then a hard failure |
| `4-eyes.ai` | Two days of "Gmail will retry", then failure |
| `calibrant.com` | Site serving normally, no MX, delay notice |

So the checker reports these as **weak** rather than resolving them either way,
and does not rewrite them. The two possible errors are asymmetric: calling such a
domain deliverable wastes a send and two days of a false `submitted`, while
calling it dead could write off a broker whose mail genuinely does arrive via the
A record. Neither is cheap enough to guess at, so the tool surfaces the list and
stops.

**Eight addresses in the registry are currently in this state.** Verify before
spending a send — a single SMTP probe, or simply watching whether the first
letter delays, settles it.

### The rules that fall out

- **Check deliverability before spending a send.** It costs one DNS lookup and it
  is the cheapest check in the project.
- **Only suggest the broker's own domain if that domain can take mail.** Rewriting
  onto a second dead domain achieves nothing and looks like progress.
- **Never condemn on a failed lookup.** The checker returns `None` when `dig`
  itself fails, and those rows are skipped rather than marked dead — guessing
  "dead" is the expensive direction of this error.
- **Report the typo to the broker.** They can amend the filing; a consumer
  cannot. And the sentence that lands is not the complaint but the consequence:
  *every person who looks you up in the state registry reaches nobody, and does
  not find out for two days.*

**Related:** §64, §65, §83, §85.


---

## §87 The addresses that matched were the ones nobody would think to send

BDEX ran a twelve-address list and reported back:

> *"4 of 12 emails have associated BDEX data. Found: [gateway.net address],
> [hotmail variant], [iwon.com address], [att.net address]."*

**All four are dead.** `gateway.net` and `iwon.com` are long-defunct consumer
ISPs; the other two are abandoned webmail accounts. **Not one currently-used
address matched.**

This project has argued from the start that a request should list every
identifier a person has ever had. That was reasoning from how the industry works.
This is the first case where a broker ran the full list and reported per-address
results, and the argument turns out to be not merely right but *the whole thing*:

**A consumer who submits only their current email address gets a truthful "no
record found", and every record stays exactly where it is.**

### Why the dead ones are the ones that match

A marketing or identity record is created at the moment data is acquired, and it
keeps whatever identifiers were current then. Nobody goes back and refreshes a
2009 record with a 2026 address. So the older and more abandoned an identifier
is, the more likely it is to be the key on a record that still exists — and the
less likely the person is to think of it as theirs.

Defunct-ISP addresses are the extreme case: `gateway.net`, `iwon.com`,
`webtv.net`, `aol.com`, `juno.com`, `netzero.net`, `earthlink.net`. The provider
is gone, the mailbox is unreachable, and the string is still a live join key in
somebody's database.

### What follows operationally

- **Never let a requester trim the identifier list for brevity.** The instinct is
  to send the two addresses currently in use. That is the one selection
  guaranteed to miss.
- **A dead mailbox is a search key, not a contact address**, and the letter must
  say which — see §77. "Please search this, do not reply to it" is the whole
  distinction and it takes one sentence.
- **A null result on a short list is not evidence of anything.** When a broker
  reports nothing found, check what they were given before recording
  `not_found`. Several early letters in this project carried only four addresses;
  those negatives are weaker than the ones that followed.
- **Ask for per-identifier results.** "4 of 12, here they are" is checkable.
  "No records found" is not, and the two can describe the same search.

### Worth telling the broker

BDEX prompts for a single email address on its opt-out. Saying so is free and
lands as help rather than criticism:

> If BDEX ever wants to make its opt-out more effective without doing more work,
> prompting for prior addresses would do it.

**Related:** §51, §53, §77.

## §88 — The filing names a person, and the person has left

`lzepeda@agrgroupinc.com` bounced: *address not found*. So did
`privacy@bvdinfo.com`: `550 5.1.1`.

Both domains are perfectly healthy. `agrgroupinc.com` has valid Microsoft 365 MX
records. `bvdinfo.com` has valid Proofpoint MX records and an A record and a
working website. Every domain-level deliverability check we run passes on both.
The **mailbox** is what is dead, and nothing short of sending a message reveals
that.

This is a different failure from §86 (a typo in the filing) and from §85 (a
mailbox that answers to say it is not monitored). Here the filing was correct
when it was made and has since rotted, quietly, in a way no one is responsible
for noticing:

- the company registered as a data broker and gave a real contact;
- the contact was an **individual's work address**, not a role mailbox;
- that individual left, or the acquisition closed, and the mailbox was deleted;
- the filing was never amended;

### Re-measured, 2026-08-27: 146 of 1,185, and two more confirmations

An earlier count put person-shaped filings at 195 of 1,180. That number was built
with a prefix test and was wrong in a way worth recording, because the error is
instructive: it counted `askprivacy@acxiom.com`, `usprivacy@equifax.com`,
`priorityoptout@intelius.com` and `newsedgesupport@moodys.com` as people, purely
because their local parts did not *begin* with a known role word.

Re-run with a substring test — any role token anywhere in the local part
disqualifies — the figure is **146 of the 1,185 rows that have an email at all, or
12.3%**. The survivors are unmistakable: `shawn@`, `jenniferv@`, `troy@`,
`hkhan@`, `jo.bergstrom@`, `chad.brown@`, `richard.doone@`, `ben@`. One false
positive remains that I can see (`safety@cameo.com`), so read it as *about* 12%.

**Two incidents this week confirm the mechanism from the receiving end**, which the
original entry could only infer:

- **Ripple Effect Strategies** — the reply came from the person themselves: *"I am
  no longer working at Ripple Effect Strategies."* The mailbox still existed; the
  person was gone. A filing can rot without ever producing a bounce.
- **Samba TV** — the registry contact replied: *"You have reached an email of a
  Samba TV employee rather than the address provided for exercising your privacy
  rights: privacy@samba.tv."* The company had a role mailbox all along; the filing
  simply named someone else.

That second one matters most. It means a person-shaped filing is not always evidence
that no role mailbox exists — sometimes the right address is sitting there unfiled.
**Before treating a person-shaped contact as the only route, check the company's own
privacy page for a role address**, exactly as §111 says to do after a bounce.

**75 of the 146 have no status yet**, meaning we have not written to them. Those are
the ones where the choice is still open, and `contact_is_person` is now flagged in
the registry so the send path can see it.

### Acting on it: seven of the first twenty-two had a role address all along

Running `discover_contacts.py` — which reports an address only if it has a
recognised role prefix and only if the company published it — against the first
twenty-two of those 75 domains:

| registry contact | published role address |
|---|---|
| `[named individual]@fetchrewards.com` | `privacy@fetch.com` |
| `[named individual]@firstorion.com` | `privacy@firstorion.com` |
| `[named individual]@growinglibraries.com` | `privacyteam@growinglibraries.com` |
| `[named individual]@growthcode.io` | `privacy@growthcode.io` |
| `[named individual]@healthcare.com` | `privacy@healthcare.com` |
| `[named individual]@inmarket.com` | `privacy@inmarket.com` |
| `[named individual]@lightboxre.com` | `privacyinfo@lightboxre.com` |

**Seven of twenty-two, about a third.** Every one of them is a maintained mailbox
that outlives whoever currently sits behind the filed one, and every one was
discoverable in a single page fetch.

Note `fetch_rewards`: the filing gives `@fetchrewards.com`, the live address is
`@fetch.com`. The company changed domain and the filing did not follow — the same
staleness as §111's year-suffixed address, in a different field.

The person-shaped addresses are kept as `email_alt` rather than discarded. They were
correct once and may still work; they are just no longer the first choice.

**The rule, stated for reuse:** a person-shaped contact in a registry filing is a
*prompt to look*, not a route to use. Roughly a third of the time the company has a
role mailbox it simply never re-filed, and using it avoids both failure modes at
once — the filing that rotted when the person left, and writing an unrelated
individual's mailbox into a public repository.

### The full sweep: 27 of 75

The remaining 53 produced 20 more, so **27 of 75 person-shaped contacts — 36% — had
a published role address the registry did not have.** Eighteen were adopted directly;
two were held back (below).

Three of them are not staleness but different failures wearing the same clothes:

- **`the_swarm`** filed **`privcy@theswarm.com`**. The live address is
  `privacy@theswarm.com`. That is a **typo in the filing** — a missing letter — and
  it would have bounced forever while looking like an ordinary dead mailbox.
- **`fetch_rewards`** filed `@fetchrewards.com`; the live address is `@fetch.com`.
  The company changed domain and the filing did not follow.
- **`refinition`** filed `getrefined@` — a marketing address — where the privacy page
  publishes `optout@`. Not a person and not stale, just the wrong desk.

So "person-shaped" is really a proxy for *"nobody has revisited this field since it
was first typed"*, and once you look at that field properly you find every kind of
rot in it at once.

**Two were deliberately not adopted.** `stat_resource_group_llc_dba_statlistics`
points at `privacy@alesco.com` and `intentmacro` at `privacy@pharosiq.com` — both
role addresses on a **different company's domain**. Those are parents or rebrands,
which is a real finding, but promoting them on a page-scrape alone is the §89 error:
a shared or successor domain is a hypothesis, not a correction. They are recorded as
`email_alt` with `offdomain_needs_confirmation`, which is the category
`verify_emails.py` already maintains for exactly this.

The asymmetry is the same one this file keeps returning to. Adopting a wrong address
sends a stranger's mailbox a letter about someone else's data; leaving it unadopted
costs one extra look later.

### And sometimes the person is the company

Car Market Solutions LLC files `ben@carmarketsolutions.com`, which trips every
person-shaped test here. But the same address appears on **both** the 2024 and the
2025 filing, the company's registered address is a house in Naperville, and their
privacy page publishes no role mailbox at all.

That is not a contact that rotted. It is a small business where one person genuinely
is the privacy function, and re-filing the same address two years running is evidence
of maintenance rather than neglect.

So the heuristic needs its counter-case stated plainly: **person-shaped is a signal
about the filing, not a verdict about the company.** Before treating one as stale,
check whether it was re-filed — a contact that survives two registration cycles is
probably correct, and the right response to a delivery problem there is a different
channel, not a different address.

For this one the deferrals are on the receiving mail server, so the useful fallbacks
are the phone number and postal address on the same filing — both staged as a
decision for the user, since the project does not place calls.

**Related:** §111, §113.
- the domain still resolves, so the address still *looks* fine.

**How much of the corpus is exposed to this.** Of 1,180 brokers for which we hold
a contact address, **195 (17%) have a person-shaped local-part** — a
`first.last@`, an `flast@`, a bare given name. **181 of those 195 came straight
from the California registry filings.** Every one of them is a letter that will
be delivered to a specific human being's inbox for as long as that person works
there, and will bounce, silently and without recourse, the day after they leave.

### What follows from it

1. **A green deliverability check is not evidence the address works.**
   `check_email_domains.py` verifies domains and cannot do better; mailbox
   existence is not observable without sending. Do not let a clean domain report
   create false confidence about a person-addressed contact.
2. **A bounce on a person-shaped address is a lead, not a dead end.** The company
   is usually still there. Look for a role mailbox, a privacy page, or — see §89
   — a parent that now runs the domain's mail.
3. **Say where you got the address.** The three-sentence opener recorded under
   §83 asks the recipient to correct a stale filing. The person who reads it is
   frequently the person who filed it.
4. **Registries should require a role address.** A filing regime that accepts an
   individual's mailbox as the sole public contact is guaranteed to decay. Worth
   saying to a regulator; nothing a consumer can do about it directly.

**Related:** §83, §85, §86, §89.

## §89 — The mailbox is dead because the company was bought

`privacy@bvdinfo.com` bounced. Bureau van Dijk is a registered data broker with a
live website and a live product, so the bounce was surprising rather than
explanatory — until the MX records answered it:

```
bvdinfo.com   MX -> mxa-00520701.gslb.pphosted.com
moodys.com    MX -> mxa-00520701.gslb.pphosted.com
reis.com      MX -> mxa-00520701.gslb.pphosted.com
```

`00520701` is a **Proofpoint tenant identifier**. It is issued to one customer.
Three brand domains resolving to it is not a coincidence of vendor choice the way
"they both use Google Workspace" would be — it means one organisation runs the
mail for all three. Bureau van Dijk and Reis are Moody's. The BvD privacy mailbox
was decommissioned after the acquisition and the registry filing was never
updated.

So the bounce was not a dead end. It relocated the request: one letter went to
`privacy@moodys.com` naming all five registered entities in the group, explaining
where the relationship came from, and asking them to fix the stale filing.

### Mail-tenant fingerprinting as a family detector

`family_scan.py` groups brokers whose contact addresses share a **domain**. That
catches the obvious cases and misses the interesting one: a company that was
acquired, kept its own brand domain, and had its mail quietly re-pointed at the
parent. Different domain, different branding, different registry filing —
identical mail tenant.

`mx_family_scan.py` is the new pass. Across all 960 contact domains it returns
**two confirmed groups**, and the second one is why the method is trustworthy:

| tenant | domains | brokers |
|---|---|---|
| `proofpoint:00520701` | bvdinfo.com, moodys.com, reis.com | Bureau van Dijk, Moody's, Moody's Analytics, Reis, Acquire Media |
| `proofpoint:00143702` | beeswax.com, freewheel.com | Beeswax, FreeWheel |

**The second row is a control.** We already knew Beeswax is FreeWheel — but only
because a letter to Beeswax produced an acknowledgement from FreeWheel's Zendesk,
a company we had never written to (`_FAMILIES.md`, appendix five). That took a
sent letter and a lucky reply. The MX scan rediscovers the same fact from public
DNS, before writing to anyone. A method that independently reproduces a
known-true finding is worth keeping.

### Precision cost this nearly had

The first run of the scanner reported **twenty-odd** groups, and most were
garbage: SendGrid inbound, MailChannels, Zendesk pods, Mimecast's shared inbound
pool, a Network Solutions reseller, Trellix's shared filtering cloud. It cheerfully
declared Altrata and GBG one company because both use Mimecast.

Every one of those false positives was *plausible*, which is exactly the failure
mode the duplicate-domain sweep already taught us — that sweep grouped six
unrelated brokers because their opt-out pages all redirected through one
interstitial. So the scanner now reports two tiers and will not merge them:

- **CONFIRMED** — a provider-issued tenant identifier that is unique to one
  customer.
- **WEAK** — two domains merely sharing a mail host. Reported, never acted on
  alone. Both remaining weak groups are Google Workspace and Amazon SES, i.e.
  half the internet.

Yield is low: 2 groups from 960 domains. But it costs one DNS lookup per domain,
asks no one for anything, and works precisely on the acquisition case that every
other method misses.

**Related:** §78, §80, §88; `_FAMILIES.md`.

## §90 — The LinkedIn URL is the suppression key you can actually supply

This is the most useful thing found so far for the re-scrape problem, and it
arrived unprompted, inside a refusal.

DemandScience declined the request on B2B grounds — and then offered this:

> *"If you believe we may hold a professional profile for you under a corporate
> email address, wish to suppress a specific business domain, or would like us to
> **suppress your public LinkedIn profile URL**, please reply with those business
> details so we can add them to our internal suppression list."*

Take that offer every time it appears, and ask for it where it does not.

### Why it solves a problem nothing else does

A public LinkedIn profile is re-scraped continuously by dozens of B2B brokers.
Every deletion won from one of them is undone at the next crawl, silently, and the
person has no way of knowing. Deletion without a durable key against the *source*
is a treadmill.

The LinkedIn URL is the only identifier in this whole exercise that has all four
of the properties you need:

| property | LinkedIn URL | MAID / device ID | internal record key | email address |
|---|---|---|---|---|
| the consumer can supply it | **yes** | no | no | yes |
| stable over time | **yes** | no (resettable) | unknown | changes with jobs |
| it is the actual collection input | **yes** | sometimes | n/a | usually derived *from* it |
| verifiable by both sides | **yes** | no | no | partly |

Compare it to the MAID demand (`_DEFLECTIONS.md` §54): that asks for an identifier
the subject structurally cannot produce. The LinkedIn URL is its exact opposite —
an identifier the subject can produce trivially, which sits *upstream* of the
derived data rather than downstream of it.

**And it reaches records you could never name.** Kaspr admitted its held address
was *"generated by our own internal tool based on your work experience"*. A
suppression keyed to the profile URL catches whatever was derived from that
profile, including `first.last@employer` constructions the person has never owned
and could not have guessed. You cannot list what you do not know exists. You can
hand over the input it was made from.

### How to ask for it

Two qualifications, both worth stating explicitly, because a suppression entry
can be implemented in ways that do nothing:

1. **Durable and forward-looking** — applied against future *ingestion*, not only
   against the current database. Otherwise a re-crawl re-creates the record and
   the suppression was cosmetic.
2. **Exclude-only, never a match key.** Same question as the hashed email: the
   URL held to keep you out is a protection, the URL held to recognise you in an
   incoming feed is inventory. Ask which list it sits on. Do not object to it
   being retained — object to not being told.

Then ask the diagnostic question the offer invites: **do you construct or infer
business email addresses from name and employer, or only ingest collected ones?**
A plain yes or no is a complete answer, and either one is useful.

### Generalise it

Do not wait to be offered this. **Add the LinkedIn URL and an explicit
suppress-on-this-URL request to every B2B, recruiting, sales-intelligence and
professional-data letter.** It costs one line, it is the identifier those
businesses are actually keyed to, and it is the only lever that acts on the
re-scrape rather than on one downstream copy.

**Related:** §87; `_DEFLECTIONS.md` §54; the B2B prospecting and
recruiting/talent entries in `_CATEGORY_VARIANTS.md`.

## §91 — The checkable denial

Circana's reply is the best-shaped denial received in this project, and the shape
is worth copying into any request for a *good* answer:

> *"Circana generally doesn't have personal data. These are the cases in which
> Circana could have your personal data: 1. You used one of Circana's mobile apps,
> ReceiptPal or CoinOut; 2. You participated in a Circana-run consumer panel;
> 3. You signed up for a Circana email newsletter; 4. You were a Circana employee;
> or 5. You applied for a job with Circana. If you fall into 1 or more of the
> above, then I'm happy to help. If you don't fall into any of the above cases,
> then your request is complete."*

Contrast with a bare "no records found". That is **unfalsifiable** — the consumer
cannot tell a genuine null from a search run against the wrong key, and
`_SILENT_FAILURES.md` §87 shows how often the search *was* run against the wrong
key. An enumerated denial is **checkable**: it hands the determination back to the
person who actually knows the answer, and it can be audited against memory rather
than taken on faith.

It is also cheap for the company. Five bullet points, written once, resolve most
requests without a database lookup at all.

**But check what the enumeration leaves out**, because a list of direct
relationships is not the same as a list of data holdings. All five of Circana's
cases involve the consumer dealing with Circana. The registered-data-broker
business is about purchase data obtained from *retailers*, resolved to households
— a category in which the consumer has no relationship with Circana at all and
would appear in none of the five. Similarly, "a Circana-run consumer panel" may or
may not include panels run by IRI or NPD before the merger.

So the follow-up is short and specific: accept the enumeration, confirm you fall
outside it, and ask the two questions the enumeration does not answer. **Naming
the gap precisely is what distinguishes a useful follow-up from an argumentative
one** — and a company that answered this well the first time will usually answer a
precise second question too.

## §92 — A null MX is an MX record that means the opposite

`privacy@crawlbee.com` bounced. The domain looked healthy — it served an A record
and a website — and our own checker had passed it as deliverable. The MX lookup
explained it:

```
crawlbee.com   MX -> 0 .
```

That is a **null MX** (RFC 7505): a single record, priority 0, pointing at the
root. It is the domain owner stating explicitly, in DNS, **"this domain accepts no
mail."**

`check_email_domains.py` returned `True` for it, because the logic was *"is there
an MX record? then mail can be delivered."* For every domain but this one that is
right. Here it is exactly backwards — the presence of the record is the refusal.

### Why this bug mattered more than a wasted send

A wasted letter is cheap. The real cost is that the broker gets marked
**`submitted`**, and a `submitted` row is a claim that a request is in flight.
Nobody ever learns the letter did not leave. That is the same class of harm as
§85 and §88: **a record that looks like progress and is not.** The tooling was
manufacturing exactly the failure this repository exists to document.

### The sweep

Fixed, then run across all 960 contact domains. **Two** null-MX domains:

| domain | broker | how found |
|---|---|---|
| `crawlbee.com` | crawlbee | bounced — the letter was already wasted |
| `idengine.com` | idengine | the sweep — no letter sent |

Two is a small number, and that is worth saying plainly rather than dressing the
finding up. The fix is still right: the failure is silent, so its rate is not what
determines whether it is worth catching.

### A correction to earlier work

`idengine.com` was one of the five "repairable typos" I fixed in the earlier
domain sweep, changing `idengine.ai` to `idengine.com` because the `.ai` domain
did not resolve. The correction looked obviously right — and it pointed the
address at a domain that refuses all mail.

Recorded rather than quietly amended, because **a correction that produces a dead
target is indistinguishable from one that worked** unless somebody checks. The
same instinct that made the typo fix feel safe is what would have kept it
unexamined.

### And the queue now checks at send time

`arrakis.ai` was NXDOMAIN — no MX, no A, no SOA — and our checker said so
correctly. It was queued and sent to anyway, because **nothing consulted the
checker at the moment of sending**. A domain that died after the last sweep is
indistinguishable from one that was never swept.

`queue_batch.py` now runs `deliverable()` over each batch on the way out and holds
anything that comes back `False`, printing what it held. Only the batch is
checked, so it stays a handful of DNS lookups. A lookup *failure* is still treated
as sendable, deliberately: condemning a broker on a transient resolver error is
the expensive direction of that mistake.

**Related:** §85, §86, §88, §89.

## §93 — The tracker was able to erase its own best results

While recording outcomes from the inbox, I set MyLife to `submitted` on the
strength of a newly acknowledged ticket. MyLife had been **`confirmed`** since 18
August — they had written that the account and its associated information were
deleted.

The new ticket was a *follow-up*, chasing residual identifiers re-supplied after
they searched only name and email. It was not a reversal. But `tracker.py set`
took the write without comment, and the confirmed total silently dropped by one.

### Why this is the worst shape of error in this project

Every other failure here is a broker doing something. This one was **the record
keeping losing a real result**, and it is nearly invisible: the totals are the
thing you check to see how you are doing, so an error that alters the totals
corrupts the instrument you would use to notice it. A confirmed removal is the
most expensive fact in the file — a letter, usually a follow-up, and a broker
willing to say plainly that the data is gone.

Worse, the pressure that produced it recurs constantly. **New activity on a
settled broker is normal**: a follow-up ticket, a duplicate confirmation re-sent,
an autoreply on an old thread. Every one of those tempts a status write, and every
one of them arrives long after the confirmation, when the confirmation is no
longer in front of you.

### The guard

`tracker.py set` now refuses to move a broker away from `confirmed` or
`not_found` unless `--regressed` is passed, and tells you what to do instead:

```
refusing to move mylife from 'confirmed' to 'submitted'.
  'confirmed' is a recorded outcome that cost real work. New activity on a
  settled broker is usually a follow-up, not a reversal -- record it with:
      tracker.py set mylife confirmed --note "..."
  If the broker really has re-added the data or withdrawn the confirmation,
  pass --regressed to say so deliberately.
```

**Downgrades are still possible, and must be.** A broker really can re-add
someone, and a tool that refused to record that would be lying in the other
direction. The point is only that it should never happen *by accident* — with
`--regressed` it happens deliberately and prints a note to stderr saying so.

**Note the shape of this fix.** The failure was not caught by care; I made the
mistake while being careful. It was caught because the summary count moved by one
in the wrong direction. **Watch the aggregates for movement you did not intend** —
they are frequently the only witness to this kind of error.

## §94 — Two agents on one queue

Partway through a run I found sends in the mailbox I had not made — four letters
and several replies, timestamped after my last batch. I checked for a cron entry,
a systemd timer, and other session files in the project directory. All three came
back empty, so I recorded the sends as *"most likely by the account owner working
the queue by hand."*

That was wrong. A `git push` was then rejected as non-fast-forward, and the
missing commit was **authored by Claude** — another session working the same
repository, fixing bounced addresses and sending its own outreach batch.

**The error was in the inference, not the evidence.** Every check I ran was
accurate. I just did not check the git remote, which is exactly where the answer
was, and then treated absence of evidence in the places I *had* looked as evidence
of absence. The same fault as §66: a mechanism that would explain the evidence is
not thereby the cause of it. I even wrote the wrong conclusion into five broker
notes before the push failure corrected me.

### What actually protects against collision here

Worth being precise, because the risk sounds worse than it is:

- **`data/removal_status.json` is gitignored and local.** Both sessions on the
  same machine read and write the same file, so `queue_batch.py`'s
  already-has-an-open-thread guard sees the other session's work. Duplicate
  letters to one broker are prevented by that, not by luck.
- **The daily cap is read from the same file**, so the two sessions share one
  budget rather than each spending a full one.
- **Git is where they actually collide**, and git says so loudly — a rejected push
  is a good failure. Rebase, resolve, continue.

### Resolving the overlap

Both sessions had written `brokers/datafy.md`. Theirs was the better file: they
made the send, and their note read more precisely than my scaffold. So I took
theirs wholesale rather than merging two descriptions of one event, and changed
only the status line, which said `email_pending` where nothing was actually
waiting on a confirmation link.

**Take the other agent's version when they did the work.** Merging two accounts of
the same action produces a record that reads as two actions.

### The rule

**When you find work you did not do, check the remote before theorising.** It is
one command, it is authoritative, and it beats an inference built from three
negative local checks.

## §95 — The registries exist so consumers can find brokers, and consumers cannot read them

Mining California's four registry files unlocked **517 brokers that appeared in no
other source we had**. It is far and away the highest-yield thing done in this
project. So the obvious next move is the other three states with a registration
regime: Vermont, Oregon and Texas.

All three are blocked, and each is blocked differently.

| state | registry | blocked by |
|---|---|---|
| California | four CSV files, downloadable | **nothing** — this is why it worked |
| Vermont | bulk database download | **login required** |
| Oregon | ASP.NET license lookup | **CAPTCHA** |
| Texas | Appian portal app | **client-rendered; no data without a browser** |

### What each one actually is

**Vermont** publishes the best artifact of any state — a genuine *bulk database
download*, no scraping needed, covering ~283 registrants (~177 active, ~101
expired). It sits behind an account login. We will not create an account with a
state filing system to read a public record, so this is a handoff.

**Oregon** has a public license-verification search and it very nearly worked. The
form is a standard ASP.NET postback; I fetched it, extracted `__VIEWSTATE`,
`__VIEWSTATEGENERATOR` and `__EVENTVALIDATION`, and posted
`t_web_lookup__profession_name=DFR-Data Broker` with
`t_web_lookup__license_type_name=Data Broker`. HTTP 200. The response said:

> *"There is an error with your input. * **Please solve the CAPTCHA.**"*

That is the end of the road. **We do not solve CAPTCHAs** — no exceptions, no
paid solving services, no local models. Handed off with the exact field values so
a person can reproduce it in about two minutes.

**Texas** requires registration under SB 2105 at \$300/year and publishes a
"searchable, central registry" — as an Appian portal application. `curl` returns
a **2.5 KB shell** containing the words "Data Broker" and nothing else; the list
is fetched client-side. It needs a real browser.

### Why this is worth recording rather than just working around

Each of these regimes was created so that consumers could find out who holds data
about them. The registry is not incidental to the law — in Texas the statute
*directs* the Secretary of State to maintain a searchable central registry.

And then:

- one requires an **account** to read a public record;
- one requires a **CAPTCHA**, i.e. it is designed to be readable one query at a
  time by a human and not otherwise;
- one requires **JavaScript**, which excludes any programmatic access and some
  assistive technology.

None of that is malice, and it should not be described as such. Each is an
ordinary implementation decision, made by a different agency, for reasons that
have nothing to do with data brokers. **The aggregate effect is still that the
lists exist and cannot be used at scale by the people they were written for.**

California is the control case. Its registry is four CSV files anyone can
download, and it is the reason 517 brokers are in this repository. The difference
between Californian coverage and everywhere-else coverage in this project is not
a difference in how many brokers operate in those states. **It is a difference in
file format.**

### The asymmetry that follows

A broker's obligation to register is satisfied by filing once a year. A
consumer's ability to act on that filing depends on being able to read the whole
list — one broker at a time behind a CAPTCHA is not a usable interface for
someone facing several hundred of them.

If any of this is ever worth raising with a regulator, the ask is small and
concrete: **publish the registry as a downloadable file.** California already
does. Nothing else about the regime needs to change.

### Status

Three handoffs staged — `_registry_oregon`, `_registry_vermont`,
`_registry_texas` — each self-contained, with the exact search values, the exact
menu path, and what to save where. Expected yield, extrapolating from California:
several hundred registrants, a meaningful share of them absent from every source
we currently hold.

**Related:** §78 (state filings as a family map), §83, §88.

## §96 — The enumerated confirmation caught the omission

§91 argued that an enumerated denial beats a bare one, because a bare "no records
found" is unfalsifiable. Sync.ME just demonstrated the same thing for a
**confirmation**, and it paid off immediately.

Their reply did not say "your data has been removed." It **listed every identifier
they had acted on** — eleven email addresses and eleven telephone numbers, pasted
out in full.

So the list could be checked against the one that was sent. **Two identifiers were
missing:**

- **one of the twelve email addresses** — twelve were supplied; eleven came back.
- **the current telephone number** — all eleven *disconnected* numbers were
  removed, and the one number actually in use was not.

Almost certainly an ordinary transcription slip while copying a long list. The
point is not that they erred. **The point is that it was detectable at all.** A
"your data has been removed" of the usual kind is compatible with any subset of
the work having been done, including this one, and the recipient has no way to
tell.

### The inversion is worth noting on its own

§87 recorded that the identifiers which match are frequently the stale ones —
BDEX found four matches and every one was a mailbox dead for years. Here the
opposite happened: every dead number was removed and **the live one was missed**.

For a caller-ID directory that is the worst single number to miss. It is the one
most likely to be live in the index, most likely to sit in other people's
uploaded contact books, and the only one where a wrong name or a spam label
affects a call the person actually receives.

**So check both ends of the list.** Stale identifiers are where matches hide;
current identifiers are where omissions hide. Neither habit substitutes for the
other.

### What made this reply good, and worth asking for by name

Sync.ME answered all three category-specific questions **separately** rather than
covering them with one word:

1. **Contact-book uploads** — the hardest question you can ask a crowdsourced
   directory, because entries contributed by other people's phones are filed
   under *those users'* accounts. Their answer: the block applies *"including if a
   user later uploads a contact book containing them."*
2. **Spam reports and labels** — *"these are removed along with everything
   else."* A number stripped of a name but still carrying commentary about its
   holder is not a completed removal.
3. **Suppression, not one-time deletion** — the opt-out list blocks future
   collection and display. In a directory that rebuilds from every new upload,
   that is the difference between a removal and a pause.

They also acknowledged the form defect (`_DEFLECTIONS.md` — one number at a time,
so the honest use of it trips the bot protection) rather than defending it.

**Ask for the three separately, in the first letter, and say why.** This reply is
the evidence that it works: a company given three distinct questions answered
three distinct questions.

### The confirmation wording worth quoting back at people

Speedeon's, in full:

> *"We have fulfilled your request to delete/opt-out. As you have asked to be
> deleted/opted-out please note that we are required by law to maintain a log of
> your request. Also, **we will retain your name and address on our Privacy
> Suppression file to ensure that we continue to delete your records from any new
> data files we receive from our vendors.**"*

Three sentences, and the last one does the work of a whole correspondence:

1. **The suppression is forward-looking** — applied against *incoming vendor
   files*, not a one-time clear of what they hold today. In a compiled-data
   business that is the difference between a removal and a pause.
2. **It says what is retained and why**, so the recipient does not have to ask
   which of the two lists it sits on. No guessing whether a retained identifier is
   protecting them or matching them.
3. **It explains the request log** as a legal requirement rather than leaving an
   unexplained retention to be discovered later.

Most confirmations say "your data has been removed" and stop, which is compatible
with almost any subset of the work having been done. **This one is checkable.**
Worth quoting to other companies as the model — it costs them one extra sentence
and removes three rounds of follow-up.

### But check the key it is suppressed on

Speedeon retains *"your name and address"* — singular. Sixteen addresses were
supplied.

A compiled consumer file is built on **address history**, and incoming vendor
records routinely carry a person under an address they left years ago. A
suppression matching only the current address lets precisely those records
through — the ones most likely to exist. So the scope question is worth asking
even of an excellent confirmation, and it is a question about **scope, not
sincerity** (§99): *is the entry keyed to the full history, or to current details
only?*

Same failure shape as §96, arrived at from the opposite direction: there, an
enumeration revealed an omission; here, a **singular noun** reveals a possible
one.


## §97 — The best tool in the country is available in one state

Datasys's General Counsel refused email by name — *"Sending a request to this
email address does not complete the privacy-request submission process"* — and
then, unusually, named **three** routes instead of one. The third was this:

> *"California residents: Datasys Group, Inc. is a registered California data
> broker. California residents may also submit a deletion request through
> California's Delete Request and Opt-Out Platform (**DROP**)."*

DROP is the mechanism created by California's DELETE Act (SB 362). Since 1
January 2026 a consumer submits **one request** and **every active registered
data broker** must honour it. Against a list of several hundred brokers, that is
not an incremental improvement over writing letters — it is a different category
of thing. It is, by a wide margin, the single highest-leverage action available to
a consumer anywhere in the United States.

**It is restricted to California residents.** The CPPA's own wording:

> *"As of January 1, 2026, **California residents** may use DROP to submit one
> request to all active data brokers."*

So it is unavailable here, and unavailable to residents of forty-nine states. It
must not be attempted by claiming a residency one does not have — that is a false
statement to a regulator's platform, and it would poison every legitimate request
in this project.

### What this means alongside §95

Two findings that belong together:

- **§95** — California is the only state whose data broker registry can be read
  in bulk. The other three require an account, a CAPTCHA, or JavaScript. That is
  why 517 of the brokers in this repository came from California filings.
- **§97** — California is also the only state where a consumer can act on that
  list with one submission instead of several hundred.

The same state has both the **readable list** and the **single lever**. Everyone
else gets neither, and has to do what this project does: enumerate brokers by
hand from whatever sources can be scraped, then write to each one individually,
then chase each reply.

The gap is not about how many brokers operate in each state — the brokers are
national and mostly identical. **It is entirely about what one state's
implementation makes possible.**

### The practical consequence for anyone using this repository

If you live in California: **use DROP first.** One submission does more than
everything in this repository combined, and the letters are then only for brokers
that are unregistered, out of scope, or that you want a substantive answer from
rather than just a deletion.

If you do not: this repository is the workaround, and the volume is the point.

### One thing worth taking from Datasys regardless

They also gave a **postal address** — 750 Park of Commerce Drive, Suite 150, Boca
Raton, FL 33487. Postal is the only channel in this entire project that **no
technical gate can close**. No account, no CAPTCHA, no JavaScript, no
autoresponder loop, no location gate. It is slow and it costs a stamp, and it
works when every other route has failed.

Worth asking for by default when a portal turns out to be unreachable: *"if the
form is not usable, what postal address may I write to?"*

**Related:** §95; `_DEFLECTIONS.md` §56, §57.

## §98 — Automation that routes, and automation that absorbs

Two automated first replies, four hours apart, doing opposite things.

**DemandScience** (`_DEFLECTIONS.md` §56) invited a reply — *"please reply with
those business details"* — and then answered that reply with a byte-identical copy
of itself, twelve seconds later, from an address sub-addressed `canned.response`.
The follow-up was **consumed**.

**DealMachine** replied:

> *"I'm AI Support Assistant, DealMachine's AI Agent and I'm well trained to
> answer your query but you can reply and ask for the team at any time. Your
> request involves legal compliance matters that require careful handling by our
> specialized team. A human agent will review your complete submission and respond
> directly to [your address] with next steps. **You won't need to repeat the
> details you've already provided.**"*

Both are automation. The difference is not sophistication — it is what happens to
the request.

### What DealMachine's agent got right

Four things, and each is worth naming because each is a decision somebody made:

1. **It identified itself as an AI.** No pretence of being a person.
2. **It recognised the limits of its competence.** A rights request is a legal
   compliance matter; it did not attempt an answer.
3. **It escalated, and said so specifically** — a named team, a stated next step,
   and a reply promised to the same address.
4. **It preserved the submission.** *"You won't need to repeat the details you've
   already provided."* That single sentence is the whole difference. A long,
   carefully assembled letter with twelve identifiers and prior addresses is
   exactly the thing an autoresponder loop destroys.

It also offered an override — *"you can reply and ask for the team at any time"* —
so the human route does not depend on the AI having judged correctly.

### The test to apply

An automated reply is fine. **Ask only what happened to the request:**

| | routes | absorbs |
|---|---|---|
| identifies itself | usually | sometimes |
| escalates to a human | yes, named | no |
| preserves what you sent | yes, says so | no |
| a reply to it reaches a person | yes | no — loops |

If the second automated message is identical to the first, it absorbs. If it names
a next step and says your details are retained, it routes.

**Do not treat "an AI answered" as a deflection in itself.** DealMachine's agent
handled a privacy request better than most human-staffed mailboxes in this
project: better than an unmonitored registered contact (§85), better than a dead
person-addressed filing (§88), and far better than an invitation that eats its own
acceptance (§56).

## §99 — Honouring the pre-commitment when the answer is inconvenient

Every letter in this project contains a version of this line:

> *"I would rather have an accurate answer than a flattering one. If you hold
> nothing about me, please say so — a clean 'no records found' is a useful and
> acceptable reply, and I will not treat it as evasion."*

True Blue Analytics replied, in full: **"We do not have your information on
file."**

That is a bare, unfalsifiable null — precisely the shape §91 argues is worse than
an enumerated one. Nothing about it can be checked. I could have asked which
identifiers they searched, whether prior addresses were included, whether the
search was keyed to name or to something else. Every one of those questions would
have been fair in the abstract.

**It was recorded as `not_found` and closed, with no follow-up.**

The pre-commitment exists to make honest answers cheap. A company that expects a
null to trigger an interrogation has every incentive to send something vaguer and
more defensible instead. **A pre-commitment honoured only when the answer is
convenient is not a pre-commitment** — it is a rhetorical device, and the second
time it is used on the same correspondent it will not work.

There is also a plain-facts reason to accept this one. True Blue Analytics
describes its work as serving progressive organisations and Democratic campaigns.
A null for someone with no donation, volunteer or membership history with them is
entirely plausible on its face. **Disbelief needs a reason, not just an
opportunity.**

### Where the line actually sits

The follow-ups sent elsewhere in this project were not to *nulls*. They were to
statements that **did not answer the question asked**:

- LoopMe and Connatix and Cint said *"we cannot identify you by name or email"* —
  which is not "we hold nothing", and my letters had asked about hashes, not
  names.
- BuiltWith said *"we do not hold data about social accounts"* — which is not
  "we hold nothing about you".
- Circana enumerated five cases and I asked about a sixth the list did not reach.

Those are gaps in scope. A flat "we do not have your information on file" has no
gap to point at — it answers exactly the question that was asked. **Press on
scope, never on sincerity.**

## §100 — The pass-through broker, and why writing to it is still worth doing

Blueprint Audiences is a **registered California data broker** that appears to
hold, about any given person, one thing: a pseudonymous identifier it did not
create, plus the audience segments that identifier belongs to.

Their Privacy Lead explained it plainly, and the explanation is worth quoting
because it resolves something this project kept running into:

> *"We don't hold email addresses in any form, hashed or otherwise. We never
> receive them... No email field, no phone field, no hashing function on our side.
> So there's no table to run your twelve addresses against.*
>
> *We are a registered data broker in the state of California because the law
> considers pseudonymous identifiers as personal data, and we hold pseudonymous
> identifiers. However, that is the only identifier we hold, and it is not created
> by us, but rather received from our partner.*
>
> *Hash to cookie to device to CTV to household is our identity partner's job, not
> ours. We don't build those mappings or receive them. No edges here to delete."*

### Why this matters beyond one company

A registry entry proves an obligation, **not a holding**. Some registered brokers
are genuinely the wrong target: the graph that resolves *you* to a pseudonymous ID
lives one step upstream, with an identity or onboarding partner who may not be
registered anywhere, or may be registered under a name that gives no hint of the
relationship.

So the letter can be perfectly aimed at a real registered broker and still be
aimed at the wrong company. That is not the broker being evasive. It is the
supply chain being longer than the registry.

### The useful output is a name, not a deletion

This is the key practical point. When a broker turns out to be a pass-through,
**what you want from them is the name of their upstream partner** — and they are
the only party who can give it to you.

A consumer can enumerate registered brokers from a state registry. A consumer
**cannot** discover which of them holds the mapping that resolves their own
identifiers. The broker can answer that in one line.

So the supplier question — already the highest-yield question in this project —
becomes the *entire* point of the correspondence once a pass-through is
identified. Ask it explicitly, ask it as a favour rather than a demand, and make
clear the request is closed either way so that answering costs them nothing.

### How to tell a pass-through from a qualified null

They look identical for one round. The difference shows on the follow-up:

| | qualified null (§58) | pass-through |
|---|---|---|
| answers "do you hold a hash of these?" | avoids it, or re-states architecture | **answers it directly** |
| explains *why* there is nothing | no | **yes — no field, no function, no table** |
| says where the data does live | no | **yes, names the layer** |
| survives a precise follow-up | no | **yes** |

Blueprint's *first* reply was a qualified null and is recorded as one. Its
**second** reply was a pass-through explanation. The same company produced both,
which is the useful lesson: **a qualified null is often a template, and a precise
follow-up is what gets you past it to whoever actually knows.**

### And the thing worth copying

Asked which list a retained suppression hash sits on — the question a dozen
companies have now been asked — the answer was:

> *"It can't work as a match key because there's nothing here to match it
> against."*

Not a denial. A demonstration that the question dissolves under their
architecture. **That is what a good answer looks like: it makes itself checkable
rather than asking to be believed.**

**Related:** §91, §96, §99; `_DEFLECTIONS.md` §54, §58.

## §101 — The mailbox that sends but does not receive

`optout@accurateappend.com`, **14:58**, a personalised confirmation naming exactly
which of my details had been opted out:

> *"Information opted-out: [name] / [current address] / [current phone] /
> [current email]"*

The same address, **15:20**, replying to my follow-up:

> *"Please note that **this email address is not monitored.**"*

Twenty-two minutes apart. The mailbox **sends** and does not **receive**.

### This is worse than §85, and looks better

§85 was Experian's mailbox announcing it was unmonitored — annoying, but honest,
and immediately legible as a dead end. Here the first message is a **personalised
confirmation containing my own data**, which is about as strong a signal as exists
that a person is on the other end. Every instinct says *someone read my letter and
acted on it*.

They did not. A machine did, and nothing will read the reply.

**So a confirmation that names your specific data is not evidence the mailbox is
monitored.** That inference feels safe and is wrong.

### The shape of the partial tells you which mechanism produced it

This is the useful diagnostic, and it generalises.

Accurate Append processed **four** identifiers out of roughly **forty**: one name,
one address, one phone number, one email address. **Exactly one of each field
type, all of them the current value.**

That is not what careless human transcription looks like. A person skimming a long
list and giving up drops a *ragged* subset — six of twelve emails, a few
addresses, whatever they got through. **One-of-each-type is the signature of an
automated single-value field parser**: it recognises `Name:`, `Phone:`, `Mailing
address:`, `Email:`, takes the first value it finds for each, and ignores every
subsequent line.

| what the partial looks like | what produced it | what to do |
|---|---|---|
| exactly one of each field type | automated field extraction | email is useless — find the form; expect one value per submission |
| ragged subset across categories | a human working through a list | reply with the remainder; a person will read it |
| every stale value, current one missed | human working from the list as given | reply, flag the omission (§96) |
| only stale values matched | genuine search result, not an error | that is a real finding (§87) |

Sync.me's omission (§96) was the *ragged* kind — eleven of twelve emails, all
eleven old numbers but not the current one. A human copying a long list. And a
human read the follow-up and could act on it.

Accurate Append's is the *parser* kind. The follow-up asking for the remaining
thirty-six identifiers will not be read by anyone, ever.

### What follows practically

1. **Read the shape of a partial before writing a follow-up.** If it is
   one-of-each-type, a follow-up is wasted effort; go straight to the form.
2. **A form that takes one identifier per submission is the same limitation
   surfacing in a different place.** Accurate Append's does, and so does
   Speedeon's (*"Only one name and address may be included on this form"*). The
   system holds one value per field, so every route it offers holds one value per
   field. That is not obstruction, it is the data model showing through.
3. **Correct a handoff when the facts change.** Mine told the reader to wait for
   the email reply before touching the form. That instruction became wrong
   twenty-two minutes after I wrote it, and a handoff that is confidently wrong is
   worse than one that is vague.

**Related:** §85, §87, §96; and the Speedeon note above on suppression scope.

## §102 — The cold approach is a free sample of the pipeline

An unsolicited recruiter email arrived mid-project:

> *"Hi [name], We came across your profile and think you could be an excellent fit
> for a role we're looking to fill..."*

Ordinary recruiting spam. Not a registered data broker, not in our registry, and
in the normal course you would delete it.

**Do not delete it. Reply and ask where they got your details.**

### Why this is the highest-signal discovery event available

The hardest problem in this entire project is not persuading brokers to delete
things. It is **finding out which companies hold your data in the first place.**
State registries list companies that have *registered*; they do not say which of
them holds a record on **you**, and a large number of the businesses in this chain
never register at all.

Every other discovery method is inference:

- registries → who is *obliged to register*, not who holds you;
- MX tenant fingerprinting (`_FAMILIES.md` appendix six) → corporate structure;
- asking brokers to name suppliers → good, but only reaches brokers you already
  found.

A cold approach is different in kind. **The sender was looking at a screen with
your name and email address on it.** They know the answer as a matter of direct
observation, and it costs them one line.

### How to ask

Politely, and as a favour rather than a demand. This person sent a normal
recruiting email; turning it into a compliance confrontation makes them defensive
and forward it to a legal team who will say nothing.

What worked in the letter sent:

- **Disclaim hostility explicitly.** *"I am not accusing you of anything, and I
  know that sourcing candidate contact details is a normal part of recruiting."*
- **Say what you actually want:** the name of the tool, platform, list or
  enrichment service. Not a policy discussion — a product name.
- **Explain why it is worth so much to you**, briefly. People help when they
  understand the problem, and this one is easy to explain: registries say who is
  obliged to register, not who holds me; you know because you were looking at it.
- **Ask for deletion *and* suppression**, with the reason stated — deletion alone
  is undone by their next refresh from the same source, and neither party would
  know.
- **Offer the profile URL as a suppression key** (§90).
- **Mention the statutory right last, and defuse it:** *"I would much rather this
  were a favour between people than a formal request."* Keep it available without
  leading with it.

### It also confirms something in the other direction

This arrival is itself evidence that the LinkedIn → sourcing-tool →
recruiter-inbox pipeline is **live right now**, and that the profile is still
being ingested despite every suppression request sent. That is not a reason to
stop asking for suppression. It is the measurement showing why the suppression has
to be *forward-looking against the source* rather than a deletion of one
downstream copy.

**Treat every unsolicited approach — recruiter, insurance, home services, "we
noticed you own a property" — as a discovery lead.** It is the only signal in this
whole exercise that arrives without being sought.

**Related:** §90, §100; `_FAMILIES.md` appendix six.

## §103 — 464 requests were searched against the wrong keys, and I caused it

The largest defect found in this project so far is mine, not a broker's.

**The identifier list grew during the campaign.** Early letters carried 8 email
addresses, 10 prior addresses and 8 prior telephone numbers. Current letters carry
12, 16 and 11. The additions were made partway through, as older accounts and
addresses were recovered.

**464 brokers were contacted before that expansion.** Every one of them was
searched against a list missing four email addresses, six prior addresses and
three telephone numbers.

### Why that is much worse than "some keys were missing"

BDEX searched all twelve email addresses and reported back that **four matched —
and every one of the four was a mailbox out of service for years. Not one current
address matched** (§87).

Those four are:

| identifier | in the early letters? |
|---|---|
| the four addresses BDEX matched | **none of them** |

All four were among the late additions. So the identifiers **demonstrated to be
the ones that actually match** were absent from 464 requests. This is not a
theoretical gap — it is the specific gap that the one broker who checked carefully
told us was the productive one.

Worse, the early wave was the **high-value wave**: Acxiom, Epsilon, Data Axle,
Intelius, BeenVerified, InstantCheckmate were all contacted on 15–18 August. The
largest compilers got the shortest list.

### Every null from that period is weaker evidence than it looked

This is the part that changes how the record should be read. A "no records found"
from a broker contacted on 16 August means *"nothing matched 8 email addresses, 10
addresses and 8 numbers"* — **not** *"nothing matched the full set."* Those are
different claims, and the first was being recorded as though it were the second.

The brokers did nothing wrong. They answered accurately for what they were given.

### The remediation

`scripts/supplement_identifiers.py` generates a letter that:

- **states plainly that it is not a new request** — *"please treat it as completing
  the one already on file rather than restarting the clock."* Framing matters: a
  new request resets a statutory response period and invites a fresh verification
  round, which is exactly what should not happen;
- lists the additions separately, and **marks them inline** in the full list so
  the recipient can see at a glance what is new;
- gives the BDEX evidence as the reason, without disputing the earlier answer:
  *"that answer was accurate for the identifiers it was given — and may still be
  incomplete. I am not disputing it."*;
- asks the recipient to **enumerate what they searched** (§96, §101);
- pre-commits to accepting a repeated null.

**426 brokers qualify** (the balance of the 464 are unreachable, form-only, or
otherwise past helping by email). It tracks a `supplemented` flag per broker so the
campaign is resumable and nobody is written to twice.

### The lesson worth generalising

**When the identifier list changes, every prior request becomes partially stale —
and nothing in the system notices.** The tracker records that a request was sent;
it does not record *what was in it*. A null answer keeps looking like a null answer
long after the question that produced it has changed.

Two habits follow:

1. **Freeze the identifier list before a campaign, or version it.** Recording which
   identifier-set version each request used would have made this visible
   immediately instead of five hundred letters later.
2. **Treat a recovered identifier as a trigger, not just an addition.** Finding an
   old mailbox is not merely one more thing to search — it retroactively weakens
   every answer already received.

**Related:** §87, §96, §101.

## §104 — Proving you control a mailbox that no longer exists

Proxima's verification notice, which is otherwise one of the better ones received:

> *"We reserve the right, where allowed by law, to take steps to confirm that you
> are the owner/controller of all email addresses you provide in connection with a
> request."*

The purpose is sound and should be conceded immediately: a company should not
delete a stranger's records because someone typed their address into a form.

But applied strictly, the rule is **unmeetable for exactly the identifiers that
matter.**

### The two directions run opposite

Of the twelve email addresses in this project, several are mailboxes that cannot
be accessed by anyone:

- a university account closed on leaving the institution;
- addresses at `webtv.net`, `iwon.com`, `gateway.net` — **providers that no longer
  exist.** Nobody can demonstrate control of a mailbox at a company gone for
  twenty years.

And those are the ones that match. BDEX searched all twelve and found **four — every
one a dead mailbox, none of the current addresses** (§87).

So:

| | can prove control | likely to match |
|---|---|---|
| current addresses | **yes** | rarely |
| dead mailboxes | **no** | **frequently** |

A verification rule of *prove you control each address* therefore admits the
identifiers least likely to be in the data and excludes the ones most likely to
be. It is the same shape as the MAID demand (`_DEFLECTIONS.md` §54): a requirement
that is unmeetable **by construction** rather than by reluctance, and unmeetable
for everyone equally.

### Do not just object — offer three substitutes

Objecting alone gets you nowhere, because the company's concern is legitimate.
Offer alternatives that preserve the protective purpose:

1. **Confirm the live ones individually** — reply from each address you still
   control. Cheap, and it settles that subset completely.
2. **Corroborating identifiers for the dead ones** — date of birth, prior postal
   addresses, prior telephone numbers. Not proof of mailbox control, but a set a
   stranger would not hold together.
3. **Confirm-before-delete** — the strongest, and the one to lead with:

   > *"If a dead address matches something in your data, tell me what you found —
   > the approximate record date, the associated postal address or telephone
   > number — and I will confirm it is mine before you delete anything."*

   This **protects any third party completely**, because nothing is removed until
   the requester verifies the match, and it uses only information the company
   already holds. It is the email-address analogue of the geographic query offered
   to location brokers.

### Then close the gap explicitly

> *"If none of those is acceptable and you can only act on addresses whose control
> I can demonstrate today, please say so plainly. I will accept it and record it
> as the scope of what was done — but I would like it stated, rather than have the
> dead addresses quietly fall out of the request."*

That last clause is the point. Without it, the likely outcome is not a refusal but
a **silent narrowing**: the request is honoured for the addresses that verified,
the others are never mentioned again, and the confirmation reads exactly as it
would have if everything had been searched.

**Related:** §87, §96, §103; `_DEFLECTIONS.md` §54.

### A company that solved this in one sentence

Disqus, unprompted, in a routine support reply:

> *"If the account you are looking to remove is registered with an email address
> that you no longer have access to, **please mention that in your request**."*

That is the whole fix. It costs one sentence, it requires no new process, and it
tells the person with the twenty-year-old mailbox that their case is anticipated
rather than disqualifying. Worth quoting to any company that raises the control
requirement.

## §105 — Thirty-five thousand requests, six matches

Scraping Robot (Sprious) replied to a deletion request with something almost
nobody provides: **a number.**

> *"In response to previous requests from authorized agents, we searched our
> records for **over 35,000 data subjects** for whom authorized agents requested
> that we delete their data. We found **six email addresses** (and no other data
> elements) that were responsive to the data subjects' requests. Those matches
> constituted **less than 0.0002%** of the records we were asked to review, and
> that low response rate corroborates the fact we are not a data processor or data
> broker."*

### Take the argument seriously, because it is a good one

This is the strongest form of null answer in this entire project, and it should be
accepted rather than argued with. A bare *"we hold no records about you"* is
unfalsifiable — the recipient cannot distinguish a genuine null from a search run
against the wrong key (§91). A rate measured across 35,000 subjects is a claim
that can be **weighed**. 0.0002% is not consistent with holding consumer data at
scale.

The request was closed on that basis. **A company that answers with evidence has
earned the answer being accepted.**

### The scope gap that survives it

One question the reply does not reach, and it is narrow. Their position is that
they do not store what customers collect using their software. But Scraping Robot
is an **API service**, not software installed on a customer's own machines — so
scraped content is retrieved by *their* infrastructure before being handed to the
customer.

*"We do not store what customers collect"* and *"no copy ever exists on our
systems"* are different statements, and only the second answers the question. So
the follow-up asks, factually: does content pass through, get cached, or get
logged on infrastructure they control — even transiently, even in error logs — and
if so, for how long, and is it searchable by content rather than only by customer
account?

With, as always, the pre-commitment: **if nothing is retained beyond transit, say
so and that is complete.**

### The second finding, which is not about this company at all

Thirty-five thousand deletion requests were fired at a company holding **six email
addresses in total.**

Those came through **authorized agents** — the paid removal services. Which means
those services appear to be blasting every entity that shows up on a data-broker
list, with no regard to whether the entity plausibly holds anything about their
client.

Two consequences, and both matter to anyone using this repository:

1. **It imposes a real cost on the recipient.** Reviewing 35,000 subject requests
   is a substantial amount of work for an outcome of six.
2. **It devalues the well-founded requests.** A privacy team that has learned to
   expect a 0.0002% hit rate will reasonably start treating the entire category as
   noise. That makes life harder for an individual writing about a specific record
   they have reason to believe exists — which is precisely what this project does.

This inverts §100. There, the lesson was that *a registry entry proves an
obligation, not a holding.* Here the same fact runs the other way: **appearing on
a list attracts requests regardless of whether you hold anything** — and the volume
is generated by automated agents rather than by people.

### What follows for how we write

It is an argument for the approach already taken here and against the obvious
alternative of blasting everything:

- **Say you are not an agent.** Every letter in this project opens by stating the
  writer is the consumer, writing about their own data. Against a background of
  35,000 agent-driven requests, that sentence is doing more work than it appears
  to.
- **Give a reason to look**, not just a demand — the category-specific paragraph,
  the named identifiers, the specific product.
- **Mean the pre-commitment to accept a null** (§99). It is the cheapest way to
  distinguish yourself from a bulk filing, and the only reason a company that has
  been burned 35,000 times would spend attention on you.

**Related:** §91, §99, §100.

## §106 — Five answers, two of them uncomfortable, and then a closed door

Revelio Labs answered a five-part follow-up in five lines:

> *1. Fully suppressed unless someone changes their professional profile URL and
> we can't connect it to the old one*
> *2. We had modeled fields, but we have deleted all of them*
> *3. Underlying records came from professional profile sites*
> *4. **No, we cannot enforce downstream deletion.***
> *5. We fully deleted the individual record; it is no longer contained in
> aggregates*
>
> *"We now consider this case fully closed and will not be engaging in further
> correspondence on the matter."*

### Two of those cost them something to say

**Answer 4 is the one to notice.** Companies are not obliged to volunteer that a
deletion does not reach copies already licensed to customers. Most simply do not
mention downstream copies at all, and the omission is invisible. Revelio said it
flatly.

My letter had asked for exactly that: *"I would rather have an uncomfortable
accurate answer than a comfortable vague one."* **When a company takes you up on
that, the answer is to accept it — not to treat the admission as an opening.**

**Answer 2 is the second.** *"We had modeled fields"* concedes that inferred
attributes existed, in reply to a question that named estimated compensation,
inferred seniority, inferred gender or ethnicity, and departure-likelihood
scores. Nothing forced that concession either.

### Answer 1 confirms the suppression key

*"Fully suppressed unless someone changes their professional profile URL and we
can't connect it to the old one."*

That is §90 stated from the inside. A standing do-not-source entry **is**
possible at a crawl-driven workforce broker, and it **is** keyed to the profile
URL. The caveat is honest and technically real: change the URL and the link to the
old suppression may break.

So the guidance sharpens. When asking for profile-URL suppression, it is worth
knowing that **changing your profile URL afterwards can silently undo it.** That
is not a reason to avoid the request; it is a reason not to change the URL later
without re-notifying.

### Answer 3 fell short, and I let it

I asked which platform, posting site or licensed feed supplied the records. The
answer — *"professional profile sites"* — is a category, not a name.

**I did not press.** Not because the answer was adequate, but because they had
answered four other questions squarely, conceded two things against interest, and
said they were closing the matter.

Pressing there teaches a company that **candour buys more work.** The next person
who asks Revelio a five-part question gets a shorter reply, or a form. A single
generic answer among five good ones is a price worth paying to keep candour cheap.

Recorded as unresolved rather than pursued: **the sources are still unnamed.**

### On "we will not be engaging in further correspondence"

Honour it. This is not the Outlogic case (`_DEFLECTIONS.md`) where two refusals
came without substance — here the door closed *after* the questions were answered.

**The test is not whether they refused to keep talking. It is whether they
answered before they stopped.**

**Related:** §90, §99; `_CATEGORY_VARIANTS.md` on workforce and talent
intelligence.

## §107 — The company does not know what its own filing says

Datonics' accounting department replied to a request that had reached them because
their registered contact address is an accounts mailbox:

> *"We believe you have mistakenly reached the Datonics accounting department.
> **This email address is not made publicly available by Datonics.**"*

It is. By Datonics. In its own California data broker registration filings — which
is the only place I found it.

| filing year | contact email listed |
|---|---|
| 2020–2023 (DOJ) | `privacy [at] datonics.com` |
| **2024 (CPPA)** | **`accounting@…`** |
| **2025 (CPPA)** | **`accounting@…`** |
| **2026 (CPPA)** | **`accounting@…`** |

The address was right in the earliest filing, changed before the 2024
registration, and has been **re-filed the same way for three consecutive years.**

### This is a distinct failure from §83 and §86

- **§83** — the filed contact is a *person*, not a desk. Wrong desk, but the
  company chose it.
- **§86** — the filed address contains a *typo*. Wrong address, and nobody
  noticed.
- **§107** — the address is correct, deliverable, and monitored. **The company
  simply does not know it is the one they published**, and says so in writing when
  a request arrives.

That last one is the most invisible of the three, because **everything works**.
The mail is delivered. A human reads it. They reply. And the reply says the
sender must have made a mistake — so the sender, if less stubborn than this
project, concludes they got the address from somewhere unreliable and goes away.

### Why it compounds silently

Every consumer who does the correct thing — look up the registered contact and
write to it — lands in Accounting. Some of those requests will be deleted as
misdirected. **Neither the sender nor the privacy team ever learns it happened.**
The privacy team's view is that email requests are rare; the accounting team's
view is that they occasionally get odd mail. Both are consistent with the
evidence each of them sees.

### What to do

**Tell them, with the citation.** Not tactfully — plainly, with the filing years
and the exact values, because a vague "I think your filing might be wrong" is easy
to set aside and a table is not. The correction costs them one form and closes the
gap permanently for everyone who writes after you.

And say why it matters *to them*, not to you: misdirected rights requests that
get quietly deleted are a compliance exposure they cannot see from inside.

**This is the forward-this-internally opener (§83) paying off twice.** It got the
letter routed to the right desk *and* surfaced the reason it had gone to the wrong
one. Asking a recipient to correct a stale filing sounds like boilerplate
politeness; here it produced a documented three-year error the company did not
know it had.

**Related:** §83, §86, §88.

## §108 — We have been over-supplying identifiers, and a broker told us so

Datonics' automated reply contains a sentence no other company in this project has
sent:

> *"Please do not send us the personal information of people that we would not
> otherwise possess, such as a physical address, telephone number or date of
> birth."*

They are right, and the standard letter here was wrong for their category.

Datonics holds **MAIDs, cookies and hashed email addresses** — they say so plainly
in the same reply. The letter sent to them supplied **sixteen postal addresses,
twelve telephone numbers and a date of birth.** That is handing a company
identifiers it does not have, does not want, and cannot use — and they now sit in
its inbox and ticketing system whether or not the privacy team retains them.

### The instinct was right and the application was wrong

"List every identifier so they can search properly" is **correct for an
address-keyed business** — a people-search index, a compiled consumer file, a
property-records product. §103 exists precisely because too *few* identifiers
produced 464 under-scoped requests.

But it is **wrong for a pseudonymous ad-tech business**, where the only useful
input is an email address to hash. There, extra identifiers are not thoroughness;
they are disclosure.

**Match the identifiers supplied to the identifier types the recipient actually
holds:**

| broker type | supply | withhold |
|---|---|---|
| people-search, compiled files, property, skip trace | everything — the address history *is* the record | — |
| identity graph / ad-tech / MAID-and-hash | **email addresses only** | postal addresses, phone numbers, DOB |
| B2B / professional data | emails, employer, **profile URL** | home addresses, DOB |
| credit/FCRA-adjacent | as required for file disclosure | nothing extra |

### Why this is worth recording rather than quietly fixing

Every letter in this project argues that companies should collect less than they
can. **Sending a pseudonymous ad-tech firm a date of birth it never had is the
same error, made by me.** The asymmetry is not lost: I have spent weeks asking
brokers to justify holding data about people who never gave it to them, while
posting new identifiers to a company that had explicitly not collected them.

The reply to Datonics says so directly, asks them to delete the excess, and
supplies email addresses only.

### It also produced the §54 admission unprompted

The same autoreply volunteered what four other companies had to be asked for:

> *"We generally only collect and process mobile device advertising IDs, cookies
> and **hashed email addresses**... **We may have such data about you.**"*

That is the honest form of *"we cannot identify you by name or email"*. The others
stopped at the first clause. **A company that tells you it holds hashed emails is
easier to deal with than one that tells you it holds no email addresses**, and both
sentences can describe the same database.

**Related:** §103; `_DEFLECTIONS.md` §54, §58.


---

## §109
### A compliance portal's navigation menu is a client list

`privacycompliance.biz` runs the opt-out flow for DatabaseUSA and Infofree. We knew
that much: Infofree's privacy policy links to it, and we completed the flow through
it twice on 2026-08-18.

What we had not done was read the menu.

The portal's navigation enumerates **fourteen brands**, each with its own privacy
pages: AtoZdatabases, AtoZacademics, DatabaseUSA, DatabaseUSA Gov, EmailUSA,
FreeSalesLeads, HDML, Infofree, ListProGuru, NewBusinessListsUSA,
NewHomeownerListsUSA, ReferenceGuru, ResearchUSA, Salesflower, SalesLeads101.

Two of those fourteen were in a broker registry assembled from every state
data-broker registry plus a commercial removal service's catalogue. **Twelve were
not in it anywhere.**

The technique generalises, and it is better than the MX fingerprinting in §89 for
this purpose. Mail-tenant fingerprinting infers a family from shared
infrastructure, which is circumstantial — two companies can share a mail host and
be unrelated, which is why that scan reports CONFIRMED and WEAK separately. A
compliance portal's menu is not circumstantial. The operator built a page for each
brand because each brand needs one, and the menu that lists them is the operator's
own statement of which brands it answers for.

And the enumeration is a **byproduct of the law**. The pages exist because
state privacy statutes require a disclosed consumer route. The more thoroughly an
operator complies, the more completely it publishes the shape of the group.

**How to use it:** when a broker's opt-out route lands on a third-party compliance
domain rather than the broker's own site, do not just complete the form. Pull every
link on the page and group them by brand token. The ones you do not recognise are
brokers you have not written to.

**Related:** §89 (family discovery by mail tenant), §110, §100.

---

## §110
### The matrix has rows for states, and you may not be one of them

The same portal is organised as a grid: one page per brand, per state. California,
Colorado, Connecticut, Delaware, Indiana, Iowa, Maryland, Montana, Utah, Virginia —
the states with comprehensive privacy statutes. Six of the fourteen brands also
have a catch-all page for everybody else, named `/other-<brand>/`.

Eight of them do not.

So for eight brands in this family, a resident of a state without a comprehensive
privacy law has **no page at all**. Not a page that refuses them. Not a page that
explains why they are ineligible. Nothing — the URL 404s, because the row was never
built.

This is worth separating from an ordinary residency deflection. A residency
deflection is an answer: *we only honour requests from covered states.* It can be
argued with, escalated, or pre-empted (ask them to honour it as company policy and
to say in writing which basis they used). It is a position someone holds.

A missing row is not a position. Nobody decided that a Pennsylvanian may not opt
out of NewHomeownerListsUSA. Someone built pages for the states that generate legal
exposure and stopped. The absence is invisible from the operator's side — no form
arrives, no complaint arrives, no bounce arrives — and it is invisible from the
consumer's side too, because a 404 looks like a broken link rather than a decision.

The consequence is that **which rights you have depends on which brand name your
data was sold under**, and that is a fact about the vendor's page matrix rather
than about you, the data, or the statute.

**What to do:** write to the operator, not the brand, and ask the question plainly
— *what is a resident of a non-covered state supposed to do for these brands?*
Frame it as a routing question rather than an accusation, because it probably is
one. Then ask them to honour the request as company policy if the honest answer is
that no route exists. We sent exactly that letter on 2026-08-26 to
`OptOut@privacycompliance.biz`, naming all fourteen brands and the eight gaps.

**Related:** §109, §97 (DROP is California-only), `_DEFLECTIONS.md` §61 (the
deflection that is a schema rather than a decision).

---

## §111
### Both addresses this company filed with the state are dead

ResearchUSA's California data-broker registration lists
`privacy@researchusallc.com` as its consumer contact. It returns
550 "address couldn't be found." DatabaseUSA's filing lists
`privacy@databaseusa.com`. Same 550.

In both cases the domain is healthy and the MX records resolve — Intermedia
Exchange, the same tenant for both — so **every domain-level deliverability check
passes.** `check_email_domains.deliverable()` returns True for both. The mailbox is
what does not exist, and nothing short of sending a message finds that out.

That is the §88 pattern, but the detail that matters here is *where the address came
from.* This was not scraped off a footer or guessed from a pattern. It is the
address the company itself typed into a regulator's form as the place consumers
should write. Our registry even records `email_verified: true`,
`email_verified_by: ca_data_broker_registry` — and the verification was real. The
filing does say that. The filing is just wrong.

ResearchUSA's older 2020 filing lists a web route too, `ccpa-optout.com/rsusa/`.
That 404s. The 2024 filing's route, `privacycompliance.biz/researchusallc-ccpa/`,
is the only one of the three that works.

**So of the three consumer routes this company has filed with a state regulator
across its registration history, two are dead, and nothing in the registry marks
which is current.** Filings accumulate. Nobody revalidates them. A consumer working
from the published registry — or a tool doing it at scale — fails two times in
three and has no way to tell a dead route from a route that is ignoring them.

This is checkable by anyone, cheaply, at scale: resolve every address in every
state registry, send nothing, and count the 550s. It is the kind of sweep a
regulator could run in an afternoon.

### The year-suffixed address, and why registries hold the wrong one

`dataprivacy@listmatch.com` — the address on Email Marketing Services' California
registration — bounces 550. Their own privacy page publishes
**`dataprivacy2026@listmatch.com`**.

The address carries a **year**. It rotates, and the registry filing keeps whichever
year was current when the form was submitted. Nothing is wrong on their side except
that nobody re-filed; the live address is published, findable, and one character
class away from the dead one.

This is the second sighting. `check_mailto.py` exists because SourceIT's privacy
policy linked the visible text `dataprivacy2026@…` to a `mailto:` of
`dataprivacy@…` — the same rotation, failing in the same direction. Two independent
companies with the same convention is enough to make it a rule rather than an
anecdote:

> **When a filed privacy address bounces, before concluding the broker is
> unreachable, check the company's own privacy page for a year-suffixed variant of
> the same local part.** It costs one fetch and it recovered a live channel here.

Worth generalising slightly: a bouncing address is not evidence that a company has
no privacy contact. It is evidence that *the address you have* is stale. The
registry is a snapshot of a form submitted once; the website is maintained.

`data@emerges.com` bounced in the same batch, from the same cause and without the
same recovery — the domain's Google Workspace MX is healthy, the mailbox is simply
gone, and their older filing offers only a named individual's address, which is what
§88 is about. That one became a handoff to the opt-out page instead.

**Related:** §88, §92 (null MX), §107, §109.

---

## §112
### Seven brands, one refusal, word for word

Writing to a people-search site's support address gets this back:

> "This email address is dedicated to customer service inquiries and is not
> intended for privacy-related requests. We do not process privacy requests
> received via email."

We have now had that text back **character-for-character identical** from seven
brands: PeopleSearchNow, Phonebooks, AdvancedBackgroundChecks, FastPeopleSearch,
SpyDialer, TruePeopleSearch and FamilyTreeNow.

Four of those seven are named on Mississippi Tornado Alley LLC's California
registration. **Three are not.**

So this is a third family-fingerprinting technique, and it has a different reach
from the other two:

| Signal | Strength | Finds |
|---|---|---|
| Shared mail tenant (§89) | circumstantial — shared hosts exist | who runs the mailboxes |
| Compliance-portal menu (§109) | the operator's own client list | who the vendor answers for |
| Identical support boilerplate | strong, but ambiguous in one specific way | who shares a *support desk* |

The ambiguity is real and worth stating rather than papering over: identical
boilerplate can mean one operator, or it can mean two operators using the same
support vendor's canned reply. The reason to act on it anyway is that the two
possibilities have the same next step — **ask the estate you already know about
whether the unattributed brands are theirs**, and offer them the vendor explanation
as an out. Either answer moves you forward, and only silence does not.

We sent exactly that on 2026-08-26 to `privacy@mtalley.zendesk.com`, quoting the
boilerplate and naming the three outsiders.

**The second thing this catches.** A brand that sends this reply has stated in
writing that email does not reach its privacy function. That retroactively weakens
every `submitted` status resting on an email to it. Check each one before
downgrading, though — five of our six looked wrong and turned out to be fine:

- three were separately covered by the consolidated letter to the estate's
  *privacy* address, which is a different channel and does work;
- two had on-screen confirmed self-service submissions.

Only **SpyDialer** had nothing underneath — its `submitted` had been adopted from a
shared ledger with the note *"another agent recorded submitted, no detail is
carried across"*, and the sole reply we have ever had from it is the refusal.
Downgraded to `manual_required` and staged against the real form.

The lesson is not "downgrade on sight." It is that **a refusal template is a reason
to re-check every status that rests on that channel**, and the check has to look at
what each status actually rests on, one at a time.

### Update, same day: the estate address sends the template too

The letter asking Mississippi Tornado Alley whether SpyDialer, TruePeopleSearch and
FamilyTreeNow were theirs got an answer — not to the question, but better.

`privacy@mtalley.zendesk.com` — **the address on their own California data broker
registration** — replied with the identical customer-service refusal macro, and
signed it:

> *"Regards, FastPeopleSearch Customer Support — support@fastpeoplesearch.com"*

Every link in it points at fastpeoplesearch.com. The three replies from MTA,
TruePeopleSearch and FamilyTreeNow arrived **within four minutes of each other**,
from one Zendesk, on one shift, from one macro.

So the family question is settled by the signature block rather than by an answer.

**And it breaks a conclusion drawn earlier the same day.** The reasoning above said
five of six statuses were sound because *"three were separately covered by the
consolidated letter to the estate's privacy address, which is a different channel
and does work."* It is not a different channel. It is FastPeopleSearch's support
desk under another name, and it refuses the requests it is registered to receive.

Eight statuses downgraded from `submitted` to `manual_required` on that basis.
TruePeopleSearch and FamilyTreeNow were **not** downgraded — they rest on on-screen
self-service confirmations from 2026-08-18 and stand on their own evidence, which is
the same per-status check that was right this morning and is still right now.

**The lesson is narrower than "check your statuses".** It is that *"we wrote to the
corporate parent's privacy address"* felt like stronger evidence than *"we wrote to
a brand's support desk"*, and was treated as such — when the only thing actually
established was that a **different string** had been used in the To: field. Whether
it reached a different desk was never tested until the desk answered.

**Related:** §89, §109, §103, §118, `_DEFLECTIONS.md` §63, `_FAMILIES.md`.

---

## §113
### The send path could not see what the tracker already knew

`saha_ventures` was marked `unreachable` on 2026-08-25 with the note *"contact
domain publishes no MX and no A record — nothing can be delivered... marked before
spending a send."* On 2026-08-26 a letter went to `ops@findtrueowner.com` and
bounced.

Nobody ignored the note. The note was in `removal_status.json`, and the send path
reads `brokers.json`. **The knowledge and the decision lived in different files.**

That is the general shape, and it is worth naming because it will happen again in
other forms: a fact learned expensively during one request gets recorded against
*that request*, while the machinery that would have used it consults the
*registry*. Per-request memory does not protect future requests.

The same split explains the more interesting half. `check_email_domains.deliverable()`
tests a domain — NXDOMAIN, null MX — and it is right about all of those. It cannot
see a **dead mailbox** on a healthy domain, and that is the commonest failure we
have: `privacy@researchusallc.com` and `privacy@databaseusa.com` both return 550
while their domains resolve and their MX hosts answer. Both are the addresses those
companies filed with California as their consumer contact.

The obvious tool for this is an SMTP `RCPT TO` probe — open a conversation, ask
about the mailbox, hang up before `DATA`, send nothing. **It does not work from
here: outbound port 25 is blocked.** Worth knowing before building it, and worth
recording so nobody builds it twice.

What does work is remembering. A bounce is expensive to learn and free to write
down, so `data/dead_addresses.json` now holds every address observed to hard-bounce
with the code and date, and `queue_batch.py` refuses to send to anything on it. Backfilled
with 26 addresses from the mailbox history.

**A reconciliation, while we were in there.** Every hard-bounced address was checked
against the tracker to find statuses resting on a dead channel. Two looked wrong
and both turned out to be fine: DatabaseUSA's `submitted` came from a portal
submission on 2026-08-18, not the bounced letter, and ROC Advertising had been
resent to a working first-party address after its vendor address died. **Zero false
statuses** — which is the answer worth having, and only checkable because each
`submitted` records what it rests on.

### And a third state: deferred forever, never bounced

A letter to Adrea Rubin Marketing and Calibrant Digital drew Gmail **deferral**
notices over three days — *"will retry for 47 more hours"*, then 45, then 22 — and
then nothing. No permanent failure notice ever arrived, and the retry window closed.

Gmail does not notify on eventual success. So this is neither a delivery nor a
bounce: it is **the absence of evidence in both directions**, and from inside the
tracker it looks exactly like success.

That matters because the working assumption everywhere else in this project is that
silence from a broker means they received the letter and chose not to reply. Here
silence may mean the letter never arrived. The tell is the deferral notices, which
are easy to skim past because each one says the system is still trying.

`calibrant.com` publishes **no MX record at all**, so mail falls back to the A host
under RFC 5321 — the same shape as `4-eyes.ai` above, except deferring rather than
refusing outright. A domain with no MX that defers for three days is very unlikely to
be accepting mail.

**The rule:** a deferral notice is worth recording when it arrives, not after the
window closes. Once the retries stop, the evidence stops with them — there is no
later moment at which the outcome becomes knowable.

**Related:** §88, §92, §111, §103.

---

## §114
### Two planners, one queue, and only one of them knew the rule

`queue_batch.py` has held duplicate letters for a while: *one address, one letter*.
State filings register corporate families under a single contact, so several rows
in the registry share a mailbox, and left alone the queue writes to that desk once
per row.

`send_plan.py` — the newer planner that decides supplements-versus-new-brokers —
did not have the rule. So it offered `ansonia_credit_data` and
`austin_consolidated`, both resolving to `usprivacy@equifax.com`, a desk that
already has an open thread. Ported the guard across; **it immediately held
seventeen brokers.** Seventeen letters that would have gone to mailboxes already
in conversation with us.

This is the same defect as the `supplement_skipped` divergence found earlier the
same day, and that is the point worth recording. When a rule lives in one of two
planners, the safe one is not the one that runs — **the unsafe one is**, because
you reach for whichever planner answers the question you are currently asking, and
the guard you are not thinking about is exactly the one you need. Two code paths
that decide the same thing must share the decision or they will drift, and the
drift is invisible until something goes out.

### The better letter hiding inside the guard

Skipping a duplicate is the defensive half. The other half is that a shared address
is an opportunity.

`operations@ignitevisibility.com` is the published privacy contact for 33 Mile
Radius, Keyword Connects and Remodeling.com. Three near-identical letters to that
desk read as a mail-merge and invite one reply covering whichever brand the reader
happened to open. **One letter naming all three** makes the scope explicit and lets
you ask the question that matters:

> If those are separate controllers with separate files, please say so and I will
> write to each. If they share an index, one answer covering all of them is
> exactly what I am asking for — please confirm against each by name, because a
> reply naming one brand leaves me unable to tell whether the others were looked
> at.

`supplement_identifiers.py` now groups candidates by address and names the siblings
in the body. Four letters this morning covered seven brokers, and each one asks for
a confirmation that can be checked brand by brand.

**Related:** §109 (families from a portal menu), §112 (families from a support
template), `_FAMILIES.md`.

---

## §115
### The mail client rewrote the first line of the letter

A supplementary letter to Whitepages went out opening:

    To the Privacy Officer at https://www.google.com/url?q=http://411.com&
    source=gmail&ust=1787832692238000&sa=E,

Gmail's linkifier found the bare domain in the salutation and **replaced the
visible text** with a tracking redirect. Not a link with sensible text — the URL
itself, as the first line of a privacy request, which is precisely the letter where
looking legitimate matters. Corporate mail filters also score `google.com/url`
redirects, so the cost is not only that it reads badly.

Nothing in the repo did this. The letter was correct when generated and correct
when handed to the send tool. The rewrite happened in the transport, which is the
one part of the pipeline none of the checks look at — `redact.py` reads what we
wrote, `validate.py` reads the registry, and neither reads what actually left.

**Tested rather than guessed.** Same text sent both ways to our own mailbox:

| | `411.com` in salutation | `Remodeling.com` mid-sentence |
|---|---|---|
| plain `body` | becomes the redirect URL | untouched |
| `htmlBody` | `<a href="…">411.com</a>` — text intact | untouched |

So the trigger is narrow: Gmail only rewrote the token it was confident was a
hostname, and left two other bare domains alone in the same message. Narrow is not
the same as predictable, though, and working out which names are safe is more
fragile than simply not sending plain text.

**Fix.** `scripts/letter_html.py` renders a plain-text letter as HTML preserving
the hard-wrapped lines and the indentation that the identifier lists depend on, and
both generators now emit `html_body` alongside `body`. Send the HTML one. The link
wrapper is unavoidable and harmless; losing the visible text is neither.

**On the letter already sent:** not resent. Whitepages had already opened ticket
#5460448, so a resend would be a duplicate to a desk already in conversation — the
exact thing §114 is about. Sent a two-sentence correction inside the existing
thread instead, saying the salutation was mangled in transit and there is no link
to click.

**The general point.** Twelve broker names in the registry are bare domains, and
sibling-brand lists add more. But the lesson is not "handle these twelve." It is
that a pipeline can be correct at every stage it controls and still deliver
something wrong, and the only way to find that out is to look at what **arrived**
rather than what was generated. We only caught it because the acknowledgement
quoted our own subject line back.

**Related:** §114, §88.

---

## §116
### Two agents on one mailbox, and the useful division of labour

Two Claude sessions have been working this repo concurrently since 2026-08-24,
sending from the same mailbox and committing to the same branch. That was not
planned, and the first evidence of it was a rejected `git push` (§94) followed by
letters going out that no tick of ours had sent.

The failure modes are real and we hit several: a letter sent to an address the
tracker had already marked `unreachable` (§113), a `submitted` recorded against a
bounced send, and a rebase conflict where one session described a hard-bouncing
mailbox as verified while the other had just watched it 550.

But the sweep that prompted this note found the opposite of what it expected.
Working through every unread broker reply older than a day — fifteen threads —
**thirteen had already been read, answered and recorded** by the other session,
several within minutes of arrival. Only two statuses were stale.

**So the contention is not over the work; it is over the same work.** Both sessions
naturally reach for the newest reply, because that is the most obviously actionable
thing in the inbox. Two agents racing the same queue produce duplicate replies to
one desk, which is the one thing this project spends most of its effort avoiding.

**The division that actually works** is by *kind* rather than by *item*:

- Reply-handling is inherently serialised by the inbox and is handled fast. Racing
  it adds risk and no coverage.
- Structural work is not: family discovery from portal menus and support
  boilerplate (§109, §112), the guards in the planners (§114), the dead-address
  list (§113), the transport bug (§115). None of that is visible in the inbox, none
  of it is something two agents would collide on, and all of it compounds — a guard
  written once holds for every future send by either session.

**The check that makes this safe** is cheap and should stay in the loop: before
replying to a thread, look at whether the tracker already has a note dated after
the reply arrived. If it does, the other session has it. Move to the structural
queue instead.

**Related:** §94, §113, §114.

---

## §117
### Twenty-six third-party opt-out hosts, and what the biggest one hides

After the privacycompliance.biz find (§109), the obvious next question was how many
*other* brokers route their opt-out to a domain they do not own. Answer, from the
registry: **26 distinct third-party hosts**, and the distribution is not what the
portal-menu story would predict.

| host | brokers routed to it |
|---|---|
| infotracer.com | **53** |
| onetrust.com | 11 |
| truthfinder.com | 9 |
| peopleconnect.us | 5 |
| privacycompliance.biz | 5 |
| intelius.com | 5 |

`onetrust.com` is a compliance SaaS with thousands of unrelated customers — a shared
*vendor*, not a family, and grouping on it would be the Mimecast mistake from §89.
The rest are brokers hosting their own siblings' opt-outs, which is the real signal.

**InfoTracer at 53 was already handled well**, and it is worth saying so: one ticket
(537420) carried a scope clarification covering "all InfoTracer properties including
the 46 state arrest-record sites," and that coverage was propagated to every row.
That is exactly the right shape, and it was done before this sweep.

**What the sweep found was the edge of it.** Five sites routed to
`infotracer.com/optout` had no status at all — texasarrests.org, uswarrants.org,
usrecords.net, govwarrantsearch.org, affordablebackgroundchecks.com. Texas, missing
from a list of forty-six state arrest sites, is the tell: the propagation was done
by hand against a list, and the list was one short.

**And the roster was never split.** InfoPay, Inc.'s California filing names twelve
brands in a single field — InfoTracer, GoodCar, PropertyChecker, EntityCheck,
Sentinex, CourtCaseFinder, StateCourts, ThePublicIndex, IDStrong, CourtRecords,
StateRecords, RecordsFinder. `_FAMILIES.md` already warns that the name field is
often a brand list. This one had been imported as a single row, id
`infotracer_goodcar_propertychecker_entitycheck_sentinex_cour`, **with no status** —
seven of the twelve brands existed nowhere else in the registry.

So the phrase "all InfoTracer properties" was doing more interpretive work than a
scope clarification should. GoodCar is an InfoPay property; whether it is an
*InfoTracer* property is exactly the kind of thing a support agent resolves in
whichever direction is less work.

**The fix is not to assume in our favour.** Fourteen rows are now tracked, but
against a letter that names every brand and every missed site explicitly and asks
one question: does one suppression cover them all, or are some separate controllers?
Either answer closes the ambiguity; assuming the generous reading would have left
fourteen `submitted` statuses resting on a phrase.

**A fault report went with it.** The InfoTracer opt-out form takes first name, last
name, state and city — nothing else. A name-and-city search cannot reach records
keyed to identifiers the consumer no longer uses, and those are precisely the
records they cannot find in order to ask for removal. The form's shape decides the
ceiling on what any request through it can achieve.

### The unbranded site is the one that gets missed

Applying the same sweep to the PeopleConnect brands found five sites that carry
**no PeopleConnect branding at all** and yet send their opt-out requests to a
PeopleConnect page:

    backgroundhawk.com, northcarolinapublicrecords.org,
    southcarolinapublicrecords.com, recordspage.org
        -> truthfinder.com/opt-out/v2/submit/
    peoplefind.com  -> intelius.com/privacy-center

None was tracked. And they are the dangerous shape: a suppression recorded under
seven brand names, where the consumer's record is served by an eighth site not on
that list, is not a suppression — the listing keeps appearing under a name nobody
checked. Asked directly whether the existing suppression covers them, and offered
the alternative that they may be separate businesses merely using the same opt-out
page, which is entirely possible.

### A false family, caught by checking

The first pass at this grouped fifty `*courtrecords.us` domains as one family
routed to `courtrecords.us`. They are not. The match was a **substring** —
`alabamacourtrecords.us` contains the characters `courtrecords.us` — and each of
those sites has its own opt-out page on its own domain. Checking one URL was enough
to see it.

That is §89's asymmetry in a new costume, and worth repeating because the cost is
one-directional: a wrong grouping produces a letter claiming a relationship that
does not exist, in the same paragraph where we ask the recipient to be precise.
Match on registered domain, never on substring, and verify one member before
believing the group.

**Related:** §109, §112, §89, `_FAMILIES.md`.

---

## §118
### The subsidiary that registered separately and was never written to

The opt-out-host sweep (§117) joined brokers on where their *form* lives. The same
join on where their *mail* goes finds a different population: **42 untracked
brokers share a contact address with a broker we have already written to.**

They are not duplicates. They are separately registered legal entities that filed
under a shared corporate privacy address:

| address | tracked | untracked siblings |
|---|---|---|
| usprivacy@equifax.com | Equifax | Ansonia Credit Data, Austin Consolidated Holdings, DataX, **Equifax Workforce Solutions**, PayNet |
| privacy@altrata.com | BoardEx | Boardroom Insiders, Relationship Science, Wealth-X, WealthEngine |
| operations@ignitevisibility.com | 33 Mile Radius | EverConnect, Five Star Rated |

`queue_batch` correctly refuses to send to these — one address, one letter (§114).
But refusing to send is not the same as being covered, and the gap between those two
is where a subsidiary quietly falls out of the campaign. **The guard that stops the
duplicate also stops the coverage**, and nothing notices, because the row simply has
no status rather than a bad one.

**The fix is a scope addendum, not a new letter.** One message into the thread
already open, naming every sibling and asking a single question: *does my request
reach them, or is each a separate controller that merely files under a shared group
address?* Both answers are useful and neither can be guessed at from outside.

### What the Equifax roster turned up

`Equifax Workforce Solutions LLC` **registers as a data broker in its own name.**

That sits awkwardly beside Equifax's reply on the open thread, which describes The
Work Number as *a processor for the Businesses who utilize our service* and routes
access, correction and deletion to the employer.

Broker registration describes a business that collects and sells personal
information about consumers **with whom it has no direct relationship**. That is a
controller's description. A processor acting for employers is not usually the thing
that registers. The registration and the reply appear to describe two different
roles, and which one is right decides where the request should go — so it was
raised as a factual inconsistency to resolve rather than a point to win.

This is only visible because the roster was enumerated. A sibling list is not just
extra coverage; it is a **cross-check on what the parent tells you about itself.**

### And the letter meant to fix it had the same bug

The grouped supplement built this morning (§114) names a mailbox's sibling brands in
the body, so one letter covers a whole family. It named two of 33 Mile Radius's four.

The sibling list was built from the **supplement candidate list** rather than from
the registry. A supplement candidate is by definition a broker that has already been
written to — so the brands the letter named were exactly the ones that least needed
naming, and **EverConnect and Five Star Rated, which had never been contacted and
never would be, were silently dropped.**

The two guards compose into a hole. `queue_batch` will not write to them because the
address is already spoken for. The supplement letter will not name them because they
have no prior contact to supplement. Each rule is right on its own, and between them
a broker becomes unreachable by any path — with no status to show for it, because
nothing failed.

Fixed by keying the sibling list on the whole registry, and verified against a live
candidate: Alliant's letter now names Alliant Cooperative Data Solutions LLC, which
it previously could not have. A correction went to the 33 Mile Radius thread naming
the two omitted brands.

### One more level down: same company, different mailbox

Exact-address matching still missed the near-duplicate. `ace_agents` registers its
privacy contact at **admin@academixdirect.com** and `academixdirect` at
**tp-compliance@** on the same domain — two rows, two mailboxes, one company reading
both. Neither guard fires, because the strings differ.

So the grouping now also matches on the company's **own mail domain**, and one
letter goes to the compliance desk naming both brands.

**With one restriction that matters more than the feature.** Only a first-party
domain counts. A shared domain at `zendesk.com`, `onetrust.com`, `freshdesk.com` or
`gmail.com` means a shared *vendor*, not a shared company — grouping on those is
exactly the Mimecast error from §89, and it would put a claim in the letter that is
simply false. The generic list is explicit in the code for that reason: the failure
mode is not a wasted send, it is telling a company that an unrelated business is
theirs, in the same paragraph where we ask them to be precise.

**Related:** §114, §117, §112, `_DEFLECTIONS.md` §63.

---

## §119
### The best reply we have had, and the gap it disclosed about itself

BookYourData answered a four-part request by taking the parts in order and saying,
in their words, *"what is actually true rather than a general assurance"*:

- they **listed the addresses searched**, by name;
- they said it was **a complete check of our database rather than a sample**;
- they separated the **exclusion entry from the deletion**, and explained that the
  exclusion is the part that lasts — *"if any of those addresses reaches us later
  from another data source, it is matched against the list and dropped rather than
  added. A one-off deletion cannot do that on its own"*;
- they answered the onward-disclosure point honestly (nothing held, so nothing to
  direct);
- and then, unprompted, they **volunteered what they retain and why** — the
  addresses, the name, the request type and the date, *"nothing else, and none of
  it is used for any other purpose"* — and offered to delete that entry too, **with
  the consequence stated**: *"deleting the entry itself would remove the only thing
  that recognises your addresses, and the protection would quietly lapse."*

That last paragraph answers the suppression-hash question from §90 before it was
asked, and answers it in the only way that makes the consumer's choice a real one:
by naming the cost of the other option.

**And then the gap.** They listed **seven** addresses. The letter listed **twelve**.
The five current Gmail addresses were not searched.

This is the third time this month an enumerated confirmation has caught an omission
(§96, §103). It is worth stating the mechanism plainly, because it is the single
most useful thing in this file:

> A reply saying *"we hold no record of you"* and a reply saying *"we searched these
> seven and hold no record"* are **indistinguishable in their conclusion** and
> completely different in what they let you check. The first is unfalsifiable. The
> second told us, in one glance, that five identifiers were never looked at.

The company that is most forthcoming is therefore the one whose mistakes you find.
That is an argument for asking every broker to enumerate — not because the honest
ones are suspect, but because **only the enumerating ones can be audited at all**,
and an unaudited "no records found" is not evidence of anything.

### A second axis: enumerate the RIGHTS, not just the identifiers

BookYourData enumerated the *identifiers searched* and revealed that five of twelve
were missed. ActivImpact enumerated something different — the **request types
processed** — and revealed a different kind of gap:

> *"Here are the request types we processed:*
> *1. Please do not sell my personal information*
> *2. Please do not use my personal information for targeted ads"*

Two items. The letter asked for four. **Deletion is not on the list**, and neither is
forward-looking suppression.

An opt-out and a deletion are not substitutes: the first leaves the record in place
and restricts what may be done with it, the second removes it. A confirmation reading
*"your privacy request has been processed"* would have covered both readings and
settled neither. Because they listed, the omission is visible in one glance.

So the enumeration ask should cover **both axes**: which *identifiers* did you
search, and which *rights* did you action. A request can be complete on one and
silently partial on the other.

**One thing even this reply could not cover.** An address-keyed exclusion list
cannot catch an address that does not exist yet. A B2B file is frequently keyed to
a work address *constructed* from a name and an employer — `first.last@employer` —
which the subject has never owned and cannot supply. So the follow-up asked for a
**name-based** exclusion alongside the address-based one. The exclusion list is only
as good as the key it is indexed on.

**Related:** §96, §103, §90, §108.

---

## §120
### Our own tool scraped a stranger's email address

`discover_contacts.py` (§ preceding commit) looks for a published privacy address on
the sites of the 122 route-less brokers that at least have a domain. The first full
run returned **10 usable-looking addresses out of 122**, and triaging them honestly
is more instructive than the hit rate:

| finding | verdict |
|---|---|
| `privacy@zetaglobal.com`, linked on their own privacy policy | **the one real result** |
| `leads@`, `team@` on their own domains | wrong function, sales desks |
| `accessibility@ziprecruiter.com` | right domain, **wrong function entirely** |
| four addresses on *other companies'* domains | correctly flagged OFF-DOMAIN |
| `example@domain.com` | literal placeholder text on the page |
| a named individual's work address at a large company | **should never have been emitted** |

That last row is the one that matters. The tool scraped a real person's name-based
work address out of a page, and the next steps in the pipeline would have written it
into a **public repository** and possibly written *to* it. A private individual who
has nothing to do with this request would have had their personal data republished
by the project that exists to get personal data taken down.

Nothing malicious and nothing exotic — the ranking function preferred role prefixes
but *fell back* to whatever it found when none existed. A preference is not a
constraint, and the difference only shows up on the inputs where the preference
fails.

**The fix is a rule, not a better ranking.** An address is now reported only if its
local part matches a known role prefix — privacy, dpo, dsr, optout, compliance,
legal, gdpr, ccpa. If nothing on the page matches, the answer is *nothing found*.
That is the script's own doctrine applied to itself: a false confirmation is worse
than a null, because a null sends you to look again and a wrong address does not.

Re-verified after the change: it still finds `privacy@infotracer.com`,
`privacy@spokeo.com` and `privacy@zetaglobal.com`, and now returns nothing for
ziprecruiter, unity and socialcatfish. **Nine of the ten original results were
rejected and the one real one survived** — which is the right shape for a tool whose
output becomes a letter.

### The honest yield

One usable address from 122 domains. This is not the unlock it looked like: most of
those sites either block automated fetches, publish no address, or route everything
through a form. The 280 route-less rows are mostly going to stay route-less, and the
useful conclusion is that **they should be counted as leads rather than as brokers
remaining** — otherwise every progress figure is measured against a denominator that
includes companies nobody can write to.

The one result was worth having, though. Zeta Global runs a large identity graph and
had never been contacted at all.

**Related:** §117, §108, `_DEFLECTIONS.md` §67.

---

## §121
### Two forms, split along the same seam as the data, and the join belongs to neither

Zeta Global describes its own holdings accurately:

> "Some of the data we maintain is linked to your email address, and some is linked
> to cookies that may be present on your browser."

And then offers **two different request forms** — a OneTrust DSAR form for the
email-linked data, and a separate page for the cookie-linked data.

Both forms work. Neither is a deflection. But in an identity business the asset is
not either side: it is **the edge asserting that this email and this cookie are the
same person.** That edge is not email-linked data, and it is not cookie-linked data.
It is the join, and the request mechanism has been partitioned along exactly the
seam where the join sits.

So a consumer who diligently completes both forms may have cleared the two endpoints
and left the graph able to reconnect them the next time either identifier arrives
from a supplier. From outside there is no way to tell, and **nothing in either form
has a field to ask.**

This is §90's suppression-hash question in a new form, and it generalises: whenever a
company splits its request surface by data type, ask which surface owns the
relationships *between* the types. The answer is often that nobody wrote a form for
it, because a relationship is not the kind of thing a DSAR form is shaped to
describe.

**Two more limits worth asking about at any cookie-based opt-out:**

- A cookie form can only reach cookies **on the browser being used**. A cookie or
  device identifier on a browser abandoned years ago, or a replaced phone, is
  unreachable by construction — and is still an identifier linked to the person in
  the graph. The form's reach is bounded by the consumer's current device, while the
  data's reach is not.
- A form keyed to a **typed** email address may return an accurate answer to the
  wrong question if the company holds hashes. Ask them to hash the address
  themselves; they have the function and you have supplied the input.

### And an address that both refuses and invites

The same message contains:

> "These requests cannot be made through privacy@zetaglobal.com."

and, four paragraphs later:

> "If you can't find what you need using the links above, please contact
> privacy@zetaglobal.com."

We did exactly that — quoted both lines back, said we were relying on the
invitation, and offered to stop if the refusal was the operative sentence.

**The reply came back 83 seconds later, byte-identical.**

So the address is a pure autoresponder, and the sentence *"if you can't find what
you need using the links above, please contact privacy@zetaglobal.com"* points at a
mailbox whose only behaviour is to send that sentence. **The escape hatch is a
referral cycle of length one.**

That is worth naming, because it is not the ordinary portal deflection. A portal
deflection redirects you somewhere that exists. This one offers a route for the case
the forms cannot cover, and the route returns you to the offer. Nobody built it that
way on purpose — an autoresponder was pointed at an address, and the text it sends
names that address — but the effect is that the one question the forms have no field
for has **no channel at all**. Not refused. Unaskable.

**The practical rule:** a second identical reply is proof of an autoresponder, and a
third is guaranteed. Stop writing, record that the channel is closed, and treat the
forms as the only route — while noting in the record exactly which question was left
unanswerable, because that gap is the finding.

**Related:** §90, §112, `_DEFLECTIONS.md` §63, §69.

---

## §122
### We finally looked, and the confirmed removal was still listed

`verify_removals.py` exists because *a submission is not a removal*. It had never
been run against a live search. Running it produced two results and both are
instructive — one about a broker, and one much larger about the file itself.

**Radaris.** Status `confirmed`. Re-approved a removal earlier today with the words
*"the removal may take up to 24 hours."* A search seven hours later returns a live
results page.

The count of same-name matches is weak evidence on its own — it is a common name.
The strong evidence is the **city facet in the sidebar**. It lists the towns from
the prior-address history, in a filter panel built from the matched records. Three
unrelated namesakes do not produce a facet list that mirrors one person's address
history. **The facet is derived from the record, which means the record is there.**

That is worth keeping as a technique: on a people-search results page, the filter
sidebar is often a more reliable presence test than the visible cards, because it is
generated from the underlying rows rather than from the rendering.

**Not downgraded — yet.** Today's stated 24-hour window has about sixteen hours left.
Downgrading inside a window the broker asked for would be unfair, and it would also
throw away the more interesting question, which is whether they keep it. Re-check
after the window closes. If it is still listed then, this is a `confirmed` that did
not hold, at the broker with the strongest reappearance reputation in this file.

### The re-check, 2026-08-27: it did not hold

Checked five minutes after the 24-hour window closed. **Still listed.** The search
returns *"3 people found"*, and the city facet has if anything grown — it now lists
the current town alongside six others, and those six are towns from the prior-address
list, in the order that list runs. Essentially the whole address history, rendered as
a filter.

So `radaris` is downgraded from `confirmed` to `submitted`, and it is **the first
confirmed status in this project demonstrated not to have held.**

Two things make that worth more than one broker's failure:

**It was only findable because someone looked.** The confirmation email was
unambiguous, dated, and wrong. Nothing in the correspondence would ever have revealed
it — no bounce, no refusal, no silence. The tracker would have carried `confirmed`
indefinitely, and every summary count would have included it as a win. **A status
derived from what a company said is a claim; only a search is evidence.**

**And it retroactively weights the deletion-versus-suppression question.** That
question has been asked of nearly every broker on the theory that a deletion without
forward-looking suppression is undone at the next ingest. This is the first
observation consistent with that theory actually happening — which is why the
follow-up asks it directly rather than simply re-filing the request, and offers
Radaris the out of saying plainly that suppression is not something they do.

**The methodological rule:** re-check every `confirmed`, and re-check it *after* the
broker's own stated window rather than before. Being scrupulous about their timing is
what makes the result usable — a check run early proves nothing and forfeits the
argument.

**Related:** §90, §119, §123, `_DEFLECTIONS.md` §64.

**Nuwber.** The search URL returns **HTTP 403** to an ordinary request. That is bot
protection, not an answer. Recorded as *verification blocked*, because **a 403 is not
evidence of removal** and recording it as one would manufacture a clean result out of
a failed check — precisely the error this whole file is about.

### The larger finding: 332 of 334 cannot be verified at all

The worklist has 334 brokers due. **Two have a recorded search URL.** Every other
line reads *"search URL unknown — find it on the site."*

So the project can currently answer "did we submit?" for 600-odd brokers and "did it
work?" for two. That asymmetry is invisible in every status count, because
`submitted` and `confirmed` both look like progress and neither is a claim about the
present.

The fix is not more letters. It is recording, at the moment a people-search broker is
first worked, **the route that will later prove or disprove the removal** — which
costs nothing then and is unrecoverable later at scale.

### "Search URL unknown" was the wrong instruction

Chasing that gap turned up a reason 96 of those brokers could never have had one.
The per-state arrest and court-record families search by **POST form**, not by a
constructible URL. Checked directly rather than assumed:

    alabamacourtrecords.us   POST /search/loading/   firstName, lastName, city, state
    alabamaarrests.org       POST /Results           fname, lname, state
    staterecords.org         POST /search/           first_name, last_name, city_name, state_name

So the worklist was telling someone to go and find a URL that does not exist, for a
third of the list. It now says what is actually true — *a form post, not a link* —
and carries the endpoint and field names, matched by domain suffix so one entry
covers every state in the family.

The worklist breaks down as: **2** verifiable by a link, **96** by a form post, **9**
with no public listing at all, and **227** with no route recorded yet. Only the last
number is a to-do. The other three are facts about how those businesses work, and
they were previously all collapsed into one misleading line.

**A note on actually running the 96.** A POST verifier is a small job now the fields
are known, but it means submitting a real name and city to a hundred people-search
sites in sequence. Searching for yourself on one is ordinary; doing it programmatically
across a family is closer to scraping, and the sites are the last place to invite
attention to a name. Worth doing deliberately and slowly rather than as a sweep.

**Related:** §119, §90, `_DEFLECTIONS.md` §64, §66.

---

## §123
### The null that comes with a suppression entry

DataLane's reply, in full:

> *"We are confirming receipt of your email requesting for your data to be removed
> from our system. We assure you we do not have your name nor email in our database
> **and have now flagged your information on our suppression list**."*

Two sentences, and the second one is the rare part.

**Almost every "no records found" is a snapshot.** It is true on the day it is
written and says nothing about the next ingest. For a compiled file that rebuilds
from suppliers on a cycle, a null is the least durable answer a company can give —
the record does not exist *yet*, and nothing in the reply prevents it existing next
quarter. The consumer files it as a win and never looks again, which is precisely
when it stops being one.

A null **plus a forward-looking suppression entry** is a different object. It says:
we have nothing, and we have arranged not to acquire you. That is the only form of
null that survives contact with time.

**Ask for it explicitly, in the first letter, and phrase it for the null case.** Not
*"suppress my details"* — which reads as conditional on there being something to
suppress — but *"if you hold nothing today, please add my identifiers to a standing
do-not-add entry so a future ingest cannot create the record."* The template already
does this; DataLane is the first to answer it in the terms it was asked.

### And then stop writing

The same letter promises: *"if you hold nothing about me, please say so — a clean
'no records found' is a useful and acceptable reply, and I will not write again."*

DataLane gave exactly that. So no reply was sent, including no thank-you.

There was a residual thing to ask — they name *"name nor email"* and not the phone
numbers or prior addresses, so the suppression may be narrower than the request. It
is a real gap and it was still not worth writing about, because **the promise is
load-bearing.** The reason a broker gives a straight answer is that a straight answer
ends the exchange. A project that says "this closes it" and then writes once more,
however politely, teaches the next reader of that mailbox that it does not close
anything — and the cost lands on every subsequent letter, not this one.

**Related:** §119, §90, `_DEFLECTIONS.md` §58.

---

## §124
### "Our database can only search using MAID/Device ID"

Quadrant Global, asked directly, answered in one line:

> *"Our database can only search using MAID/Device ID."*
> — Raymund, Quadrant Data Analyst

That sentence is the cleanest artifact this project has produced. It is a
location-data company stating in writing that **its systems cannot be searched by
any key a consumer is able to supply.**

Follow it through. On current iOS the advertising identifier is not displayed to the
user at all and returns as zeros to apps without tracking permission; on current
Android the setting offers to delete the ID rather than show it. So for most people
the required key is unobtainable — and for anyone who has ever reset their ad ID,
everything collected under the previous one is unreachable permanently (§ `_DEFLECTIONS`
§72).

The result is not a refusal, a delay, or a deflection. **The right is unexercisable
by construction**, and the company is not being evasive in saying so — it is being
unusually straight.

### How the answer was obtained

Worth recording, because the method is repeatable:

1. **Ask one narrow question** that has a true one-line answer. Not "please delete my
   data" but *"can your systems be searched by anything other than a MAID?"*
2. **Promise in advance not to argue with it.** The letter said: *"If the honest
   answer is that your systems can only be searched by MAID and no geographic query
   is possible, please say exactly that. I will record it as given and I will not
   argue with it."*
3. **Then keep the promise.** No reply was sent to Raymund's answer and none will be.

A company will tell you something inconvenient if telling you ends the exchange, and
will not if telling you starts one. The promise is what makes the answer cheap enough
to give — and it is worthless the first time it is broken (§123).

### A gap in our own vocabulary

There is no status for this. The tracker offers `pending`, `submitted`, `confirmed`,
`not_found`, `manual_required`, `unreachable`, `failed`, `captcha_blocked` — and not
one of them means *"the company is reachable, willing and honest, and the right
still cannot be exercised."*

It is recorded as `submitted` with the finding in the note, which is the least
misleading option available and still wrong: nothing is in flight and nothing will
arrive. Worth a distinct state if this recurs, because a status vocabulary that
cannot express structural impossibility will quietly file those cases under
"waiting" forever.

**Related:** `_DEFLECTIONS.md` §72, §54, §123, §90.

---

## §125
### Sixteen brokers now refuse email outright, and the pattern has a shape

Counting the tracker for brokers that have stated in writing that they will not
process a privacy request sent by email: **sixteen**, and fourteen of them are now
`manual_required` because no email route survives.

The wording is strikingly consistent — *"we do not accept privacy requests received
via email"*, *"requests submitted by email alone cannot be processed"*, *"email is
not a mechanism used by [company] for privacy rights requests"* — and it spans
completely unrelated businesses: people-search (the Mississippi Tornado Alley
family), workforce intelligence (Lightcast), adtech (Zeta), marketing data (Epsilon),
property data (PropertyReach, CoreLogic), campaign tech (Unearth), retail analytics
(Buxton), automotive (Client Command).

**This is not a family fingerprint.** It is a compliance-vendor convention: a DSAR
portal with identity verification is what the major privacy platforms sell, and once
a company buys one, routing everything through it is the defensible choice. The
sentence is the same everywhere because the product is.

### Why it matters more than the inconvenience

Three consequences, in increasing order of importance:

1. **Every question that is not a form field disappears.** A portal collects an
   identity and a request type. It has nowhere to put *"is the suppression keyed to
   my name or my email address?"* or *"do you hold a derived address I never owned?"*
   — which are the questions that decide whether a removal actually works. §121 is
   the sharp case; this is the general one.

2. **Verification hardens.** Email accepts a letter that argues. A portal accepts
   fields, and increasingly demands a verified identity to fill them — which is how
   `_DEFLECTIONS` §71 (proof of address) and §73 (SSN fragment) arrive. The channel
   change and the verification escalation are the same movement.

3. **The autoresponder makes it non-negotiable.** Zeta, Lightcast and Captiv8 all
   replied in seconds from a `noreply` address. There is no human on the other end of
   the refusal, so there is no one to make the case to. §121's referral cycle is the
   limit case: the escape hatch pointing back at the autoresponder.

### What it changes about method

The email campaign has been the efficient path — one letter, tailored, arguing the
specific business. That path is closing for a growing minority of brokers, and for
those the leverage moves to **the free-text field**, which is why every portal
handoff in the queue now carries the two or three sentences that must go in it.

Worth tracking as a rate rather than a list: sixteen of roughly six hundred contacted
is not yet the norm, but it is concentrated in exactly the largest and most
data-rich companies, which is where the records that matter are.

**Related:** `_DEFLECTIONS.md` §63, §71, §73, §74, §121.

---

## §126
### The opt-out that your own privacy hygiene deletes

Two companies, two technologies, one structure.

**Quadrant** (location data) will only search by mobile advertising ID. That ID is
resettable by design, and both mobile platforms encourage resetting it as a privacy
measure — so everything collected under the previous ID becomes permanently
unreachable by the person it describes (`_DEFLECTIONS.md` §72).

**Semasio** (audience data) is purely cookie-keyed and says so plainly: *"We do not
store names, addresses, phone numbers or email addresses to identify the user within
our system."* Their remedy is a browser opt-out — which is **itself stored as a
cookie.** Clearing cookies, the single most widely given piece of privacy advice,
deletes the opt-out and leaves the tracking free to resume.

**In both cases the action a privacy-conscious person is told to take is the action
that destroys their protection.** Reset your advertising ID and you lose the ability
to request deletion. Clear your cookies and you lose the opt-out. The more diligent
the person, the less durable their remedy.

Nobody designed this. It falls out of using an **ephemeral identifier as the anchor
for a durable right** — the identifier is deliberately disposable because that is
the privacy feature, and the right is attached to it because that is the only handle
the company has.

**What follows practically:**

- **Do the opt-out in the browser actually used**, not a fresh profile. A clean
  profile has no cookie for them to act on, so the opt-out applies to nothing.
- **Record that these are device-bound**, in the tracker and in the handoff. A
  cookie opt-out on a laptop says nothing about a phone, and neither says anything
  about a browser abandoned three years ago whose identifiers are still in the graph.
- **Prefer the central tools where they exist.** Semasio points at NAI and EDAA,
  which cover many companies in one pass. Same fragility, better coverage per click.
- **Never treat a cookie opt-out as equivalent to a deletion** — except where the
  company says otherwise, and Semasio does: *"we delete the data that we have
  received an opt out for."* That sentence is worth asking for by name everywhere
  else, because it converts a preference into a removal.

**One thing Semasio does that is worth copying.** Their access route returns the
**visited URLs** they hold — browsing history, including activity on partner sites.
Most adtech firms describe their holdings as segments or scores; this is the
underlying observation, and it is considerably more sensitive. Where an access route
exists, use it even when deletion is the goal: what comes back defines what deletion
has to cover.

**Related:** `_DEFLECTIONS.md` §72, §121, §124, §54.

---

## §127
### The best technical answer we have had, gated behind a key nobody can obtain

Foursquare, after being pressed twice, answered four questions almost no company
answers. Quoting, because the wording is the point:

> **Deletion mechanics.** *"Deletion is not limited to removing a mapping between
> the submitted MAID and otherwise retained device-level observations… Foursquare
> deletes personal information within the scope of the request that its systems
> associate with the submitted MAID."*

That is the **edges-versus-nodes** question (§121, §90) answered directly: they are
saying the deletion is not merely an unlinking.

> **Persistent suppression.** *"Foursquare may retain limited information necessary
> to document and implement the request, including information used to prevent the
> identifier from being reintroduced… retained for privacy compliance purposes and
> is not used for advertising or audience activation… the request is not implemented
> merely as a one-time deletion that permits the same identifier to be reintroduced
> during a later data refresh."*

That is the **suppression-hash question** — *which of the two lists does my
identifier sit on?* — answered unprompted and in the right direction. It is the
single most important distinction in this whole project, and it is the one almost
every company blurs.

> **The submitted identifier.** *"Providing a MAID through that process does not
> cause it to be used for advertising or other commercial purposes."*

Which addresses the fear that handing over an identifier to exercise a right enriches
the record — the same worry that made the SSN demand in `_DEFLECTIONS` §73
unacceptable. Here it is anticipated and closed.

They also said they do not require government-issued identification, which should be
unremarkable and, across seventeen months of this file, is not.

### And it is still unusable

Every one of those mechanisms is keyed to a **MAID**, which on current devices the
consumer cannot obtain: Apple removed the IDFA from the interface and returns zeros
without tracking permission, and current Android offers to *delete* the advertising
ID rather than display it. An advertising ID is also resettable by design, so
observations held under a previous one are unreachable by the person they describe.

So the honest summary is not "good company" or "bad company":

> **Foursquare has built the mechanism this project keeps asking for, and attached it
> to a key that the more privacy-conscious a person is, the less likely they are to
> hold.**

That is a different failure from every other entry here. Nothing is being withheld,
deflected, or mis-templated. The policy is right and the interface to it is
unreachable — which means the gap is not in any one company but between the privacy
tooling in phones and the identifier model the ad industry still runs on.

**The question that matters most is now outstanding with them:** *if a consumer
resets their advertising ID after opting out, does the suppression still protect
them, or does the new identifier arrive as an unrecognised device?* An answer either
way is worth more than another deletion — it decides whether an opt-out survives
ordinary privacy hygiene (§126).

**Related:** §90, §121, §124, §126, `_DEFLECTIONS.md` §72, §73.

---

## §128
### The honest answer to the suppression question: you cannot have both

Two companies have now volunteered the same trade-off, unprompted, in almost the same
words.

**BookYourData** (§119):

> *"Deleting the entry itself would remove the only thing that recognises your
> addresses, and the protection would quietly lapse."*

**LionShare**, a healthcare data analytics business:

> *"In order to ensure the record remains suppressed in future data refreshes, we
> cannot delete the record in its entirety. Removing the record completely would
> prevent us from maintaining the suppression needed to keep it from being
> reintroduced later."*

This is the real answer to the question this project has been asking everyone, and it
is not the answer the question was designed to catch out. **A durable suppression and
a complete deletion are mutually exclusive.** A suppression list has to hold enough of
you to recognise you; delete that and the next ingest reintroduces the record with
nobody noticing.

So *"we deleted everything"* is either untrue or means the protection has no memory —
and the companies saying it are not necessarily the better ones.

**What to ask for instead.** Take the suppression, say so explicitly, and then narrow
the retention to what recognition actually requires:

> A suppression entry needs identifiers — name, addresses, contact details. It does
> not need the **attributes**. So the trade-off that justifies retaining the record
> does not justify retaining a modelled health attribute, an income estimate, a
> propensity score or an audience segment. Nothing is lost from the suppression by
> dropping those.

That is the follow-up sent to LionShare, and it uses their own reasoning rather than
arguing against it. It is a much stronger position than demanding deletion of the
whole record, because it concedes the point they are right about and isolates the
part they are not.

**And ask the question BookYourData answered without being asked:** is the
suppression file itself licensed or disclosed? LionShare volunteered that theirs is
not — *"LionShare does not share data that resides in our suppression files"* — which
is what makes the retention safe. A suppression list that is itself a saleable asset
is the §90 nightmare, and it is worth one sentence to close.

**Related:** §90, §119, §123, §126, §127.

---

## §129
### The address I called personal was the work address that matched

SalesIntel is a B2B prospecting database. The follow-up letter to them made a
confident prediction:

> *"I ask because the answer is likely **no**, and for a reason that is nobody's
> fault. Every email address I gave you is personal, and SalesIntel is a B2B
> prospecting database — so it is keyed to **work** email addresses, employers, and
> job titles. Searching my personal addresses is very likely an accurate search of
> the wrong index."*

They came back with:

> *"**Yes**, we identified and deleted a legacy record from our back-end systems that
> contained business information related to your position at [a university],
> including your title and business contact information."*

**The prediction was wrong, and it was wrong on facts already in the letter.** One of
the twelve addresses is a university account. It had been in every letter for weeks,
annotated only as *"closed mailbox — a search key only, not a reply address"* — an
accurate note about its deliverability that said nothing about what kind of address
it is. A closed institutional mailbox is still a **work** address, and in a B2B file
it is exactly the key most likely to match.

So the identifier list had been silently mis-typed all along: twelve addresses
treated as one category, when one of them belonged to the other.

**The general error is worth naming.** The argument was built on a real and usually
correct insight — B2B files are keyed to work identifiers, so personal addresses miss
— and then applied without checking whether the premise held for this particular
list. A good general rule, applied without looking at the data.

**What changes:**

- **Classify identifiers by domain type, not by whose they are.** An address at a
  university, a former employer, or any organisational domain is a *work* identifier
  regardless of how personal the use was. It belongs in the part of the letter that
  argues about B2B indexes, not the part that lists personal contact details.

  **Done in the generator**, not left as advice: `make_optout_email.py` now annotates
  any address whose domain is not a consumer mail provider as *"organisational
  address — a work identifier, the kind a B2B file is keyed to"*, alongside the
  existing closed-mailbox note where both apply. The two annotations are independent
  and conflating them is what caused this — one described deliverability, and nothing
  described type. Classification is by exclusion from a consumer-provider list, which
  errs toward flagging: a wrongly flagged address invites a broader search, a missed
  one invites a confident and wrong claim. The supplement generator inherits it,
  since both build the block from the same profile loader.
- **Stop predicting the answer in the letter.** The prediction added nothing — the
  question *"was anything actually found?"* stands perfectly well alone, and being
  wrong out loud costs credibility on every other claim in the same message.

### What they did right, recorded as the standard

Three questions, three direct answers, and the retention enumerated to the field:
*"limited to your first and last name, and the email addresses you provided."* Plus
the downstream question closed unprompted: *"None of our clients have ever accessed
the record."*

That is §128's shape done properly — minimal retention for recognition, stated
precisely enough to check. **No reply was sent**, because the letter promised a
complete answer closes the matter, and writing back to say *"you were right and I was
wrong"* would spend their time for my benefit.

**Related:** §119, §123, §128, `_DEFLECTIONS.md` §76.

---

## §130
### A notification arrives with an ID that maps to nothing

OneTrust sent seven *"a comment has been added to your request"* notifications in one
hour today. Two carried request IDs recorded in the tracker — Epsilon's `VNCPHY7L53`
(Delete) and `HZRTNAEGLM` (Do Not Sell). **Five carried IDs that map to nothing**, and
four more from earlier in the week are equally orphaned.

So there are comments waiting from companies we cannot name.

**The cause was in our own tooling.** `tracker.py --ref` wrote to a single field:

```python
rec["confirmation_ref"] = args.ref     # overwrites
```

One broker, one reference. But Epsilon filed **five** request types in one sitting,
each returning its own OneTrust ID, and only the last survived. Every portal
submission with more than one request type has been quietly discarding references
ever since — and a reference is worthless at the moment you record it and essential
weeks later, when a notification arrives naming nothing but the ID.

Fixed: `confirmation_ref` still holds the most recent, so nothing downstream changes,
and every reference is now also appended to a `refs` list. Epsilon's two known IDs
are recorded; the rest have to come from inside the portal.

**Two things worth generalising.**

**A reference is a join key, and join keys must be kept exhaustively.** The tracker
records *what happened* well — every status carries a note saying what it rests on.
It recorded *what to quote back* badly, because a single slot looked sufficient at
the time each one was written. The asymmetry is that notes are read by us, while
references are read by *them* — and their systems will address us by an identifier we
did not choose.

**Portal submissions need the same discipline as letters.** A letter leaves a thread
ID and a searchable body. A portal submission leaves a bare ID in one email, and if
that ID is not written down against a broker at that moment, the submission becomes
unattributable the instant the confirmation email scrolls out of view. The five
orphans are all portal submissions.

The unattributable IDs are staged as a handoff — one portal login shows the company
name on each, and mapping them back is a few minutes of work that only a person with
portal access can do.

**Related:** §113 (per-request memory not protecting future requests),
`_DEFLECTIONS.md` §59, §65.

## §131

**A right gated behind a key the data has outlived.**
*Outreach — 27 Aug 2026*

Outreach replied at length, and this section is not a complaint about them. Nothing
here is a deflection; every part of it is a defensible design decision, several of
them better-reasoned than anything else in this file. The failure is structural, and
it is worth writing down precisely *because* the company reasoning its way into it
was reasoning correctly.

Their verification rule is the correct one, and stated more clearly than anyone else
has managed:

> verification protects **disclosure**. Access discloses, so it requires
> verification. Deletion and opt-out disclose nothing — they remove or restrict —
> so they do not.

That is right. It is also the cleanest articulation of a distinction most companies
either ignore (verify everything, including deletions, using an identity document) or
collapse the other way (verify nothing at all). Applied to a request with one email
address on it, it produces exactly the right outcome.

Applied to a request with twelve, four of which are addresses I no longer control, it
splits the request into two halves — and the half that most needs answering is the
half that cannot be.

**Why the split falls where it does.** A sales-prospecting platform is fed from
business contact data. The record most likely to exist is the one keyed to the
address a person used at a previous employer or institution. That address is, by
definition, one they no longer receive mail at — that is what "previous" means.

So the verification link goes to the mailbox, and the mailbox is gone. Three of mine
are at consumer services that shut down years ago; one is a university account closed
when I left. No link sent to any of them will ever be opened by anyone, ever, for any
reason.

Which gives the anti-correlation that makes this a structural failure rather than an
inconvenience: **the more likely a record is to exist, the less likely you can be
authenticated to see it.** The addresses that pass verification are the ones I use
daily — the ones a prospecting database is least likely to be built from. The
current-address half of the request is the half that will come back empty.

**This is the same shape as the Foursquare problem, in a second flavour.** There the
right was gated behind a mobile advertising ID: the platform will act on the
identifier its data is keyed to, and modern phones will not show you that identifier
and reset it behind your back regardless. Here the gate is an email address. The
difference is only in *how* the key is lost:

- **Foursquare**: the key cannot be produced at all. You can neither name it nor
  demonstrate control of it.
- **Outreach**: the key can be *named* perfectly — I typed all twelve — but control
  of it cannot be *demonstrated*, because demonstration means receiving mail there.

Generalised: **any verification scheme that authenticates by proving control of an
identifier can only authenticate you for data keyed to identifiers you have not lost
track of.** It is exactly backwards from where the risk is. The profile you most need
to see is the one assembled under a name for you that you have stopped being.

**There is a real escape hatch, and it comes from their own reasoning.** If
verification protects disclosure only, then the deletion right does not need the key
at all. You can be deleted from a record you will never be permitted to see. I have
asked for exactly that — deletion applied to all twelve regardless of what happens
with the verification links — and the request rests on their argument, not mine,
which is the strongest position to ask from.

But look where that lands. The right that survives the gap is the one whose success
cannot be checked, and the right that would let you check it is the one the gap
closes. This is the verification problem from `samba_tv.md` reached by a completely
different route: an outcome you must take on trust, because the mechanism that would
confirm it has been removed for a good reason.

**One narrower ask, which may be the useful part.** The security rationale for
per-address delivery applies to the *contents* of a record. It does not obviously
apply to the *bare fact that one exists*. Telling me a match was found for a defunct
address discloses nothing to an impostor that the impostor did not already assert by
naming the address — but it is the entire difference between knowing a deletion did
something and assuming it did. Whether that ask lands is worth watching; if
existence-disclosure can be decoupled from content-disclosure, it is a general
answer, not a one-company favour.

**A note on how the failure gets recorded.** Their procedural note says an address
unverified after 14 days is closed as *non-responsive*. For a defunct domain that
close is automatic and certain. On a compliance record, "non-responsive" reads as a
consumer who lost interest — the file cannot distinguish *did not bother* from *could
not, structurally, ever*. I have asked for it to be recorded as **address not under
the requester's control** instead. That is not pedantry: aggregate response-rate
statistics built from these records are one of the few external measures of how the
regime is working, and this failure mode is invisible in them by construction.

**Related:** §113, `_DEFLECTIONS.md` §68, `brokers/foursquare.md`,
`brokers/samba_tv.md`.

## §132

**Thirty-one strangers' work addresses, published by us.**
*registry hygiene — 27 Aug 2026*

`discover_contacts.py` was built to find a route for brokers that had none. It
took the no-route case as its whole input set, which meant a broker whose recorded
contact was a named individual — `richard@`, `chirag@`, `paul@` — was never
probed. It had a route. The filter was satisfied.

That is the wrong test, twice over.

**As a route**, a named individual is fragile in a way a role mailbox is not. It
stops working when they change jobs, and it stops working *silently* — the mail is
accepted by the company's server and then goes nowhere, which is the failure this
whole file is about. A privacy request sent to someone who left in 2024 does not
bounce.

**As a publication**, it is worse. This repository is public. Every named contact
in it is a real person's work address, republished by us, attached to a data
broker, in a repo about getting data deleted. The registry entry that put it there
was a state filing; our copy is a second publication with a different audience and
no expiry.

So `--person-shaped` now selects on exactly that: a recorded contact that
`is_role_address()` rejects. It reuses the project's own definition rather than a
fresh heuristic, which matters — an earlier ad-hoc substring check had counted
`askprivacy@` and `usprivacy@` as people.

**Result: 32 of 83 probed domains publish a role address of their own.** Thirty
were adopted outright. One (`stat_resource_group…`) looked off-domain until the
registry filing turned out to name a contact at that same operator's domain
already, which settles it. One (`intentmacro` → `privacy@pharosiq.com`) is a
genuine unknown and went to the handoff queue rather than being guessed at.

**A note on the count, so it is not read as a regression.** Named contacts still on
record now read as **184 of 1,180 (15.6%)**, against a figure of ~146 recorded
earlier. Nothing got worse — 31 were just removed. The number moved because the
measurement did: it now uses `is_role_address()`, the same function that decides
what is safe to record, instead of the looser heuristic that produced the older
figure. Measuring with the canonical definition is the point; a hygiene metric
computed a different way from the rule it is meant to police will drift from it.

**The general shape.** A filter written for one purpose — "which brokers still need
a route?" — silently became the definition of "which brokers are worth looking at".
Every case that already had *an* answer stopped being examined, including all the
cases where the answer was poor. Having a value and having a good value are
different questions, and a not-null check cannot tell them apart.

**Related:** §113, `verify_emails.py:is_role_address`.

## §133

**Sixteen letters that were sent, and did not count.**
*tracker.stats — 27 Aug 2026*

Fourteen letters went out. The submitted count went *down*, from 630 to 628.

`tracker.py stats` built its totals by walking the registry and looking each
broker up in the state file:

```python
for bid in reg:
    s = st.get(bid, {}).get("status", "pending")
```

An inner join, in a report about work completed. Every status row recorded against
an id that later left `brokers.json` — merged into a duplicate, renamed by a
registry rebuild, or an ad-hoc family rollup like `publicinfoservices_family` that
was never a registry entry in the first place — was simply not counted. Nineteen
rows: **16 submitted and 3 manual_required**. Real letters, really sent, really
answered in some cases, invisible in every figure the project has quoted.

It only surfaced because the number moved the wrong way. Fourteen additions
against sixteen silent subtractions nets to minus two, and minus two after sending
fourteen letters is loud. Had the registry churned by exactly the amount added,
nothing would have looked wrong at all.

**Why this is the same bug as §132, one layer down.** There the filter was "which
brokers have no route?", which quietly became "which brokers are worth looking
at". Here the join is "which registry entries have a status?", which quietly became
"how much work has been done". Both take a lookup written for one purpose and let
it define the population for another. Both fail by *omission*, which is the failure
mode no assertion catches, because the dropped rows do not raise anything — they
just are not there.

**The fix is not to make the join lenient.** It is to say the registry is not the
authority on what work was done. `_tally` now counts every status row, registry
entry or not, and returns the off-registry ids alongside so `stats` can name them:

```
19 of these have a status but no registry entry (merged, renamed, or a family rollup):
  atozacademics, atozdatabases, databaseusa_gov, ...
```

Stating the gap is the point. A total that silently absorbs its own exceptions is
worse than one that is visibly imperfect, because the first cannot be audited and
the second invites exactly the check that found this.

**The general rule.** *A record of what happened must not be joined against a
record of what exists.* The first is history and is immutable; the second is a
working index and changes whenever anyone tidies it. Letting the second filter the
first means every cleanup silently rewrites the past.

**Related:** §132, §130 (references as join keys).

## §134

**The repo that publishes other people's addresses.**
*redact.py, scaffold_playbook.py — 27 Aug 2026*

§132 replaced thirty registry contacts that named an individual with the company's
own role address. Recording the fourteen letters that followed scaffolded fourteen
playbooks, and two of them printed the contact straight into a public file:

```
- **Email:** richard@evs7.com (verified)
- Note: Opt-out letter sent by email to richard@evs7.com ...
```

The same problem, one layer downstream, arriving by an automated path within
minutes of the manual one being cleaned up. The redaction gate passed throughout:
it scans for *our* personal data, and someone else's address is not in the profile.

**Three attempts at a rule, and why the first two were wrong.**

*Attempt one: flag any address that `is_role_address()` does not recognise.* 747
hits. That function is a whitelist built to **choose a good route**, and inverting
a whitelist into a publication filter condemns every role mailbox nobody happened
to list — `notice@`, `research@`, `removals@`, `accounting@`, `intelligence@`,
`safety@`. A whitelist and a blacklist are not each other's complement when the
list is incomplete, and it always is.

*Attempt two: same rule, but only over markdown.* 196 hits, still mostly role
mailboxes. Better scope, same broken test.

*Attempt three, shipped: ask whether the local part looks like a person.*
`first.last`, `f.last`, `first_last` — the shapes a filed registry contact
actually takes. 17 hits, 15 of them real, 2 allowlisted (`consumer.documents@`,
`regulatory.licenses@` — role mailboxes that happen to contain a dot).

It deliberately **misses the bare first name** (`richard@`, `chirag@`), which is
the case that started this. Adding bare words takes it back to 196. A gate that
noisy gets switched off within a day, and a gate that is switched off protects
nobody, so the narrow one is worth more than the complete one.

**The bare-name case is handled where it originates instead.** `scaffold_playbook.py`
now masks a non-role contact at the moment it writes the file. That needs no
heuristic at all: the address came from `email_to`, the provenance is known, and
`is_role_address()` is being used for exactly the question it was built for. The
local part is masked and the domain kept —

```
- **Email:** [named individual]@evs7.com (verified)
```

— because *which company*, and *the fact that its only published contact is a
person*, are both things a reader of the playbook needs. The name is not.

**A mistake worth recording, made while fixing this.** Having settled on the
precise rule for the gate, I then ran a bulk masking pass over `brokers/*.md`
using the *broad* rule — the one just rejected — and rewrote 166 addresses across
94 files, destroying documented routes like `removals@radaris.com` and
`data@trestleiq.com`. Reverted and redone with the precise rule: 13 addresses,
9 files. Choosing the right rule and then not using it is its own failure mode,
and the tell was the count: 166 where the analysis predicted 17.

**Still open, and not decided here.** `data/brokers.json` is tracked and public,
and it carries all **184** remaining named contacts, because they are the routes.
Stripping them would break those 184 brokers; keeping them republishes 184 work
addresses. Every one is already published by a state registry, which is a real
distinction but not obviously a sufficient one. That is a judgement about someone
else's data in someone else's repo, so it is flagged rather than taken.

**Related:** §132, §133.

## §135

**A suppression keyed to where I live now.**
*Intelius / InstantCheckmate / TruthFinder / USSearch — 27 Aug 2026*

Four confirmations in one action, and the most honest paragraph a people-search
service has sent this project:

> "background reports are compiled in real time via live calls to data
> providers... Because we don't retain reports, we cannot delete them."

That is the whole model stated plainly. The site is not a database with my record
in it; it is a query engine that assembles a report on demand from other people's
data. So "delete" is not available, "suppress" is, and they said which one they
were doing instead of letting the word do the lying. Recorded as `confirmed` on
that basis, with the architecture written into the note rather than lost.

**Then look at what the suppression actually covers.**

The confirmation enumerates it: full name, **one** phone number, **one** home
address, and **four** email addresses. My request listed twelve email addresses,
sixteen prior addresses and eleven prior telephone numbers. Eight emails, every
prior address and every prior phone number are simply not in the list.

The two readings are not equivalent and cannot be told apart from outside:

- **searched, matched only these** — the others genuinely appear in no record; or
- **only these became suppression keys** — the others were never entered.

**Why the architecture makes this decisive rather than pedantic.** On a system
that holds stored records, a deletion that misses an identifier still removes the
row, and the missed key is a loose end. On a system that compiles live, there is
no row. The only thing standing between a searcher and a freshly-assembled report
is whether their search term is in the suppression key set.

And a third party looking someone up on a people-search site **does not search the
current address.** They search a former one — an old town, a maiden name, a
disconnected number. That is what the product is *for*. So a suppression keyed to
where I live now is keyed to the one identifier least likely to be used against
me, and the sixteen prior addresses that make up the actual attack surface are the
ones absent from the list.

**The burden inversion, stated politely.** Their message closes with:

> "If you see other identifying information about you displayed on those sites,
> please identify the additional information and where it appears"

Offered helpfully, and it is a genuine offer. But the test it proposes is: search
for yourself on four people-search sites, repeatedly and indefinitely, and report
back. That is simultaneously the activity the request exists to prevent and a far
worse test than the one they can run internally against their own key set in a
second. Replied by filing the report *in advance* — every identifier, before the
leak rather than after it.

**One sibling left outside.** The same message applies the suppression across four
brands in one step and then carves out a fifth:

> "You will need to reach out directly to Classmates for assistance with any
> removal from their site (206) 301-5700."

Classmates is the same corporate family. "Same corporate family" was the stated
reason the other four were covered, and the same fact ought to cut the same way.
A telephone remedy for one sibling where the other four took a single email is
either a separate data store — a real answer — or a routing convention, in which
case the person inside the company is far better placed to route it than I am.
Asked which; recorded as `manual_required` meanwhile.

**The ask that matters most.** If they hold no reports and call providers live,
the providers are where the data is, and they are one of the very few parties who
know which ones they call. Asked for the **categories of data provider** — no
contract terms, nothing commercially sensitive, just the level of detail their own
privacy disclosures already use. A display suppression is worth having. By their
own description it leaves the source untouched, and the source is the only place a
deletion can happen.

**Generalising: a confirmation should be read as a key list, not a verdict.** The
useful question is never "did they say yes". It is *which identifiers did the yes
attach to* — and a confirmation that enumerates its own scope, as this one did, is
doing you a favour by making that answerable at all. Most do not enumerate, which
means most have this same gap and no way to see it.

**Related:** §131 (a right gated behind a key the data outlived), `_DEFLECTIONS.md`
§68, `brokers/peopleconnect.md`.

## §136

**The company name was in the email the whole time, set to `display: none`.**
*OneTrust attribution — 27 Aug 2026*

§130 recorded five OneTrust request IDs that mapped to nothing:

```
RBGMK7TRW8   C72TYXB7VB   2GL3JMMFYE   DYZKVFK523   AQ953DYZGV
```

Submitted 17 Aug, all five sent a "a comment has been added to your request"
notification on 27 Aug, and none could be tied to a company. The conclusion at the
time was that this needed a human with portal access to log in and read the names
off. It was queued as a handoff on that basis.

It did not. **The company name is in the notification email**, and always was.

A OneTrust tenant email carries the answer in up to four places:

| where | value seen |
|---|---|
| `<title>` | `Publicis Global` |
| header logo `href` | `https://www.epsilon.com/` |
| header logo filename | `Epsilon_PrimaryBlue_Orange_Tag_wTM_2023.jpg` |
| footer `otEmailBrandingFooterRootOrganization` | "This email was sent from Publicis Global" |
| verification-link host | `publicisresources-privacy.my.onetrust.com` |

All five are **Epsilon**, whose parent is Publicis. Confirmed directly on the first
(15:28) and last (15:50) of the sequence, with the three between falling inside the
same portal session at the same 5–6 minute cadence; the sampling is stated rather
than the middle three being assumed silently.

**Why it was invisible.** That footer row carries `style="display: none"`. The
organisation *is* named, in a field OneTrust provides for exactly this purpose,
and the tenant has switched off its rendering. A reader sees an unbranded
transactional email with an opaque ten-character ID.

Compare a second tenant seen the same day. Babel Street's OneTrust email uses the
generic OneTrust banner in the header — no brand logo at all — but leaves the
footer **visible**: "This email was sent from Babel Street". The two are configured
in opposite ways, and between them they demonstrate the point: no single field is
reliable, and the union of them nearly always is.

**The rule.** *Parse the HTML, not the rendering.* This project reads mail through
an API that hands over `htmlBody`, and had been reading `plaintextBody` — which is
generated from the visible tree and therefore inherits the sender's decision to
hide things. The identifying information was one field away the entire time.

**What it changed.** The handoff is closed without a portal login. More usefully,
**AQ953DYZGV is Epsilon's `Delete my Personal Information` request, and it has sat
at "confirm your email" since 17 August** — ten days, unconfirmed, therefore never
worked. Of the five, it is the one that mattered, and it was the one nobody could
see was stalled. The five IDs were not an accounting problem; one of them was a
dead deletion request wearing an opaque name.

A second, fresh instance arrived the same day: Babel Street's `TGWANMEESR`,
Delete + Do-Not-Sell, also parked at the confirm step. Both are now a single
handoff. The general lesson for this queue: **a OneTrust request that has not had
its email confirmed is not slow, it is not running at all**, and nothing in the
notification stream ever says so.

**One more thing visible in the masked echo.** OneTrust reflects the submitted form
back with each field partly starred — `XXXhan`, `XXnes`, `XXXXXXXoro`. Enough
survives to read the shape. Babel Street's form, which *they* filled in on our
behalf from our letter, shows a city ending "oro" and a phone ending "404": they
chose a **prior** address and a **prior** phone rather than the current ones. Which
identifiers a company picks out of a list is itself information, and the masking
does not hide it.

**Related:** §130, §133 (references as join keys), §135 (a confirmation is a key
list).

## §137

**Forwarded for manual processing, closed by the macro.**
*Altair Data Resources — 27 Aug 2026*

A follow-up letter reached a named person at the company. She replied:

> "I have forwarded your information and request to our internal teams for
> processing of your request manually."

That produced a new service-desk ticket, CIOO-42714. Eighteen minutes later it
acknowledged receipt. Twenty-one minutes after that it went **In Progress and
Completed in the same minute**, closed with an automated comment that is — word
for word, checked against both — the identical macro that closed the *previous*
ticket three days earlier.

The follow-up was answered by the automation the follow-up was about.

**This is not someone ignoring a letter.** The likeliest reading is that the ticket
was typed as an opt-out at intake, and the macro fires on the **type** rather than
the **text**. Everything after that is a correctly functioning workflow doing the
wrong thing very quickly. From outside, though, it is indistinguishable from having
been ignored — which is worth saying plainly, because the distinction matters to
what you do next and you cannot see it.

**The generalisable point.** *A human promising manual handling does not remove the
automation from the path.* She did forward it, honestly and promptly. Forwarding
put it into a pipeline whose first act was to classify it, and classification is
where the content stopped being read. So "we'll handle this manually" is not
evidence that a follow-up will be read by a human — it is evidence that it was
routed, and routing is exactly the step that can discard the distinction between a
first request and a follow-up.

Watch for the tell: **a completion notice whose text is byte-identical to one you
have already received.** That is cheap to check and it is conclusive. It is also
the only signal available, since the ticket status says Completed either way.

**A second thing, and the reason this is filed rather than shrugged at.** The macro
is genuinely good — better than most. It states a 45-day offline-backup window, it
says the request is retained as a *forward filter* against future supplier feeds,
and it says outright that they cannot reach their suppliers' copies and the
consumer should go to those providers directly. Then it says this:

> "Data removed is specific to the name and mailing address provided. We cannot be
> responsible for tracking changes of address or changes or variations to names on
> an ongoing basis."

That is §135's key-set problem, stated outright, by a company in an entirely
different sector from the people-search services where it was first noticed. A
removal is keyed, and it recognises only what it has a key for. Sixteen prior
addresses and eleven prior phone numbers were supplied precisely because a
marketing file is built from the address someone used two moves ago — and by this
sentence, fifteen of the sixteen are untouched.

The two halves compound: the request that would have widened the key set is the
one the macro closed. Replied asking for a human answer, and for the removal *and*
the forward filter to be applied against every identifier rather than the current
pair. The forward filter is the valuable part, and it is worth far more holding all
the keys than one.

**Related:** §135 (a confirmation is a key list, not a verdict), §133.

## §138

**The confirmation that fired before anyone read the request.**
*Versium — 27 Aug 2026*

On 20 August, seconds after the letter was sent, `optout+noreply@versium.com`
replied:

> "We have processed your request to optout/delete your record from Versium data.
> **Please consider this response your confirmation.**"

That was recorded as `confirmed`. It was the strongest wording in the whole
project — past tense, unhedged, and explicitly labelling itself as the
confirmation.

Seven days later a human at `optout@versium.com` wrote:

> "If we do not receive a reply to this email within 10 days, we will process the
> opt-out request."

Both cannot be true. The opt-out had not been processed on 20 August; the
autoresponder fires on **receipt** and describes queued work in the past tense.
Downgraded to `submitted` via `--regressed`, which is what that flag is for.

**The trap in the new message, which is worth more than the correction.** Read
literally, *silence* triggers the opt-out and *a reply* suspends it. A consumer
who answers the company's questions is worse off than one who ignores them
entirely. Almost certainly not the intent — but it is what the sentence says, and
a request left mid-conversation is indistinguishable from one being worked. The
reply therefore leads with an unconditional instruction to process the deletion
and opt-out now, explicitly severable from everything else in the message. **Any
reply to a "we will proceed unless we hear from you" notice has to open that
way.**

**So how many other confirmations rest on an autoresponder?** All 47 were audited.
The answer is: essentially none, and working out *why* produced the useful part.

The naive test — fast reply, `noreply@` sender — flags `fourleaf` and `trestle`,
both confirmed within about a minute by `noreply@trustsuperset.com`. But those are
sound, and for a specific reason: Superset returned **two separate emails, one per
right** — "right to erasure completed" and "right to opt-out completed" — having
parsed an emailed letter into two request types unprompted. A
confirmation-on-receipt cannot do that. It does not know what you asked for. The
same platform answered FI Navigator today with "no matching records found",
split across two tickets: a *result*, not a receipt.

**The discriminator, then, is not latency and not the sender address:**

> **A confirmation is corroborated when it contains something only the work could
> have produced.**

Itemised match lists (`bdex`: 4 of 12 emails, named). Per-field sources
(`kaspr_io`). A per-right split (`trestle`). A nil result (`search_quarry`). A
named agent answering a specific question. Any of these is a fact about *this*
request that a template cannot fabricate.

Versium's had none. Strip the salutation and it is a fixed string that would be
byte-identical for every requester on earth — which is exactly what §137 found
from the other direction, where an *identical* macro was the tell that a follow-up
had never been read. Same test, both polarities: **compare the message against what
a template alone could say.** If nothing distinguishes it, nothing has been
established.

**Two things Versium did well, recorded so the correction is not read as a verdict
on the company.** They apply opt-out, deletion and consent withdrawal to everyone
regardless of state, having gated only access by residency — most companies gate
all four the same way. And they wrote that they retain "information necessary to
ensure that your information remains deleted", which is the suppression key said
out loud rather than dressed up as a deletion.

**Related:** §135 (a confirmation is a key list), §137 (the identical macro),
`brokers/radaris.md`.

## §139

**The confirmation was written from the parsed copy, not the letter.**
*BookYourData — 27 Aug 2026*

Their first reply was the most complete this project had received. It did the
thing almost nobody does: it **enumerated**. Not "we hold no record of you" but a
list of the seven addresses actually searched, plus a statement that it was a
complete check rather than a sample, a distinction drawn between the exclusion
entry and the deletion, and an unprompted account of exactly what is retained
afterwards — addresses, name, request type, date, nothing else — with an offer to
delete that too and the consequence spelled out.

The letter had listed **twelve** addresses. The reply listed seven.

Pushed on the five missing. The answer names the cause exactly, and it is a
failure mode this file did not have:

> "Our parser captured seven of the twelve from your letter and the confirmation
> was written from what the parser had, not from what you sent."

**Nobody misled anyone.** The confirmation was a faithful, accurate report — on a
truncated input. Every claim in it was true of the seven addresses the machine had
extracted. It was internally consistent and externally wrong, and no amount of
care in *writing* it could have caught that, because the writer was reading the
parse rather than the letter.

**Why this is the sharpest case for enumeration yet.** §138 said a confirmation is
corroborated when it contains something only the work could have produced. This
goes further:

> **Enumeration does not just prove work happened. It reveals what the work was
> done ON.**

A general assurance conceals its own scope perfectly. "We hold no record of you"
would have been *equally true* of the seven and *equally satisfying* to read, and
five addresses would have stayed unprotected forever with neither side aware.
They said so themselves: "a confirmation saying only that we hold no record of you
would have looked identical, and neither of us would have known."

Generalised: **an unenumerated confirmation may be reporting on a subset of your
request that you cannot see, and there is no way to detect it from the outside.**
Every "we have processed your request" in this project's `confirmed` column that
does not list what it processed carries that risk silently. The fix is not
suspicion — it is asking every company to enumerate, and treating an enumerated
partial answer as *better* than an unenumerated complete-sounding one.

**Three more straight answers, all volunteered.**

*On generated addresses* — the first.last@employer constructions a B2B file is
built from, which a subject cannot list because they have never owned them:

> "Our exclusion list is keyed on email address. It cannot hold a name-only entry,
> so it cannot catch a constructed address that neither of us knows about yet.
> That is a genuine gap in the mechanism."

A stated limit rather than a reassurance. Then they searched the **name** across
every employer anyway, found nothing — and mentioned that the only near match was
a different person with a similar name, *"so you know the search actually ran
rather than returned an empty result by accident."* That is §138's corroboration
test, offered unprompted by the company being tested.

*On past purchasers*: no. They do not notify them, and are not aware of anyone in
the sector who does. A downloaded file is beyond reach; the exclusion entry is
what stops re-supply. Worth having as a plain sector-wide answer.

*On the retained exclusion entry*: kept, at our request. Deleting it would remove
the only thing that recognises the addresses, and the protection would lapse — the
§135 trade-off, correctly framed by them before it was put to them.

**Related:** §138 (corroboration), §135 (a confirmation is a key list), §133.

## §140

**A suppression keyed to an identifier that rotates.**
*Fog Data Science — 27 Aug 2026*

Fog is the second company, after Foursquare, to answer that everything it holds is
indexed by Mobile Advertising ID and nothing else. Their statement of it is the
clearest the project has:

> "Data Services information received from third-party Data Suppliers is not
> indexed or searchable by consumer name, email address, telephone number,
> physical address, date of birth, LinkedIn profile, or similar traditional
> identifiers."

Three things they did that almost nobody does, recorded because they are the
template for how this answer *should* be given.

**They separated two systems and answered each on its own terms.** Website and
Reveal Portal records, searched against the traditional identifiers — nil. Data
Services, MAID-indexed — unsearchable by anything supplied. Most replies collapse
that into one "no records found" and leave the reader unable to tell which half was
looked at. This is §139's enumeration principle applied to *systems* rather than
identifiers.

**They pre-empted the refusal-versus-impossibility ambiguity**, unprompted:

> "This does not mean Fog has identified responsive Data Services information and
> is declining to delete it. Rather, Fog has no method of associating the
> traditional identifiers you supplied with an unidentified MAID."

From outside, "we won't" and "we can't" are indistinguishable. Saying which costs
nothing and is almost never done.

**They told the subject to stop sending personal data.** Date of birth, historical
addresses, phone numbers, public-profile URL — all declared unnecessary, with an
explicit refusal to add the LinkedIn URL to any suppression list because it is not
an identifier they use to match or enrich. A data broker declining offered
identifiers runs against every incentive, and it answers the letter's
exclude-only-versus-match-key question better than agreement would have: they will
not hold it at all.

**Now the finding, which is not a criticism of them.**

Their opt-out is genuinely low-friction — the form takes only the MAID, with no
name, no account, no identity document and no verification, and they will accept it
by email reply. Compared with Foursquare's wall this is a door that opens.

But **a MAID is resettable by design.** The user can rotate it at will, and current
mobile platforms rotate or zero it under conditions the user does not control. So
if the suppression is keyed to the MAID *string*:

> The opt-out covers exactly one value of a rotating identifier. The same device
> keeps generating location data under its next ID, arrives from a supplier as an
> unrecognised MAID, and is not matched — because the string on the list is no
> longer the string on the device.

**A suppression keyed to a rotating identifier has an expiry date set by the
operating system rather than by the consumer, and nothing announces when it
passes.** That is the §135 key-set problem in its terminal form: elsewhere the key
set is merely incomplete, here it is guaranteed to go stale.

Asked directly, with three sub-questions and an explicit statement that a
string-scoped answer is a *complete* answer and a property of MAID systems rather
than a fault of theirs.

**The structural point underneath.** The identifier these systems are keyed to is
one the subject generally cannot see, cannot choose, and cannot prove control of —
while the suppliers feeding it in have it as a matter of course. iOS does not
display the IDFA to the user at all; recent Android offers to *delete* the ad ID
rather than show it. Whether a MAID can be produced at all is now a device
question, and it is queued as a handoff, because one retrieved string would unlock
both Fog and Foursquare at once.

**Related:** §131 (a right gated behind a key the data outlived), §135, §139,
`brokers/foursquare.md`.

## §141

**The send path has an unverified hand-transcription step.**
*infocore — 28 Aug 2026*

A letter to Infocore bounced. The obvious reading was a dead registry route, and
the reflex was to record it as one. It was not: the registry said
`info@infocore.com` and the letter went to `privacy@infocore.com`. **The address
was mistyped between reading the queue and composing the send.**

That matters more than one lost letter, because of how the mistake was caught:
**a bounce**. Nothing else would have. The queue prints an address; it is then
re-typed into the send tool by hand; nothing compares the two afterwards. If a
typo happens to land on a mailbox that *exists* — and `privacy@`, `info@`,
`support@` and `legal@` exist at a great many domains — then:

> a letter containing a full name, date of birth, twelve email addresses, sixteen
> prior addresses and eleven prior telephone numbers is delivered to a stranger,
> and **nothing at all signals it**.

The bounce is the lucky case. Silence is the dangerous one, and silence is
indistinguishable from a broker who simply has not replied yet.

**So the whole day was audited.** Every `Consumer Request` in the Sent folder for
the day was pulled and each recipient checked against the registry's `email_to`:

```
19/19 recipients match a registry route
18/19 recipients match a registry route   (the one miss was a route updated
                                           after sending, not a mistyped send)
```

Clean apart from the one already known. But the check should not have been a
one-off prompted by a bounce — **it belongs after every sending tick**, because it
is the only thing that can detect the silent version. The rule:

> *After sending, diff the Sent-folder recipients against the registry routes.
> A bounce catches a typo that lands nowhere. Only the diff catches a typo that
> lands somewhere.*

**A second bounce surfaced in the same audit**, which is the point about noticing
things. `slyster@idg.com` — Foundry's contact, named in a state data-broker filing
— returned "Address not found" three seconds after sending, and that had gone
unremarked at the time. `idg.com` still publishes live Outlook and Mimecast MX, so
the domain accepts mail and only the mailbox is gone: the named individual has
left. IDG now trades as Foundry and no role address is published on either domain,
so a **registered data broker whose only filed contact has left, and who publishes
no alternative, is currently unreachable by any route a consumer can use.** That is
§132's problem in its terminal form, and it is queued for a human to look for a
portal.

**Two bounces in roughly fifty letters**, both instructive, and one of them mine.
Recording the mine one plainly is the point: an audit that only looks for other
people's failures will keep finding them.

**Related:** §132 (named individuals as routes), §138 (corroboration), §139.

## §142

**Accepted and disclaimed: a fourth delivery state.**
*Infutor / Verisk Marketing Solutions — 28 Aug 2026*

Four seconds after the letter, `privacy@infutor.com` replied:

> "Any data subject requests sent to these Infutor privacy compliance email
> addresses **will not be considered a valid submission of a privacy rights
> request**. The functions of these email addresses are not for data subject
> privacy rights request processing."

This project has tracked three delivery states: **delivered**, **hard-bounced**,
and **deferred-forever-never-bounced**. This is a fourth, and it is the one every
deliverability check passes:

> **Accepted and disclaimed.** The domain resolves. The MX answers. The mailbox
> exists and is monitored. Someone wrote the refusal. And the address — published
> in their own privacy policy and carried in the state registry — is not a route.

It is more honest than silence: you learn in four seconds rather than never, which
is genuinely better than the deferred case in §… the one where mail is accepted
into a void. But it means **a published privacy address can be a dead route while
being perfectly alive**, and no MX probe, no bounce log and no delivery receipt
will ever say so. Only sending finds it out — the same lesson as
`data/dead_addresses.json`, one layer up: there, the mailbox was missing; here, the
mailbox is present and declines the job.

**The corporate-identity find, which is the more useful half.** The auto-reply
signs off:

> "InfutorData formally Verisk Marketing Solutions"

("formally" for "formerly", but the meaning is clear.) The registry carries
`verisk_marketing_solutions` as a **separate entry with a different address** —
`vmsprivacy@verisk.com` — never contacted. So `queue_batch`'s one-address-one-letter
guard would not have connected them: it deduplicates on *address*, and these are
two addresses at two domains belonging to one company.

**That is a real gap in the guard, and worth stating as a rule.** Deduplicating on
address catches the case where two brokers share a mailbox. It cannot catch the
reverse — one company reachable at two mailboxes — and the reverse is what a rename
or an acquisition produces. The tell is almost never in the registry; it is in the
signature block of a reply.

Acted on immediately rather than filed: the letter went to `vmsprivacy@verisk.com`
opening with why, so it is not mistaken for a duplicate, and asking them to treat
it as one request across both names or say if it must be made twice. A refusal on
one channel is a reason to try the other, not a reason to stop.

**Related:** §132, §141, `data/dead_addresses.json`, `brokers/_FAMILIES.md`.

## §143

**The pass-through reseller: nothing to delete, and the leverage that creates.**
*Innovative Database Solutions — 28 Aug 2026*

A reply arrived **47 seconds** after the letter. By §138's test that latency means
nothing on its own — what matters is whether the message contains something only
the work could have produced. This one does, and it is an architectural claim the
project had not seen:

> "Innovative Database Solutions is a registered data broker that operates as a
> **reselling intermediary. We do not maintain a persistent database of consumer
> information.** We will exclude your information from future distribution and
> direct the data source(s) we work with to do the same."

**A fifth broker architecture.** The catalogue so far: a stored index; a
live-compile query engine that holds no reports and calls suppliers at search time
(PeopleConnect, §135); an identity graph whose value is the edges (Infutor, IDI); a
MAID-keyed location store searchable by nothing a person can supply (Fog, §140).
This is a fourth shape — **files move from source to buyer and the broker keeps no
copy**.

What follows is not a deflection, it is arithmetic:

- **Deletion is inapplicable rather than refused.** There is no row. Pressing for
  one would be pressing for a gesture.
- **The exclusion list is the entire remedy on their side** — and they applied it,
  plus upstream direction, unprompted. Points 2, 3 and 4 of the letter answered in
  a sentence.

**The leverage is in the same sentence, and it is why this is a follow-up rather
than a close.** If they hold nothing at rest, then the **sources are where the data
actually lives** — and by undertaking to *direct* those sources, they have
confirmed they know who they are and can reach them.

So the ask became: **name them**, or name the categories if naming counterparties
is commercially sensitive. The reason was put plainly rather than as a demand:

> Their instruction to the source is worth having. But it is an instruction I
> cannot verify, to a party I cannot identify, about data I cannot see. Naming the
> sources is the difference between one closed file and a route to the companies
> that actually hold the record.

**Generalise it.** Whenever a broker says it will *direct*, *instruct*, *notify* or
*pass on* to someone else, it has just admitted it can identify that someone. That
admission is worth more than the instruction, because the instruction is
unverifiable and the identity is actionable. **A pass-through broker is a dead end
as a target and a directory as a witness.**

Three smaller asks went with it, all following from the shape: whether the
exclusion is keyed to all twelve addresses and the prior addresses and phones or
only some — on a pass-through file the exclusion list is the *only* thing between
the subject and the next distribution, and it recognises only what it has a key
for (§135 again); whether past recipients are notified or the exclusion is
forward-only; and whether the exclusion can hold a **name-plus-employer** entry,
since an address-keyed list cannot catch a generated `first.last@employer`
construction the subject has never owned and cannot list.

**Related:** §135, §138, §140, `brokers/bookyourdata.md`.

### Correction, forty minutes later: it was a macro after all

The follow-up above was sent. **The reply came back byte-identical** — same three
paragraphs, same architectural claim, same "No further action is needed on your
part", 42 seconds later, quoting a completely different letter. It is an
autoresponder that fires on every inbound message.

So the reading above is wrong in its central claim, and the way it is wrong is
worth more than the original entry.

**I applied §138's test and got it backwards.** §138 says a confirmation is
corroborated when it contains *something only the work could have produced*. I
treated "we operate as a reselling intermediary and hold no persistent database"
as passing that test, because it is specific, non-obvious and architecturally
revealing.

But it is a fact about **the company**, not about **this request**. It is equally
true of every person who writes to them, which makes it exactly the kind of thing
a template contains. The sharper form of the rule:

> **Corroboration requires something only *this request* could have produced** — an
> itemised match list, a per-right split, a nil result against named identifiers, a
> figure that had to be counted. Not a fact about the company, however specific,
> because a company can put a true and interesting sentence in a macro and it stays
> a macro.

A template can be honest, informative and worth reading. It still says nothing
about whether anyone looked.

**The cheap general probe, discovered by accident here: send a second, different
message and see whether the reply changes.** Infutor (§142) auto-replied *"this is
not a valid channel"* — annoying but honest, and self-identifying. This
autoresponder is the harder case: it looks like an answer, commits to actions, and
is indistinguishable from a real reply until a second message returns the same
text. One extra round trip settles it.

**What actually stands, and what does not.** The architectural claim may well be
true — nothing here contradicts it, and a pass-through reseller is a real business
shape. The *leverage* argument in §143 also stands on its own terms: if they hold
nothing at rest, the sources are where the data lives. What does **not** stand is
the claim that any of it was said *to this request*, or that the exclusion and
upstream direction were applied. Those are policy statements in a macro, not
confirmations. Status stays `submitted`, and the follow-up asking them to name the
sources has demonstrably not been read by anyone.

**One refinement, from Datonics the next morning.** Their
`privacy+noreply@datonics.com` autoresponder also fires on every inbound message,
and it fired again on the reply to them — identical text, exactly the pattern
described above. But a **human at `privacy@datonics.com` answered as well**, two
days later, with a specific claim about that request.

So the probe detects *"there is a macro"*, not *"there is only a macro"*. Those are
different findings and the second is the one that matters. The distinguishing
question is not whether the identical text came back, but whether **anything else
did**:

| | autoresponder | human reply |
|---|---|---|
| Innovative Database Solutions | yes, on both messages | none |
| Datonics | yes, on both messages | yes, separately |

A macro alongside a working desk is ordinary and harmless. A macro *instead of* a
desk is the wall. Give it the time a real reply would take before concluding which
one you are looking at.

**Related:** §137 (the identical macro as a tell), §138, §142.


## §144

**The letter creates the record it came to delete.**
*Datonics, and Fog Data Science before it — 28 Aug 2026*

Two companies, independently and unprompted, have now told this project the same
thing about its own method.

Fog Data Science, 27 August:

> "**Please do not provide additional sensitive identifying information at this
> time.** Your date of birth, historical addresses, telephone numbers, and
> public-profile URL are not necessary to search Fog's Data Services."

Datonics, 28 August:

> "We do not process telephone numbers, physical addresses or dates of birth in
> our services, so **we never had that information until you chose to send it to
> us.**"

They are right, and the second one is blunt enough to be worth quoting exactly.

**The trade-off is real and it does not have a clean answer.** The letter lists
twelve email addresses, sixteen prior addresses, eleven prior telephone numbers and
a date of birth because *a search of current details finds the least interesting
record and misses the rest* — and that is not a theory. BookYourData's enumerated
reply (§139) showed seven of twelve addresses searched; the five missing ones were
only visible because the identifiers had been supplied and the reply enumerated
them. At a company that keys on prior addresses, listing them is the difference
between finding the record and not.

But at a company that does **not**:

> The request hands over a date of birth, sixteen addresses and eleven phone
> numbers to an organisation that did not have them, and they come to rest in a
> privacy mailbox and a ticketing system. **The letter has created a record where
> none existed.**

And the subject cannot know which kind of company they are writing to until after
they have written.

**What was done about it.** Not a note — a change to the letter. `make_optout_email`
now closes with:

> The identifiers above are supplied solely as search keys. If any of them is a
> category you do not otherwise process — date of birth, postal addresses and
> telephone numbers are the usual ones — please do not retain it beyond what you
> need to evidence that you handled this request. I would rather not have supplied
> you with data you did not previously hold, and I list everything only because I
> cannot tell from outside which keys you use.

That costs six lines and removes most of the harm without giving up the coverage.
It also does something a two-stage letter could not: it works on the *first* pass,
where a "which identifiers do you key on?" round trip would cost a reply most
companies will not send.

**The general point, which is uncomfortable and worth keeping that way.** A privacy
request is itself a disclosure. Every technique in this file that improves
*coverage* — more identifiers, more name variants, more history — increases what is
handed to a company that may hold nothing. The discipline that applies to brokers
applies here too: **know which of your keys are doing work, and do not supply the
ones that are not.** The difference is that only the broker can tell you, and only
after the fact.

Datonics was told this directly and asked to delete the three categories it does
not process. Worth doing everywhere the point arises, rather than only where a
company raises it.

**Related:** §139 (enumeration), §140 (Fog), §135.


---

## §145

**An A record that answers is not a website.**
*Imprint Analytics LLC — 28 Aug 2026*

This is a refinement of something already documented, not a new phenomenon, and
it is worth saying so plainly before adding to the pile. §68 and the VenPath
entry both cover *infrastructure outliving the business*: live MX in front of a
parking page, live MX with no A record at all. Imprint Analytics is a third
shape of the same fact, and the reason it earns a line is that **it passes every
check the other two fail.**

### What the checks said

Imprint Analytics LLC is on the California data broker registry (2020–2023) with
`privacy@imprintanalytics.io` as its filed contact. Before sending, the signals
were as good as this project ever gets:

```
dig +short MX imprintanalytics.io  ->  aspmx.l.google.com. + 4 more   (live Workspace)
dig +short A  imprintanalytics.io  ->  160.153.0.60                   (resolves)
```

MX present. A present. Address role-shaped, `privacy@`, on the company's own
domain, sourced from a state filing — the strongest provenance the registry
offers. `check_email_domains.py` has nothing to complain about, and it is right
not to: **its question is "can mail be delivered here", and the honest answer
from DNS alone is yes.**

The letter went out and bounced in one second:

    550 5.1.1 The email account that you tried to reach does not exist.

### The part that is actually new

At that point the standard recovery is the one §64, §85 and §109 all describe:
the bounce is a mailbox-level fact, so go and read the company's privacy policy
and take the address published there. `discover_contacts.py` ran and returned
nothing. Checked by hand:

    curl -I https://imprintanalytics.io   ->  exit 35 — TLS handshake fails outright
    curl -I http://imprintanalytics.io    ->  HTTP 409, body: "error code: 1001"

So the A record resolves, the host accepts a TCP connection on port 80, and what
comes back is a Cloudflare 1001 — Cloudflare cannot resolve the origin. There is
no page. There has not been one for long enough that the certificate is gone too.

**The distinction worth keeping:** VenPath had *no* A record, which reads
immediately as "no website" to anyone looking. §68's Tymax served a "this domain
is for lease" page, which reads as a parked domain to anyone looking. This one
resolves and answers, and only a request that goes all the way to a response body
reveals there is nothing behind it. A checker that stops at "does the name
resolve" — and most do, because that is the cheap question — records this domain
as healthier than either of the other two.

> A record present, MX present, mailbox absent, site absent. The DNS is a
> complete set of green lights in front of an empty building.

### Why it matters beyond one broker

The recourse chain for a bounced registry address has three links: *the filing
gives an address → the address fails → the company's own site gives another one.*
Every prior case in this file broke at link two and recovered at link three.
Here link three is missing, so a registered data broker — one that filed with the
state, four years running — is unreachable by **every route the statute creates.**
The registry filing is the company's entire public existence, and the contact in
it does not exist.

That is not a tooling failure and there is no code change that fixes it. It is
recorded as `unreachable` with the evidence in the note, and queued as a decision
about a CA AG complaint, grouped with the other registry-address bounces
(`data@emerges.com`, `privacy@databaseusa.com`, `privacy@researchusallc.com`,
`dataprivacy@listmatch.com`) — those had working sites, so they are contact rot;
this one is closer to a company that has stopped existing without deregistering.

### The rule

- **"The domain resolves" is not "the company is there."** If a bounce sends you
  looking for a second address, fetch the page and check the *body*, not the
  status of the lookup. A 4xx with a CDN error string is a dead site wearing the
  DNS of a live one.
- **Do not treat a clean pre-send check as a promise.** §86 established that
  deliverability is checkable before spending a send. This is the other half:
  passing that check is evidence, not a guarantee, and the only test that
  settles a mailbox is sending to it.

**Related:** §64, §65, §68, §85, §86, §109; the VenPath entry above.


---

## §146

**Which right is free tells you where the mechanism lives.**
*Kargo Global, and Koddi alongside it — 28 Aug 2026*

Two adtech companies answered within seconds of each other this morning, both
with macros, both pointing at a portal. The macros are unremarkable. What Kargo's
portal says once you read it is not, and it gives a **diagnostic that works
without asking anyone anything.**

### The asymmetry

Kargo's privacy portal offers two rights on completely different terms:

| Right | What it requires |
|---|---|
| Opt out of sale / sharing / targeted advertising | **Nothing.** Tick a box. |
| Access or delete | A **Digital Identifier** — a `ktcid`, `krg_uid` or `krg_crb` cookie, an IDFA, an Android advertising ID, or a CTV ad ID |

That gap is not arbitrary and it is not a policy choice. It is a description of
the plumbing:

> **The opt-out is free because it does not touch their data. The access request
> is gated because it does.**

Ticking the box writes a cookie into *my* browser. Nothing on their side needs to
know who I am, because nothing on their side changes. Their own page confirms it
without meaning to — *"your opt-out choice applies only to the specific browser or
device you're using. You'll need to opt out separately for each browser and
device."* An opt-out that is per-browser is an opt-out that lives in the browser.
It dies when cookies are cleared, and it never existed as a record anywhere else.

Reaching the *data*, by contrast, needs the key the data is filed under. Hence the
gate. **So the price of each right is a read-out of where that right is
implemented**, and it can be read off any adtech privacy portal in about thirty
seconds. Wherever the opt-out is free and the access request is not, expect the
opt-out to be client-side and worth roughly what a cookie is worth.

### Two of the four keys cannot be obtained at all

This is where the portal stops being merely revealing and becomes circular. It
tells the consumer to "follow instructions from your device manufacturer" to find
their advertising identifier. Those instructions do not exist:

- **iOS never displays the IDFA.** App Tracking Transparency is a per-app
  permission prompt, not a value. No Settings screen reveals it.
- **Recent Android replaced the ad-ID display with a control that *deletes* it.**
  The operating system offers to destroy the key rather than show it.

Same structural fact as §140 (Fog), reached from the other direction: there, a
suppression was keyed to an identifier that rotates; here, an access right is
keyed to identifiers the platform vendors have deliberately made invisible.

The cookie is the one key a determined person *can* extract — and it is the wrong
one:

- **The profile is older than any cookie now held.** Every clear, expiry or
  browser reinstall broke the association and started a new one. Each earlier
  record is about the same person and is now unreachable by anybody, including the
  company. A request keyed to today's cookie reaches the most recent fragment and
  nothing before it.
- **To hold a Kargo cookie you must first have been tracked by Kargo.** Block
  third-party cookies, or clear them, and you have no key — and therefore no way
  to ask what is held about you. *The strongest privacy hygiene locks you out of
  the privacy right.*

### Koddi: a requirement that is not hard but incoherent

Koddi's macro arrived two seconds after the letter and refuses email outright
("we are unable to accept privacy rights requests via email"), pointing at a
OneTrust webform. Inside it, three conditions:

1. They "do not process consumer information submitted as ... **unhashed names**."
2. They do not process "**Alias Email addresses**."
3. They require "the specific email address associated with your **digital
   commerce activities**."

The first is not a high bar — it is an **unmeetable** one. A hash is a match key
only when both sides derive it identically: same normalisation of case,
whitespace, punctuation and name order, plus any salt. A consumer knows none of
that, so a self-hashed name would not match, and **neither party could distinguish
"no record" from "hashed differently."** The charitable reading is that the
sentence means *"our data is keyed to hashed values, so a plaintext name is not a
search key we can use"* — true, reasonable, and a different statement. One
describes a limit of their systems; the other declines the request.

The third is §131 exactly: the key was created when a retailer hashed an address
and passed it on, in a transaction between two companies that the consumer was
never told about. **Only Koddi and its source hold it.** Asking the consumer to
supply it conditions a statutory right on a guess, and a wrong guess returns "no
records found" — which is indistinguishable from success.

The second lands on the privacy-conscious specifically. A rule excluding relay and
masked addresses excludes the population most likely to be exercising these rights
in the first place.

### What was done

Both got a follow-up rather than a shrug, because in both cases there is a
question that is answerable and worth the answer:

- Kargo: does the checkbox write anything server-side, or is it purely a cookie?
  And is a Digital Identifier the **only** searchable key — no hashed email, no
  UID2 / RampID / ID5 / publisher ID, no IP-plus-user-agent history? Both letters
  said plainly that a nil result against the supplied identifiers is a complete
  answer.
- Koddi: which of the two readings of "unhashed names" is meant, what counts as an
  alias, can the form search all twelve addresses or only one — and, procedurally,
  **is an emailed request recorded as received or discarded?**

Kargo's handoff is filed as a **decision, not a form.** Reading a `ktcid` out of a
browser and mailing it is the only route they offer — and it hands an adtech
company a fresh, dated link between a named person and a live tracking cookie.
That is §144 at its strongest, and it should not be done reflexively just because
it is the only door.

### The rules

- **Compare the price of the two rights.** Free opt-out plus gated access means
  the opt-out is client-side. No correspondence required to work that out.
- **A per-browser opt-out is a cookie.** Say so in the notes; do not record it as
  a suppression.
- **Distinguish "we decline to process X" from "X is not a key we can search."**
  They read alike and mean opposite things — one is a refusal, the other is an
  answer.
- **Do not hand over a device identifier reflexively.** §144 applies hardest
  exactly where the identifier is the only accepted key.

**Related:** §131 (a key only the company holds), §138 (what makes an answer
corroborated), §140 (Fog, rotating keys), §143 (the two-second macro), §144
(the letter creates the record); `_CATEGORY_VARIANTS.md` "Do not hand over a
device identifier to establish that one is not held".


---

## §147

**I rebuilt a tool that was already in the repository.**
*Reconciliation — 28 Aug 2026*

This section was drafted once, confidently, and was wrong. Both versions are worth
keeping in mind, because the gap between them is the finding.

### What it looked like

A routine tick found autoresponders from six companies this session had never
written to. The Sent folder held **about twenty-five letters sent between 10:19 and
10:36 UTC that this session did not send.** All twenty-six matching rows in
`removal_status.json` still read `pending`, so `queue_batch` would have handed
those brokers straight back and a second letter would have gone to every one.

The investigation was careful and the facts were all correct:

```
this session's last send   10:08 UTC      tracker mtime        10:09 UTC
unexplained sends          10:19-10:36    local claude procs   1 (this session's own parent)
crontab -l                 none           CronList             no scheduled jobs
```

Conclusion drawn: something with access to this mailbox is running elsewhere,
unidentifiable from here. Sending was stopped, and all twenty-six rows were
reconciled by hand from the Sent folder, matching recipient against registry
`email_to`.

### What was actually true

The `git push` was rejected. Fetching showed three commits from
`Claude <noreply@anthropic.com>`, one of them titled *"recover 8 sends missing from
the shared ledger"*.

**The shared ledger.** `data/removal_ledger.json`, tracked in git, 943 rows. It
already contained every broker in my hand-reconciled list — and my own morning's
work too, adopted from the playbooks I had committed:

```
tovodata          submitted  2026-08-28   (theirs)
lob_com           submitted  2026-08-28   (theirs)
iqvia             submitted  2026-08-28   (mine, adopted from the playbook)
koddi             manual_required         (mine, adopted)
```

And `scripts/sync_status.py` exists to move exactly this information. Its
docstring, written before today, opens:

> *Two agents are working this project — a local session and a scheduled cloud one
> — and they cannot see each other ... Today that produced a duplicate letter to
> one broker and a daily send cap counted twice.*

The problem was known. The cause was known. The fix was written, committed, and
sitting one command away. **`./sync_status.py --merge` would have adopted all
twenty-six rows in one line**, with no Gmail archaeology and no hand-authored
notes — and running it at the *start* of the tick would have meant never
discovering the anomaly at all, because there would not have been one.

### Why the investigation did not find it

Every check ran against the machine — processes, crontab, systemd, `CronList`,
`ListAgents`. All returned nothing, and the nothing was accurate: the other agent
is a **scheduled cloud session**, which none of those can see. The reasoning was
sound and the conclusion — "running elsewhere, cannot identify it from here" —
was even true.

It was just the wrong question. **The evidence was not on the machine, it was in
the repository:** one `git fetch` would have shown three commits from another
Claude naming the shared ledger in a subject line. A `grep -l ledger scripts/`
would have found the tool. Neither was run, because the anomaly was framed as *an
unknown process* rather than *a state this project might already handle*.

> The instinct on finding a surprising failure is to investigate the failure. The
> cheaper first move is to ask whether the repository already knows about it —
> the answer is in a docstring or it is not, and finding out costs one grep.

### What the hand-reconciliation cost

Not much, and that is almost the problem — a wasted tick is easy to miss. The
notes it wrote are worse than the ledger's, and they say something slightly wrong
in a public file: *"sent ... by an agent running outside this session, and was
never written to the tracker."* It **was** written to the tracker — the shared
one. Those rows have been replaced by the other session's, which carry a
`Reference: gmail:<threadid>` — better evidence than a reconstruction, because it
points at the message rather than inferring it.

### The standing checks

- **`git fetch` before diagnosing anything anomalous.** Another agent's commit
  messages are the highest-signal source available and cost one network round trip.
- **Run `sync_status.py --merge` at the top of a tick, before `queue_batch`.**
  §141's Sent-vs-registry diff runs at the *end* and only sees this session's
  sends; the merge runs at the start and sees everyone's.
- **Before building a fix, grep for one.** Especially in a repository that has been
  documenting its own failure modes for 146 sections.

### One defect noticed in passing, not fixed

Both agents' playbooks render `remove@ileads.com` as `[named individual]@ileads.com`.
`remove@` is plainly a role mailbox; the whitelist in `is_role_address` does not
list it, so the masking publishes a false claim about a stranger's address. Left
alone deliberately — changing that whitelist re-masks addresses across many
committed playbooks and affects the other agent mid-flight, which is not a change
to make unilaterally while a rebase is open.

**Related:** §133 (a count that dropped rows it did not recognise), §139 (record
what produced the record), §141 (the Sent-vs-registry diff, and its blind spot);
`scripts/sync_status.py`.


---

## §148

**A send cap only counts what it can see.**
*28 Aug 2026, immediately downstream of §147*

Having merged the shared ledger, the next `queue_batch` refused to run:

```
daily cap reached (125/120 sent today) - stop sending until tomorrow
```

That is the correct answer, and it had been wrong all morning.

### The arithmetic

Of the 125 sends counted for today, **63 were this session's and 62 were the cloud
session's**, adopted an hour earlier by `sync_status.py --merge`. Before that merge
each agent counted only its own, so each saw roughly half the real figure and each
believed it had most of a 120-letter budget left.

The number was checked rather than assumed, because a merge stamps adopted rows
with the date it ran and that would inflate the count with letters sent on earlier
days. It does not here — the shared ledger's own `changed` field says
**2026-08-28 for all 62**. They really were sent today.

So the cap is not firing early. It is firing **five letters late**: the two agents
between them have already exceeded a limit neither could see itself approaching.

### Why this is the same failure as §147, one layer down

`sync_status.py`'s docstring predicted it in as many words — *"today that produced
a duplicate letter to one broker and a daily send cap counted twice"* — and the
duplicate letter got the attention because a duplicate is visible. The miscounted
cap is not visible. Nothing announces it. Each agent's own arithmetic is correct
and the conclusion drawn from it is false, which is the shape this whole file is
about.

> A rate limit computed from a private view of a shared resource does not limit
> the resource. It limits one participant's belief about the resource.

The overshoot itself is small and harmless — 125 against a self-imposed 120, well
under what the mailbox actually permits, and the cap exists to protect sender
reputation rather than to satisfy a rule. The instructive part is that **the number
was wrong in the direction that does not hurt until it does.** Two agents at half
visibility each would have been equally happy at 200.

### What follows

- **Merge before counting, not after sending.** The cap is only meaningful
  downstream of `sync_status.py --merge`, so that merge belongs at the top of a
  tick — the same conclusion §147 reached from the duplicate-send direction,
  arrived at again from the rate-limit direction. Two independent reasons for one
  habit is worth noting.
- **Replies are still available.** `queue_batch` deliberately excludes `via=reply`
  from the count, on the reasoning that a message into an existing thread costs the
  recipient nothing new. So a capped day still permits follow-ups, and today's
  remaining work is follow-ups, handoffs and writing — not first contact.
- **Stop at the cap even though it was reached by surprise.** The temptation on
  discovering the count was wrong is to relitigate the limit. The limit is a proxy
  for sender reputation, the proxy has now been measured correctly for the first
  time, and the honest reading is that the day is done.

**Related:** §147 (the shared ledger, and not looking for it), §141 (the
Sent-vs-registry diff and its single-session blind spot); `scripts/sync_status.py`.


---

## §149

**An address is verified by a send, not by a source — even when the source is the company.**
*graph8, and Optimal's outside counsel — 28 Aug 2026*

Two failures an hour apart, both of a route that came from the best possible
authority and still did not work. Together they retire an assumption this project
had been making without stating it.

### graph8: the company gave an address it does not accept mail at

graph8's support desk answered a letter and redirected it:

> *"please send the work email address you'd like removed to `privacy@graph8.com`.
> Our privacy team handles these requests directly."*

That is a first-party route, supplied deliberately, the same day. So the registry
entry was updated to it and `email_verified_by` moved from
`ca_data_broker_registry` to `broker_reply` — an upgrade in provenance, by this
project's own ranking.

The letter sent there bounced within the hour:

```
the group you tried to contact (privacy) may not exist, or you may not have
permission to post messages to the group          -- graph8.com admins
```

A **restricted Google Workspace group**: it accepts internal mail and rejects
everyone else. Same mechanism as `privacy@modigie.com`, `privacy@venpath.net` and
`privacy@rampedup.io` in `dead_addresses.json` — but those were stale registry
entries. This one was handed over by the company, in a reply, that morning.

**The registry change was reverted within thirty minutes**, `support@graph8.com`
restored as the route (it works and answers inside a day), and an `email_note`
added saying explicitly not to re-adopt `privacy@` *even though graph8 supplied
it*. Without that note the next pass would read the reply and make the same
change again.

### Optimal: the registry contact answered, and refused

*(Heading corrected — see the addendum below. Calling it "the statutory contact"
was my error, not his.)*

The only contact in DSPolitical, LLC's California registration (filed as
"Optimal", 2025 and 2026) is an **outside counsel** address at a law firm. He
replied:

> *"I am not an officer, employee, or other agent or representative with authority
> of any kind to receive requests for exercise of consumer rights on behalf of
> 'Optimal'. Your request to me ... does not constitute proper submission."*

This is a worse failure than a dead mailbox and deserves its own line. **A dead
address bounces and you know in seconds.** This one is live, is read by a real
person, and refuses — on the ground that the register names someone with no
authority to receive what was sent to him.

He is a third party who did not ask for any of this, so the reply was one short
courteous note telling him his address is the filed contact, that correcting the
filing would stop it recurring, and that no reply was needed.

The company's own privacy policy then yielded working routes in about two minutes:
an opt-out page, a second opt-out path, and OneTrust webforms. **The dead end was
in the register, not in the company.**

### What the two have in common

Both routes came from authorities this project treats as strong — one from the
company itself, one from a state filing — and both were **claims about where mail
should go, not evidence that it arrives.**

> A source tells you where to send. Only a send tells you whether anything
> arrives. `email_verified_by` records *who said so*, and has never recorded
> *whether it worked* — those are different columns and the schema has one.

§86 established that deliverability is checkable before spending a send, and that
a clean pre-send check is evidence rather than a guarantee. This is the same point
from the other end: **a route upgraded on provenance has not been upgraded on
deliverability**, and upgrading the field can make a working address worse by
replacing it with a better-sourced broken one — which is exactly what happened to
graph8 for half an hour.

### The rules

- **Never replace a route that has delivered with one that has not**, however good
  the new source. Record the new address, send to it, and only then swap.
- **When a broker's own reply supplies an address, that is a lead, not a
  correction.** Treat it exactly as a registry address: worth trying, not yet true.
- **Write the reversal down.** A reverted change with no note is an invitation to
  make it again — the next pass sees the same reply and reaches the same wrong
  conclusion.
- **When the filed contact disclaims authority, go to the privacy policy.** The
  company usually publishes real routes; the register is what is stale.

**Related:** §64, §65, §85, §86, §109, §145 (a clean check is not a promise);
`data/dead_addresses.json`.


---

## §149a — addendum, and a correction I was given

*Same day, a few hours later.* Optimal's outside counsel replied a second time,
unprompted, after I had told him no reply was needed. He was correcting me, and he
was right:

> *"I am indeed the contact listed, but the data broker registry is set up with a
> method for you to submit a request for data deletion **using the system itself**,
> not contacting the email contact directly. Contacting the email contact directly
> does not legally qualify as a formal 'request' for deletion under California's
> data broker registry. Rather ... you have to follow the instructions in the
> registry ... Alternatively, you can contact the company directly at one of the
> contact methods listed in its privacy policy."*

I had written to him that his address was *"the official route the statute directs
consumers to."* **That was wrong**, and the error is worth stating precisely because
it has been sitting in the project's assumptions rather than in one letter.

### What the registry contact field actually is

The California data broker registry's contact field is a **published disclosure**,
not a designated request channel. Two channels carry statutory weight:

- **The Delete Act's DROP platform** — one submission, propagated to every
  registered broker. California residents only (§97).
- **The company's own designated methods**, published in its privacy policy, which
  is where a CCPA request properly goes.

Writing to the registry's listed address is neither. It often works, because a real
privacy desk is on the other end — but when it does, that is the company being
cooperative, not the statute being satisfied. I had been treating a directory entry
as a legal address.

### Why this matters beyond one letter

It reframes a whole class of finding in this file. §145's Imprint Analytics, §149's
graph8, the registry addresses in `dead_addresses.json` — these were written up as
*brokers unreachable by the route the law provides*. The sharper statement is:

> **The registry is a directory, not a doorway.** A stale or disclaimed contact in
> it is a defect in a public disclosure, which is a real thing to record and a real
> thing to complain about — but it is not the same as a company having no lawful
> route. The lawful route is the privacy policy, and it is usually there.

So the practice does not change — writing to the registry address remains the
cheapest opening move and produces answers — but the *characterisation* does. When
a registry contact fails, the correct next step is the privacy policy, and the
correct way to describe the failure is "the filing is wrong", not "the consumer has
no route".

It also means the AG-complaint framing queued for Imprint Analytics is narrower
than I wrote it: the complaint is about an inaccurate registration, not about a
company evading a statutory obligation to receive email.

### On the source

He is a lawyer, speaking about his own jurisdiction, correcting a characterisation
I asserted in writing to him — and he had no reason to bother, having already been
told the matter was closed. That is about as good as a correction gets, and §138's
test cuts in his favour rather than mine: **his statement is specific to what I
claimed, and could only have been produced by someone who read it.**

Not replied to. He has now written twice about something that is not his
responsibility, and the useful thing was to fix the record rather than to thank him
again.

**Related:** §97 (DROP, California-only), §145, §149; `_SILENT_FAILURES` entries
that describe registry addresses as statutory routes now read against this.


---

## §150

**The durable opt-out would require the surveillance it protects against.**
*Fog Data Science — 28 Aug 2026, confirming §140 in the company's own words*

§140 recorded a suspicion: that a suppression keyed to a Mobile Advertising ID
covers one value of a rotating identifier, and therefore expires. Fog was asked
three direct questions and answered all three without hedging. The suspicion is
now a documented fact.

> **1.** *"Fog's Data Services opt-out and suppression process is keyed to the
> specific MAID submitted. Fog does not maintain a durable identity or device
> linkage designed to associate a subsequently reset or replaced MAID with a
> previously submitted MAID for opt-out purposes."*
>
> **2.** *"If a Data Supplier later provides information associated with a
> different MAID, Fog does not have a mechanism that identifies that new MAID as
> the successor to a previously suppressed identifier."*
>
> **3.** *"Fog does not receive notice when a particular consumer's or device's
> advertising identifier is reset and therefore cannot notify the consumer when
> that occurs ... the suppression remains effective for the exact MAID submitted,
> but it does not automatically transfer to a replacement advertising identifier."*

So, stated plainly:

> **A MAID-keyed opt-out has an expiry date set by the operating system rather than
> by the person who submitted it, and its lapse is silent on both sides.** The
> consumer is not told. The broker is not told. The device carries on producing
> location data under its next identifier, arrives from a supplier as an
> unrecognised MAID, and matches nothing on the suppression list.

### The part that is genuinely surprising

The second answer contains a sentence that reframes the whole problem:

> *"Maintaining such a relationship would require Fog to maintain **additional
> persistent linkage between identifiers**, which is not part of Fog's current Data
> Services architecture."*

A suppression that survived resets would require a graph tying successive
advertising IDs to one device or person. **The mechanism that would make the
privacy protection durable is the same mechanism that would make the underlying
dataset more invasive.**

That is not a gotcha and should not be written up as one. Declining to build
cross-identifier persistence is a defensible choice and plausibly the more
privacy-protective one: a company that could reliably carry a suppression across
MAID resets would be a company that had solved persistent device identity, and
would then hold something considerably more powerful than what it holds now.

But the consequence follows regardless of intent, and it is invisible from outside:

- **You cannot have a durable suppression in a MAID-keyed system** without the
  linkage such systems are designed not to keep.
- So the honest ceiling on this category is *"suppressed until your phone decides
  otherwise"*, and no amount of persistence by the consumer changes that.

### What it means for the practice

- **Stop treating a MAID opt-out as an outcome.** It is a lease, not a deletion.
  Record it with the expiry property attached, or a later pass will read
  "suppressed" and believe it.
- **The retrieval problem compounds it.** iOS never displays the IDFA; recent
  Android replaced the display with a delete control (§146). So the consumer is
  asked to supply, repeatedly and on an unknowable schedule, a value the platform
  will not show them once.
- **If a MAID is submitted, use the anonymous form, never an email reply.** Fog's
  form takes the MAID alone — no name, address, DOB, ID document or account — and
  Fog confirmed in writing that it requires no identity verification. Replying in
  a named thread would attach the identifier to the person, which is §144 exactly.
- **Weigh the payoff as decaying.** Fog's handoff was queued on the basis that one
  MAID unlocks Fog and Foursquare. Still true — but each unlock is temporary,
  while the cost of handing a location broker a device identifier is not.

### On the quality of the answer

Fog also declined to treat the submission as a CCPA request, correctly, because
California residency was not established — and reviewed it under their published
procedures anyway. And in the earlier message they told the subject to **stop
sending personal data**, saying the date of birth, historical addresses, phone
numbers and profile URL were unnecessary and would not improve the search.

Three direct answers to three direct questions, one of which made their own
product look less durable than a vaguer reply would have. That is worth recording
alongside the finding, because this file is mostly about companies that answer
badly, and the contrast is the point: **the architecture here is the problem, and
the company describing it accurately is the reason we know.**

**Related:** §131, §140, §144, §146, §149a; `_CATEGORY_VARIANTS.md` "Do not hand
over a device identifier to establish that one is not held".


---

## §151

**Two companies drew the same map, and the subject lives outside it.**
*ListMatch and Catalist — 28 Aug 2026, independently, hours apart*

ListMatch's autoresponder carries a sentence that is easy to skim past and is
probably the most consequential disclosure this project has recorded:

> *"As of 2024 we do not sell/share/buy data in the following states:
> **CA, CO, CT, DE, IA, IN, KY, MD, MT, NE, NH, NJ, OR, TN, TX, UT, VA, VT**"*

Eighteen states. They correspond closely to the states that have enacted
comprehensive consumer privacy legislation. **Pennsylvania is not among them**,
because Pennsylvania has no such statute.

So this is not a company that complies with the state privacy laws. It is a company
that has **withdrawn from the states that have them and carried on trading in the
states that do not.** The compliance strategy is a map.

### It is not one company's quirk

Earlier the same day, Catalist listed the states where it will disclose specific
pieces of personal information: CA, CO, OR, MT, DE, IA, NE, NH, NJ, TN, MD, IN, KY,
RI.

Two unrelated companies — a B2B email list broker and a national voter-file
operator — with no reason to coordinate, produced near-identical maps:

```
Catalist's 14 access states, minus ListMatch's 18 withdrawal states:  RI
ListMatch's 18, minus Catalist's 14:  CT, TX, UT, VA, VT
overlap: 13 of 14
```

That is the same line drawn twice by people looking at the same statute book. **The
industry knows exactly where the borders are**, and both lists put Pennsylvania
outside.

### What this actually means for a request from an unregulated state

Every letter this project sends says *"where applicable"*, precisely because the
subject cannot assert CCPA rights. Until now that read as a legal nicety. It is
better understood as this:

> In an unregulated state, a privacy request has **no statutory floor at all**.
> Everything obtained is obtained because a company chose to give it. There is no
> escalation, no regulator to complain to about a refusal, and no consequence for
> ignoring the letter entirely.

That reframes the whole results set. The 54 confirmations are not compliance —
several companies said so outright. Catalist: *"honors requests ... regardless of
your state of residence."* Fog: reviewed it under published procedures having
correctly noted that California residency was not established. Astoria: suppressed
without being obliged to. **Those were courtesies, and they should be recorded as
courtesies**, because a courtesy tells you something a compliance obligation does
not — it tells you who the company is.

### The uncomfortable corollary

The response to a patchwork of state laws, for at least one broker, has been to
**concentrate the trade in the people the laws do not cover.** A resident of a
regulated state gets removed from ListMatch's dataset by geography. A resident of
Pennsylvania stays in it, and is now marginally more valuable for being one of the
remaining ones.

That is not a failure mode this file can fix, and it is not a criticism of the
letter template. It is the shape of the terrain, and it belongs written down
because it explains why the work is harder than the statutes suggest — and why
"where applicable" is carrying more weight in these letters than it looks like it
is.

### Practice

- **Record which basis a company applied.** "Honored under published policy" and
  "honored under statute" look identical in a status column and are different
  facts. Where a company says which, put it in the note (§139).
- **Expect no leverage, and be pleasantly surprised.** The letters already read as
  requests rather than demands, which is the right register for an unregulated
  state and happens also to work better in regulated ones.
- **A state list in an autoresponder is a disclosure.** Read it. It tells you the
  company's legal map, and by omission it tells you where you stand on it.

**Related:** §97 (DROP, California residents only), §138, §149a (the registry is a
directory, not a doorway); `_FAMILIES.md` on ListMatch's supplier list.


---

## §152

**A duplicate storm turned out to be an enumeration, and it audited the other agent.**
*Wodwo — 28 Aug 2026*

Wodwo sent **five** acknowledgements in twenty-eight seconds. The obvious reading is
a mail loop, and the obvious response is to note it as noise and move on. The
message sizes differed slightly — 21990, 21969, 21970, 21976, 21957 bytes — which
was the only reason to look further.

Each names a **different email address**:

```
"Your privacy request for [address 1] has been received"
"...for [address 2]..."
"...for [address 3]..."
"...for [address 4]..."
"...for [address 2]..."            <- repeat of the second
```

Four distinct addresses, one duplicated. **Wodwo's intake emits one acknowledgement
per identifier it parsed** — which makes the storm an accidental instance of §139
enumeration. Their system is telling you exactly what it read.

### And what it read was not the whole letter

The identifier set for this subject is **twelve** email addresses. Wodwo
acknowledged four. The natural first suspicion is that their parser truncated.

It didn't. The four it named are *precisely* the four in the letter it received —
verified against the full text quoted back in two other replies the same morning
(Inmar/OwnerIQ and Datasys/Media Direct), both of which show:

```
Email addresses: [four addresses, all at one consumer mail provider]
```

— where the project's full set is twelve, spanning six providers including
three that no longer exist.

So Wodwo parsed correctly and completely. **The shortfall is upstream.** Those
letters were sent by the cloud session (§147), whose template carries a reduced
identifier block: four of twelve email addresses, and — in both verified samples —
**none of the sixteen prior addresses and none of the eleven prior phone numbers.**

The same letters contain this sentence:

> *"This request covers records associated with ANY of the identifiers listed above
> — every email address, every prior address, and every prior telephone number, not
> only the current ones. Please search each of them."*

The letter promises lists it does not contain. A recipient acting on it in perfect
good faith searches four keys and reports honestly that it found nothing.

### Why this matters more than it sounds

The project's whole method rests on one claim, repeated in every letter and
justified at length: **records are held against details a person no longer uses.**
Prior addresses and disconnected numbers are not padding — for an address-keyed
file they are the search. A letter that drops them is asking the wrong question
politely.

And the failure is silent in both directions. The broker cannot know identifiers
were withheld. The tracker records `submitted` either way. The only reason this
surfaced is that one company happened to acknowledge per-identifier, and happened
to do it five times, and the byte counts happened to differ.

> **A confirmation is scoped by what the letter contained, and nothing downstream
> records that scope.** Two letters to the same broker, one with twelve keys and
> one with four, produce identical-looking `submitted` rows and identical-looking
> "no records found" replies.

### Not fixed here

The cloud session's template is not this session's to rewrite mid-flight — the same
reasoning as §149's reverted registry change and the `is_role_address` whitelist
left alone in §147. Flagged to the user, with the two verified samples named so the
claim can be checked rather than taken on trust.

What is worth doing regardless: **when a reply enumerates identifiers, diff the
enumeration against what was actually sent.** It is the only free audit of letter
quality available, and it arrives disguised as a duplicate.

**Related:** §139 (enumeration reveals what the work was done on), §147 (two
agents, divergent state), §148 (a measure computed from a private view).


---

## §153

**Re-verification on a common name returns other people, and the naive check calls it a regression.**
*Radaris and Nuwber — 28 Aug 2026*

With sending capped for the day, the useful work was the step the project has
mostly deferred: **checking whether the removals held.** `verify_removals.py` listed
405 brokers due, of which exactly **two** have a recorded search URL. The rest say
"no search route recorded yet" or need a form POST — which is its own finding about
how much of this cannot be automated, but not today's.

### What the check returned

Radaris — previously verified `gone` — served a results page saying **"3 people
found"** for the subject's name in his current city, containing that name **sixty-four
times.**

Any keyword test — *is the name on the page?* — reports a regression. The removal
would be recorded as reverted, the broker written to again, and the project would
have manufactured a false accusation out of its own tooling.

**None of the three is him.** Reading the actual entries:

| # | Age / born | Home | Address history | Verdict |
|---|---|---|---|---|
| 1 | 47 / 1978 | Bradford, ME | Bradford ME, Charleston ME, **[subject's current city]**, Shermans Dale PA, Fort Lauderdale FL, Lehi UT | **not him** — different middle initial, born a year earlier, none of the sixteen prior addresses match |
| 2 | 36 / 1990 | Albion, IN | Albion IN, Patrick AFB FL, Pittsfield MA… | not him |
| 3 | deceased | Shermans Dale, PA | Shermans Dale PA, Bradford ME, Bangor ME… | not him |

Three other men share the name and the region. The removal held.

### The trap, stated generally

> **On a common name, absence of *your* record and presence of *the name* are
> perfectly compatible.** A verification that tests for the name tests the wrong
> thing, and fails in the direction that looks like diligence.

So a verification needs **discriminating identifiers**, decided before the check
rather than after: a middle name, a birth year, and — most reliably — an address
history. Entry 1 above is the instructive case: right region, age within a year,
and the current city present. Only the address history separates it, because a
person's twenty-year trail of addresses is close to unique in a way a name and a
city are not.

That is the same fact the letters have been asserting all along — *records are held
against details a person no longer uses* — turned around and used as a
disambiguator instead of a search key.

### The thing that cannot be settled from outside

Entry 1 lists **the subject's current city** in a residence history that is
otherwise entirely Maine, Florida and Utah. Two readings:

- a different man of the same name genuinely lived there; or
- **the subject's current address has been merged into that man's cluster.**

The second would be a misattribution of exactly the kind these letters keep raising
— a wrong record about a real person, acted on by third parties who have no way to
know it is wrong. It is recorded as an open question rather than a finding, because
the page cannot distinguish them and asserting either would be the §143 mistake.

### Nuwber, and a different failure

`nuwber.com/search` returned **HTTP 403** to a plain fetch with a browser
user-agent — bot detection, and a 92KB block page rather than an error. So the
earlier `gone` verdict is **unrefreshed, not reconfirmed**, and the note says so in
those words. Queued as a `verify` handoff needing a real browser.

> A check that could not run is not a check that passed. Record the blocked attempt,
> or the next pass reads an old verdict and a recent timestamp and concludes both
> are current.

### What this says about the 57 confirmations

They rest almost entirely on **what companies said**, not on what the indexes show.
Two of 405 were even checkable by URL today, and one of those was blocked. That is
not an argument against the letters — a written confirmation is worth having — but
it is the honest boundary of the result, and §151 already established there is no
regulator to escalate a false one to.

**Related:** §135 (suppression vs deletion), §138 (what makes an answer
corroborated), §143 (not over-reading a single artefact), §151 (no statutory floor);
`scripts/verify_removals.py`.


---

## §154

**The suppression I asked for would have harmed strangers.**
*First Direct — 28 Aug 2026, a correction from the other side*

Every letter this project sends carries some version of the same line:

> *"Please search and suppress every address and number listed, not only the ones I
> still use."*

It is the project's signature ask, justified at length in §152 and elsewhere:
records are held against details a person no longer uses, so a suppression keyed to
the current address misses most of what exists.

First Direct's Chief Privacy Officer declined half of it, and was right:

> *"We do not suppress physical addresses by address alone, as those addresses may
> now be associated with other consumers."*
>
> *"We do not add historical telephone numbers to our permanent phone suppression
> file based solely on prior ownership. Telephone numbers are frequently reassigned,
> and suppressing an old number indefinitely could suppress information belonging to
> its current owner."*

### Why this is a real error and not a technicality

Fifteen of those sixteen addresses are **houses where other people now live.**
Eleven of those phone numbers **almost certainly belong to eleven other people.**

Suppressing them by address or by number would have removed strangers from a
marketing file. They never asked for it, would never learn it had happened, and
some of them presumably want the mail. **The request was to do something to third
parties in order to protect the requester** — and the company caught it when the
requester did not.

The part that should sting: the *same letter* made the mirror-image argument about
the name.

> *"I would rather you removed nothing than removed a different [same-named
> person]'s record."*

The reasoning was already there, applied to a common surname, and simply not
carried across to an address left in 2004. §153 had established the day before that
address history is what distinguishes one person from another of the same name —
which is exactly why an address cannot be treated as belonging to one person
indefinitely.

### The corrected ask

- **Name-plus-address pairs, not addresses.** "Suppress records associated with me
  at these addresses" — not "suppress these addresses". A compiled file is keyed on
  the pair anyway, so this loses nothing and is what First Direct did voluntarily.
- **Do not ask for permanent suppression of disconnected numbers.** A number is a
  reassignable resource. Ask that records *linking that number to this person* be
  suppressed, which is the actual concern.
- **Say the third-party point out loud in the letter.** A company that has not
  thought about it will suppress by address if asked; the ones who have will decline
  and may think less of the request. Better to pre-empt it: *"as name-and-address
  pairs, not by address alone — those addresses have other residents now."*

### On the exchange generally

First Direct, across three messages: explained why it converts deletions to
suppressions and offered to do otherwise; volunteered the entire CCPA disclosure set
unprompted, naming client types concretely rather than as "marketing partners";
confirmed the suppression is **exclude-only** in terms that answered the question
exactly; stated plainly that it does **not** pass suppression upstream, so the
boundary is known; and declined part of the request for a better reason than the
reason for asking.

That last is the rare one. Companies comply or refuse. **Very few push back on the
substance and turn out to be right**, and when one does, the correct response is to
withdraw the ask and change the template — not to record it as a partial refusal.

The compiler names remain unanswered after three attempts, now with an explicit
invitation to say "commercially confidential" instead, since an unanswered question
cannot be distinguished from a declined one.

**Related:** §135 (deletion vs suppression), §138, §144 (the letter creates the
record), §152 (the identifier block), §153 (address history as the disambiguator).

---

## §155

**The opt-out form sits on a site whose policy converts form submission into telemarketing consent.**
*Media Resource Group — 28 Aug 2026*

Media Resource Group is a direct-mail list company: registered as a data broker in
California, licensed in Oregon, Texas and Vermont. Its published privacy policy
contains this, in the section about how it uses personal information:

> *By submitting your personal information by and through our website offerings by
> clicking on the consent button on the opening page of this website, and thereby
> providing your express prior written consent, you agree that such act constitutes
> an inquiry and/or application for purposes of the Amended Telemarketing Sales
> Rule ... As such, notwithstanding that your telephone number may be listed on the
> Federal Trade Commission's Do-Not-Call List, and/or on applicable state
> do-not-call lists, as a result of your actions, we retain the right to contact
> you via telemarketing.*

Read that alongside the fact that the opt-out and do-not-sell pages are also forms
on that website, into which a consumer types a name, a postal address and a
telephone number.

I do not know that the clause reaches those pages. It is conditioned on "clicking
on the consent button on the opening page", which may be a different control
entirely. That is exactly the point: **a consumer cannot tell from outside, and the
only way to find out is to submit the form.**

### The shape of the problem

The project has catalogued a lot of ways a privacy mechanism fails quietly. This is
a new one, and it is worse than the others, because every previous failure mode
made the request *ineffective*. This one raises the possibility that the request is
*counter-productive* — that the act of asking to be left alone is recorded as
permission to call, and overrides a federal Do-Not-Call listing that was working
until the consumer tried to protect themselves further.

The consumer's position is:

  - do nothing, and remain in the file;
  - use the form, and possibly convert a DNC-listed number into a consented one.

That is not a choice a privacy mechanism should present.

### What was actually done about it

Not an accusation. A question, in writing, with the reasoning stated:

> *"PLEASE CONFIRM IN WRITING that submitting a do-not-sell, do-not-share or
> do-not-mail request through your website does not constitute an inquiry or
> application under the Telemarketing Sales Rule, and creates no prior express
> written consent under the TCPA."*
>
> *"I do not suggest that is your intention. I do think a consumer should not have
> to weigh whether asking to be left alone might be recorded as permission to call,
> and I would like the answer in writing so that the next person who asks can be
> pointed at it."*

Two things make that the right form for it. The clause probably *is* aimed at
lead-generation forms rather than opt-out forms — asserting otherwise would repeat
the §149 mistake of stating something I had not verified. And a written "no, it does
not" is more useful than being right: it can be cited by anyone else, whereas being
right in a private note helps nobody.

The letter also becomes self-justifying. It opens by explaining that it is an email
rather than a form submission, and the clause is the reason. A broker who asks why
the designated method was not used has the answer in the first paragraph.

### The generalisation

**Read the consent language on a broker's site before using its opt-out form, not
only the privacy rights section.** The rights section describes what the form does.
The consent language describes what SUBMITTING ANYTHING does, and the two are
written by different people for different purposes.

Specifically, look for:

  - TSR "inquiry or application" language — it manufactures the established business
    relationship exemption that permits calling a DNC-listed number;
  - TCPA "prior express written consent" language — it authorises autodialled calls
    and SMS;
  - any clause that attaches consequences to "submitting information through this
    website" without distinguishing which form.

Where such language exists and the opt-out is a web form, **prefer the email route
and say why**. The statutes contemplate a business receiving a request outside its
designated method; they do not contemplate the designated method carrying a cost.

Related: §146 (which right is free tells you where the mechanism lives), §156 (the
same company logs the IP of anyone who clicks the opt-out link).

---

## §156

**Clicking "Opt Out" sends the visitor's IP address to the company.**
*Media Resource Group — 28 Aug 2026*

Same company as §155, a separate finding, and this one is not a question — it is
readable in the published source.

The site ships a `trackClick` helper. It fetches the visitor's public IP from a
third-party lookup service, then POSTs `{type, element, url, ip_address}` to the
company's own tracking endpoint. The footer link labelled **"Opt Out"** is wired to
call it, with both arguments set to the string `"Opt Out"`.

So: a person who has never dealt with this company, who arrives to ask that their
data not be sold, generates — *before reaching the form* — a dated record at a
marketing-data company, keyed to a network identifier they never supplied and
cannot see, labelled with the fact that they were looking for the opt-out.

### Why this is its own category

§150 recorded a version of this: the durable opt-out for a location data broker
would have required the subject to hand over the mobile advertising ID that made
the tracking possible. That was a *trade* — the mechanism asked for something.

This asks for nothing. There is no consent step, no field, no disclosure at the
point of collection. The collection is a side effect of the click, and the clicked
element is the one labelled with the consumer's intention to withdraw.

Call the pattern: **the privacy page is instrumented like a marketing page.**
It is presumably not malice — one analytics helper, applied to every link in the
footer, and nobody asked whether one of those links was different from the others.
That is exactly why it is worth writing down: the failure needs no bad intent, and
nothing on the page reveals it.

### How it was found, and how that was handled

The site is served as an **un-minified webpack development build** — React DevTools
warnings, `./src/` module paths, a 2.6 MB `bundle.js`, the create-react-app "run
`npm start`" comment still in the HTML. Every route returns the same empty shell to
a text fetch; the entire application, including the privacy policy text, lives in
the bundle.

Two consequences.

**For the letter.** It says how I know, in a clause, and notes the dev build as
something they may want to look at — along with the fact that the same bundle
exposes internal file paths and an API token, **which was not reproduced in the
letter and is not in this repository.** Explaining the provenance is what separates
a useful report from something that reads as surveillance, and the token is theirs.

**For the tooling.** `discover_contacts.py` finds nothing at this domain, and would
have found nothing however many paths it tried, because `/privacy`, `/ccpa`,
`/contact` and `/` all return the identical CRA shell. The published rights address
`info@mrginc.com` appears eight times — inside the bundle. A JS-only site is
invisible to every text-based scraper in this repo, and "no published privacy
contact" is the wrong conclusion to draw from it.

That is a real gap and it is worth stating plainly rather than fixing hastily: the
scanner's honest-failure doctrine (report nothing rather than guess) is correct, but
"nothing found" at a single-page app means "not looked at", not "not published".

Related: §145 (an A record that answers is not a website), §150, §155.

---

## §157

**A company name compressed into a domain guess landed on a different company.**
*Minerva BI — 28 Aug 2026*

The registry carried `minervabio.com` as the domain for **Minerva BI, Inc.**

That is not their domain. It belongs to an unrelated business and answers with a
mod_security block. The registrant is at **minerva.io** — its footer names the
entity, and its privacy policy gives the company's Brooklyn address.

The error is legible once seen: *Minerva BI* → *minervabio* → *Minerva Bio*. A
catalogue-derived domain guess collapsed a two-letter suffix into a word, and the
word happened to belong to somebody else.

### Why this is more than a typo

Every domain-keyed tool in this repo would have followed it:

  - `discover_contacts.py` would have probed a stranger's privacy pages and, if any
    published a role address, offered it as this broker's route;
  - `check_email_domains.py` would have reported `minervabio.com` deliverable — it
    is;
  - a letter sent to a `privacy@` address at that domain would have been a request
    about one person's data, sent to a company that has never held it, listing
    twelve email addresses, sixteen prior addresses and eleven telephone numbers.

The scanner's ROLE-prefix rule (§ in `discover_contacts.py`: report nothing rather
than a wrong address) exists to prevent writing to the wrong *mailbox*. It does not
help when the wrong *company* is the input. **A guard on the output cannot repair a
bad key.**

### The check that catches it

Cheap, and it should be routine before trusting a catalogue-derived domain: fetch
the site and look for the registrant's exact corporate name in the footer or the
privacy policy. Minerva's page carries "© 2026 Minerva BI, Inc." — one string,
decisive. `minervabio.com` carries nothing of the kind, and could not, because it is
not them.

Where a domain is *inferred* rather than filed by the company, treat it as a lead,
not a fact. The registry contact address is usually the better anchor: here
`justin@minerva.io` was on file the whole time, and the domain in it was right while
the domain field was wrong.

Related: §145, §149.

---

## §158

**A company that says out loud what §149a had to be argued.**
*Minerva BI — 28 Aug 2026*

§149a records a correction from Optimal's outside counsel: the contact published in
a state data broker register is *a disclosure*, not a designated request channel,
and treating it as "the route the statute directs consumers to" was wrong.

Minerva's privacy policy states the same distinction in its own words, and is the
first company in this project to do so explicitly:

> *Minerva has designated the following methods for submitting consumer requests
> under the CCPA, including access, correction, deletion, and opt-out of sale or
> sharing: Webform ... Toll-Free Number ... To ensure secure and efficient
> processing, Minerva only processes data subject requests submitted via these
> designated methods. Requests sent to other channels, including email, will receive
> an automatic response redirecting to the webform. For general inquiries unrelated
> to data subject rights, contact: privacy@minerva.io*

Three separate addresses are therefore in play, and they are three different things:

| what | which | what it is |
|---|---|---|
| `justin@minerva.io` | the CA register contact | a published disclosure |
| `privacy@minerva.io` | the policy's general mailbox | explicitly *not* for rights requests |
| `preferences.minerva.io` | the policy's designated method | the only channel that starts a clock |

**No letter was sent.** A request to either mailbox is stated in advance to produce
an autoresponder pointing at the form, so the send would have bought a deflection
and spent a slot. The broker is queued for the form instead.

That is the operational rule this section exists to fix in place: **when a policy
names a designated method AND says other channels are redirected, believe it, and go
to the form.** The email route is the project's default because most brokers put
their CAPTCHA on the form and are obliged to honour a written request anyway — but
"most" is not "all", and a company that has published the answer has removed the
need to guess.

The portal is a **DataGrail** Privacy Request Center, which the repo has already
run end to end at `brokers/seamless_ai.md`: state picker defaults to Virginia,
Pennsylvania is accepted, and the flow terminates at an hCaptcha. So the handoff
note is precise rather than exploratory.

One thing worth keeping from the reconnaissance, since the form will ask nothing
about it: Minerva's own front page advertises **270 million records, 1,000+
attributes, updated daily since 2010**, a "B2B2C" consumer graph — and the policy's
list of uses includes *"inferring and/or deriving characteristics ... (e.g.
estimated income, estimated net worth)"* and *"compiling and selling personal
information to third parties."* The policy is also unusually specific about process:
acknowledgement within 10 business days, response within 45 with one 45-day
extension, opt-outs within 15 business days, and request records kept for 24 months
including the outcome and the reason for any denial. That last commitment is worth
citing if the eventual response is thin.

Related: §146, §149a, §157.

---

## §159

**The suppression is a leaf, not a branch — and every letter has been pointing the wrong way.**
*First Direct — 28 Aug 2026*

Item 3 of this project's standard letter, sent to hundreds of companies, reads:

> *"DIRECT any service providers and third parties to whom you have sold, shared, or
> otherwise disclosed my personal information to do the same."*

That sentence points **downstream**. It assumes the company is a source, and that
the harm flows outward from it.

First Direct's Chief Privacy Officer answered a question I had asked in one line,
and the answer reframes the whole ask:

> *"Our data is obtained from third-party data compilers. Our suppression applies to
> First Direct's use and distribution of that data; we do not send our suppression
> file upstream to those independent data providers."*

### Why that is the sentence that matters

For a **pass-through reseller** — one of the five broker architectures, and a large
share of the direct-mail layer — the company is not a source. It is a customer of
compilers, and everything it holds arrived from somewhere else.

So the geometry is the opposite of what the letter assumes:

  - **Downstream direction** (what the letter asks for) reaches the clients who
    already received a file. Useful, and narrow.
  - **Upstream direction** (what the letter never asks for) reaches the compiler
    where the record actually lives, and would reach every *other* reseller buying
    from that same compiler.
  - **Upstream is the one that does not happen.** Stated plainly, unprompted.

The consequence is quiet and permanent. The suppression holds at exactly one
boundary. The compiler keeps supplying every other licensee. And it keeps supplying
*First Direct itself* — which is why their suppression file has to be durable, and
why the deletion-versus-suppression trade recorded earlier in the same thread is
not a technicality but the whole mechanism. Delete instead of suppress here and the
next feed reinstates you.

A suppression at a reseller is therefore a leaf on a tree whose trunk is untouched
and unnamed. It works. It just cannot spread.

### What to change

**Add an upstream ask to the reseller variant.** Downstream direction stays, but for
any company that says it sources rather than compiles, the more valuable request is:

  1. do you transmit suppression signals **back to your suppliers**? (Usually no —
     get it on the record either way.)
  2. if not, is there any **industry-wide or co-operative suppression file** those
     suppliers honour — DMAchoice, an association do-not-mail list, a co-op
     suppression — that a consumer could register with once instead of writing to
     every reseller in turn?

Question 2 is the operationally important one, and it is deliberately *not* a
request for supplier names. A company that has twice declined to name its compilers
can still answer it, because it gives nothing away. It converts a refusal into a
next step.

It also raises the priority of the **DMAchoice** item sitting in the handoff queue.
If a central registration is read by the compilers, one registration is worth more
than a hundred letters to resellers — and this project has been doing the hundred
letters.

### And the credit due

Nothing forced this answer. It was volunteered in reply to a question about
something else, and it makes their own suppression look narrower than a vaguer
answer would have. The best information in this project keeps arriving that way:
§152's enumeration, §154's correction, and now this. Companies that answer
precisely tell you more than companies that answer generously.

Related: §138 (corroboration), §154 (the correction from the same desk), §152.

---

## §160

**"We are not a data broker" — published by a company on the data broker register.**
*Martin Data LLC / USInfoSearch — 28 Aug 2026*

Three findings from one bounced letter, and they compound.

### 1. The address on the register does not exist

`ccpa@usinfosearch.com` is the contact published for **Martin Data LLC** on the
California data broker register. It hard-bounced: *"the address couldn't be found,
or is unable to receive mail."*

The domain is fine — Microsoft 365 answers on MX. It is the mailbox that is gone.
So a California consumer who does exactly what the register tells them to do sends
a request that is never received, and receives a bounce that looks like a technical
glitch rather than a broken statutory route.

This is §149 again — *an address is verified by a send, not by a source* — and it
is now the second register-published contact in a week to fail on contact. The
register is a directory of claims, and nobody checks them.

### 2. The privacy policy is a PDF, so no scraper can read it

`usinfosearch.com/privacy-policy/` returns **a PDF**, served at an HTML-looking URL.
Every text-extraction path in this repo receives `%PDF-1.6` followed by compressed
binary, finds no email addresses, and concludes there is no published contact.

`pdftotext` on the same bytes returns the entire policy in clean prose, including
the working contact address. The information was never hidden; the pipeline simply
could not see it.

Add to the §156 list of ways a published policy becomes invisible: a JS-only site
(Media Resource Group) and a PDF-behind-an-HTML-URL (here). Both return HTTP 200.
Both look like "nothing published" to a text fetch. Neither is.

### 3. The policy denies the registration, and describes the architecture

The policy opens:

> *"USInfoSearch.com is a national investigative service for credentialed users ...
> legally qualified to receive this information under the Gramm-Leach-Bliley Act
> (GLBA), the Drivers Privacy Protection Act (DPPA), or the Fair Credit Reporting
> Act (FCRA) ... **USInfoSearch.com is not a data broker.**"*

Martin Data LLC is on the register. Both statements may be true of different
entities or different activities — that is precisely why it is a question in the
letter rather than an accusation. But a consumer cannot tell from outside which
description governs the service that would return a report about them, and that
determines which rights are even available.

The next paragraph is more useful than the disclaimer:

> *"USInfoSearch.com does not store or retain information about consumers. The
> investigative service connects to a variety of permissible purpose federal and
> state data sets via API query for a person of interest and the information is
> returned ... which formats the resulting data into a comprehensive report on an
> individual."*

That is a **live-compile query engine**, described by its operator, in public. The
project catalogued that architecture as one of five; here is a company confirming
it in its own privacy policy.

### What follows for the letter, and it is a rewrite rather than a resend

If nothing is stored, a deletion request is **true and worthless at the same
moment**: there is nothing to delete, and the next query rebuilds the identical
report from the identical sources. Demanding one anyway invites a confirmation that
means nothing — the exact failure §138 exists to catch.

So the re-sent letter drops the deletion ask and says why, then asks for the three
things a query engine can actually answer:

  - **query-time suppression**, if any list causes a search to return nothing or a
    restricted result — with *"we have no suppression capability"* accepted in
    advance as a real answer;
  - **the upstream datasets and providers**, since that is the only layer where a
    removal could bite;
  - **the log**, which is the point.

**The log is the whole letter.** If a company retains nothing *about* consumers,
the only consumer records left are records *about searches*: who ran one, when, on
whom, under what claimed permissible purpose, and roughly what came back. A search
log is a record about the person searched for at least as much as about the
searcher — and for a GLBA/DPPA/FCRA-credentialed service it is the one thing that
must exist.

Conceding the architecture is what makes that ask answerable. A letter that
demanded deletion would have been declined in one line, truthfully, and the log
would never have come up.

Related: §138, §149, §156, and the skip-tracing section of `_CATEGORY_VARIANTS.md`.

---

## §161

**The exclusion they offer expires, covers strangers, and has to be re-done — and they say so.**
*Marketing Architects — 29 Aug 2026*

A nil result arrived sixty seconds after the letter:

> *"Marketing Architects has none of the personal data provided regarding this
> individual."*

Unqualified, and the letter had promised that an unqualified nil closes the matter.
It is closed. The finding is in what was offered instead.

> *"To exclude this individual from targeted advertising, we require an IP address.
> IP address may be found by using third party lookup services ... Please keep in
> mind that devices using the same Wi-Fi network may have overlapping IP addresses
> and IP addresses can be changed by the user or their internet service provider,
> so these steps may need to be repeated later."*

Read the caveat as a specification of the product being offered. The exclusion:

  - **is not reliably about the requester** — an IP identifies a network, so
    suppressing it excludes the household and its guests. Asking for it means asking
    a company to exclude people who never asked to be excluded, which is the same
    error §154 caught in the opposite direction;
  - **is not reliably about all of the requester** — it misses every device on any
    other network, so it does not cover the phone that left the house;
  - **expires silently** — "may need to be repeated later" means the opt-out lapses
    at the next lease renewal, with nothing to signal that it has, and the consumer
    believing throughout that it holds.

And obtaining it requires the consumer to visit a third-party lookup service and
then hand a fresh, dated network-address-to-name association to an advertising
company that, by its own account, holds nothing about them. **The price of the
exclusion is creating the record.**

### Why this is a distinct entry rather than another §150

§150 (Fog, mobile advertising ID) recorded a *trade*: the durable opt-out required
surrendering the identifier that made the tracking possible. This is worse in a
specific way — **the identifier being asked for is not even a good identifier for
the job**, and the company says so in the same paragraph. It is a trade where the
thing received is defective by the seller's own description.

Name the pattern: **an opt-out keyed to an identifier that is neither stable nor
exclusive to the person.** It looks like a mechanism, it is offered in good faith,
and it cannot do what a consumer will assume it does.

### The response, and the counter-offer

Declined, on the record, with their own caveat quoted back — because a refusal
without a reason reads later as losing interest (§ the Outreach thread made the
same point about unverified addresses). Credit given too: most companies offering
an IP-keyed opt-out do not mention that it lapses.

Then a counter-offer, which is the part worth reusing. CTV audiences are
increasingly resolved through **hashed email** rather than raw IP. A hash is
durable, portable across devices, and unambiguously one person — everything an IP
is not. So: if any platform or supplier in the chain accepts a hashed email as a
suppression key, addresses will be supplied willingly, and they can hash them
themselves from the thread. *"Not available"* stated in advance as a complete
answer.

That is the general move for identifier-keyed businesses, and it is now in three
letters this week — MaxMind, Media.net, and here. **Do not send the identifier they
ask for; offer the one you can prove is yours, and ask them to derive the rest.**

One more thing worth noting: the reply splits rights across two policies — a
Product-and-Services policy for the CTV campaigns and a Website-and-Business
Representative policy for people who deal with the agency — and conditions
compliance on the requester being *"a California resident"*. The subject is a
Pennsylvania resident. Another map drawn without him in it (§151).

Related: §150, §151, §154.

### §160a — what the tooling fix actually fixed

`discover_contacts.py` was patched the same evening. Being precise about the result
matters more than claiming a win, because two of the three gates are still shut.

**Fixed, and verified against the live sites:**

  - **PDF policies.** A response beginning `%PDF-` is now passed through
    `pdftotext` instead of being decoded as UTF-8 into binary noise. Verified on
    the usinfosearch policy bytes: 1,930 characters of clean prose, and
    `customerservice@USInfoSearch.com` recovered from it. A `None` return still
    means *unreadable*, never *empty*.
  - **Single-page apps.** When a page matches a CRA/SPA shell and yields no
    addresses, the first same-origin JS bundle is fetched and appended. Verified on
    mrginc.com: the shell is 2,600 bytes and contains nothing; the bundle is 2.6 MB
    and contains `info@mrginc.com`. The read cap is raised to 4 MB for bundles
    only, because that address sits past 580 KB and the old 600 KB cap would have
    truncated just short of it.
  - **Trailing-slash paths.** `/privacy-policy/` and `/privacy/` added after the
    bare forms. Not redundant: usinfosearch serves the policy at the slashed form
    and returns 404 — no redirect — for the bare one.

**Not fixed, and worth stating plainly:**

  - **The ROLE gate still filters both addresses.** `info@` and `customerservice@`
    are not privacy-role prefixes, so the scanner still reports nothing for these
    two domains even though it can now *see* what they publish. That gate is
    deliberate and stays: it exists because an earlier run returned a named
    individual's work address and, separately, an accessibility desk. Making the
    content readable and deciding what counts as a route are two different
    problems, and only the first was in scope tonight.
  - **usinfosearch blocks urllib below the header layer.** Adding the full Chrome
    navigation header set changed nothing: still `202 Accepted` and an interstitial,
    while curl gets the real document from the same URL. The discriminator is TLS or
    protocol fingerprint. That is not worth chasing and not something this scanner
    should be doing, so that address was recovered by hand and written into the
    registry instead.

So: one of the two documented invisibility problems is genuinely solved end to end,
one is solved up to a filter that is correct to keep, and one host remains
unreachable by design on their side. The `--limit 8` regression run completes
clean.

---

## §161a — the correction, which is the actual finding

*Marketing Architects — 29 Aug 2026, one hour after §161 was written*

§161 above opens: *"A nil result arrived sixty seconds after the letter ...
Unqualified, and the letter had promised that an unqualified nil closes the matter.
It is closed."*

That was wrong, and it was wrong in precisely the direction this document exists to
guard against.

The reply is an **autoresponder**. I know because it fired a second time, verbatim,
against a two-paragraph follow-up that contained no identifiers and asked one
question — whether a hashed email could serve as a suppression key — which the
canned text does not address anywhere. Same opening sentence, same body, same
minute.

So this:

> *"Marketing Architects has none of the personal data provided regarding this
> individual."*

is not the output of a search against twelve email addresses, sixteen prior
addresses and eleven telephone numbers. It is a fixed string that would have come
back from an empty message.

### The tell was in my own note

The subject line reads `[PRIVACY-AUTO]`. I quoted that string in the tracker entry
while recording the message as a substantive result. The response time — sixty
seconds — is in the same note, described as "templated but responsive," which is
almost the right observation stopped one word early.

§138 exists to catch exactly this: **a confirmation is corroborated only by
something that only this request could have produced.** An itemised match list, a
per-right split, a nil stated against named identifiers. A sentence that would be
identical for every consumer who ever writes is none of those. I have applied that
test to dozens of companies this month and did not apply it to myself for an hour.

### Why it mattered mechanically, not just for the record

`not_found` is a **terminal** state. `queue_batch` will never surface a broker in it
again. Left alone, that entry would have settled this company permanently on the
strength of a form letter, and nothing downstream would ever have questioned it —
the exact silent failure, produced by my own bookkeeping rather than by a broker.

Reverted to `submitted` via `--regressed`. The flag's label is imperfect: the broker
withdrew nothing. What regressed is the evidence.

### Name the class

**The deflection that reads as a result.** A refusal ("use our web form") is
obviously not an answer and gets filed as one. An autoresponder that happens to
contain a *substantive-sounding assertion about your data* is far more dangerous,
because it satisfies the reader's expectation of an outcome. Marketing Architects'
version is unusually convincing: it describes the business accurately, explains the
CTV exclusion mechanism, links two policies, and states a nil. Everything in it is
probably true in general. None of it is about the person who wrote in.

**Detection rules, cheap and worth applying every time:**

  - an `[AUTO]`, `[PRIVACY-AUTO]`, `noreply`, or `+noreply` marker anywhere in the
    subject or sender — treat any assertion in the body as unverified;
  - a reply in under about two minutes on a request that would require searching a
    marketing file;
  - **the decisive test: write back with something that demands a different
    answer.** If the same text returns, nobody read either message. It costs one
    send and it settles the question.

That third test is now the standing check for any nil result that arrives fast, and
it is the only reason this entry exists — the follow-up was sent to ask about hashed
email, not to probe the mailbox, and it exposed the autoresponder by accident.

### What survives from §161

Everything quoted from their published text, because none of it depended on a search
having been run: the IP-keyed exclusion, and its three defects stated in their own
paragraph — overlapping addresses on a shared network, changed by the user or ISP,
and *"these steps may need to be repeated later."* That is still a real finding about
a mechanism that is really offered. What does not survive is the claim that anyone
looked for this person's data before saying they held none.

Related: §138, §161, and §152 — where an enumeration of duplicate acknowledgements
also turned out to say more about the sender's automation than about the request.

---

## §162

**The privacy address on their own live policy does not exist.**
*Multimedia Lists — 29 Aug 2026*

§149 established that a register-published contact is verified by a send, not by a
source. §160 found a register address that had simply died. This is the next step
down, and it is worse.

Multimedia Lists' current privacy policy names a designated privacy contact:

> *Privacy Officer, Multimedia Lists, Inc., 46 Park Avenue, Asheville, NC 28801*
> *Compliance@Multimedialists.com*

The mailbox does not exist. The letter bounced in three seconds: *"the address
couldn't be found, or is unable to receive mail."* The domain is fine — Microsoft
365 answers on MX — so this is one missing mailbox, not a mail failure.

### Why this is a different failure from the register ones

A state register is a filing. Filings go stale between periods, contacts leave, and
nobody re-checks. That is bad but it is at least explicable.

**This is the company's own current website, describing its own rights channel,
today.** A consumer who does exactly what the policy instructs sends a request
nobody receives and gets back a bounce that reads like a technical hiccup rather
than a broken statutory route. A reasonable person would try once, get a
mailer-daemon message, and conclude they had mistyped it or that the company was
stonewalling. Neither is true, and there is nothing in the bounce to suggest the
third possibility.

The tooling confirms how invisible this is from the outside.
`discover_contacts.py` — patched the same evening to read harder, and with its
honest-failure doctrine intact — probed this domain and returned exactly one
result: `compliance@multimedialists.com`, found on `/privacy-policy`, correctly. It
did its job perfectly and produced a dead address, **because reading a page cannot
tell you whether a mailbox behind it accepts mail.** Discovery and deliverability
are separate problems, and only the second one can be settled by sending.

### What was done instead of giving up

Three routes survive: a PrivacyPillar DSAR form linked from the policy as *"Do Not
Sell My Information"*, a toll-free number, and `sales@` — the only other published
mailbox.

The re-send went to the sales desk, and **leads with the defect rather than the
request**:

> *"I am writing to the sales address only because the privacy one does not work,
> and I would guess you would rather know that than not ... I have no interest in
> making anything of this. I am telling you because it is cheap to fix and expensive
> to leave."*

That framing is the point of this entry as an operational note. A consumer request
arriving cold at a sales inbox gets forwarded or ignored. A message that opens by
telling a company something *useful about itself* gets read by a human, and the
request rides along behind it. It is also simply true and worth saying.

### And credit where it is due, because the same policy gets something right

> *"The 'opt-out' action effectively removes all information from our files, and
> places your information on a 'suppression' list. We will only retain enough to
> ensure your information is not reintroduced."*

That is the correct resolution of the deletion-versus-suppression problem this
project has spent months arguing for — retain the minimum needed to keep the door
shut — stated plainly by the company, unprompted, in a policy nobody made them
write that way. The reply quotes it back approvingly, because it is what is being
asked for and because a letter that only criticises is a letter that gets filed.

**The lesson generalises past this company:** a published contact is a claim about
where to write, not evidence that anyone is there. The only thing that verifies a
rights channel is a message that arrives — which means the bounce is not a wasted
send, it is the test result.

Related: §149, §156, §160.

---

## §163

**The company died, the file did not, and the register still points at the grave.**
*Near / Azira — 29 Aug 2026*

`queue_batch` offered two brokers this tick: `near_north_america` (Near North
America, Inc., `privacy@near.com`) and `near_pte` (NEAR PTE LTD, `privacy@near.co`).
Both were location-intelligence businesses. Neither letter was sent, and the reason
is the finding.

### Both domains now belong to other people

  - **near.com** is operated by a different company entirely. Its own privacy
    policy, updated June 2026, names **INTENTS TECHNOLOGY, LIMITED** and describes a
    cryptocurrency interface. There is nothing about location data anywhere on it.
  - **near.co** redirects to an unrelated product at a third domain.

A letter to `privacy@near.com` would have sent twelve email addresses, sixteen
former home addresses, eleven telephone numbers and a date of birth to a crypto
company that has never held any of it. That is §157's harm — writing to a stranger —
arriving by a different road: not a compressed name guess this time, but **a
registry domain that expired and was re-registered by someone else.**

`check_email_domains.deliverable()` returns `True` for both. Of course it does: the
domains resolve and accept mail. Deliverability was never the question. **A live MX
record tells you a letter will arrive; it tells you nothing about who opens it.**

### The successor was already in the registry, unlinked

The location business now trades as **Azira** — `azira.com`, `privacy@azira.com`,
present in this repo as broker `azira` and written to on 24 August. The registry
years line up exactly with a 2024 succession:

| entity | California filings |
|---|---|
| NEAR PTE LTD | 2020–2023 |
| Near North America, Inc. | 2020–2023, 2024 |
| Azira, LLC | 2024, 2025, 2026 |

Near's filings stop where Azira's begin. Three rows in one registry describing one
continuous file, with nothing connecting them, and two of the three pointing at
domains that now belong to strangers.

### Why this is a gap nothing in the system closes

A state register records **the entity that filed**. It does not record what happened
to the data afterwards. When a data business is sold, wound up, or reorganised, the
database is an asset and it moves — and the consumer whose records are inside it
gets no notice, no forwarding address, and no way to find out. The register keeps
listing the dead company, with a contact that either bounces or, worse, reaches
whoever bought the domain.

So the follow-up went to Azira instead, asking four things:

  1. whether it holds, ingested, derived from or built products on Near-origin data;
  2. if yes, that the 24 August request be applied to it **including historical
     records predating the transfer** — a 2021 record is as much about the subject as
     last month's, and a suppression applied only to current ingestion would leave it;
  3. if no, **who should a consumer write to** — an estate, a trustee, a purchaser?
     Naming them is enough; the letter says explicitly it is not asking Azira to
     answer for anyone else, only to confirm they exist;
  4. and the general question worth more than this case: **when a data business
     changes hands, does the consumer suppression list transfer with the data — or
     does the file arrive at its new owner with the records intact and the objections
     stripped out?**

That fourth question is the one to reuse. If the answer is generally "no", then
every suppression this project has obtained from a company that later sells its
assets is a suppression with an expiry date nobody discloses.

### The operational rule

**Before writing to any broker whose registry filings have stopped, check who owns
the domain now.** The check is thirty seconds — fetch the site, look for the
registrant's corporate name in the footer or policy (§157) — and the failure mode it
prevents is the worst one available: handing a complete identifier set to an
uninvolved company. Lapsed filing years are the tell. A broker that filed in
2020–2023 and never again either died or was absorbed, and in both cases the address
on file is the least trustworthy field in the row.

Related: §149, §157, §159, §160.

---

## §164

**A privacy request that supplies a phone number may be consent to call it.**
*Networx Systems — 29 Aug 2026*

§155 recorded Media Resource Group's clause converting website form submissions into
TCPA consent, and noted it was conditioned on "clicking on the consent button on the
opening page" — narrow enough that whether it reached the opt-out form was a genuine
question.

Networx's is not narrow:

> *"By registering on the Sites **or otherwise providing Networx with a phone
> number**, you agree to receive recurring, non-emergency, automated promotional
> and/or marketing text messages, phone calls using a prerecorded message or
> artificial voice, and calls/messages delivered using an auto telephone dialing
> system ... from Networx, its affiliates, and/or designated Service Professionals
> and Fulfillment Partners at any number(s) you provide to Networx ...
> Notwithstanding that your telephone number may be listed on the Federal Trade
> Commission's Do-Not-Call [Registry]..."*

"Or otherwise providing Networx with a phone number" has no site, no form and no
button in it. Read literally it reaches **any** communication in which a consumer
supplies a number — including a letter asking them to stop.

### This is a problem with our own template, not just with their drafting

Every letter this project sends lists **twelve telephone numbers**, deliberately,
because records are indexed against numbers a person no longer uses. That is the
right instinct and §152 defends it at length.

But it means the standard letter hands a phone number to every recipient, and at a
lead-generation company whose terms treat *providing a number* as consent to
autodialled marketing — expressly overriding a Do-Not-Call listing — the letter
carries a cost that the letter itself was written to avoid. The subject's numbers
would be delivered to Networx, "its affiliates, and/or designated Service
Professionals and Fulfillment Partners", which is a lead network, not one company.

### The fix, which costs one paragraph

The letter opens with an express reservation, **before** the identifiers rather than
after:

> *"the telephone numbers below are supplied ONLY as search keys for this privacy
> request. This is not a registration, not an inquiry, not an application, and not
> consent of any kind ... nothing in this letter should be treated as prior express
> written consent under the TCPA or as an inquiry or application under the
> Telemarketing Sales Rule."*

Then it asks for that in writing, concedes the clause is obviously not aimed at
privacy requests, and offers the alternative rather than demanding: *"If you would
prefer I withhold the numbers entirely, say so and I will re-send without them,
accepting that the search will be less complete."*

The phone list is also labelled inline — `Prior phone numbers (SEARCH KEYS ONLY —
see the reservation above)` — so the reservation travels with the data if the letter
is excerpted into a ticket.

### The rule

**Read the consent language before sending identifiers, not just the rights
section** — and where a company's terms attach consequences to *providing* a
telephone number rather than to using a particular form, state the reservation in
the first paragraph.

Categories where this is worth checking every time: lead generation, home services,
insurance and loan comparison, home improvement, education, and anything describing
itself as a marketplace connecting consumers to providers. Those are precisely the
businesses whose model is delivering a phone number to someone else.

Related: §152, §154, §155.

---

## §163a — the check paying off the first time it ran

*Nova List / OnPoint Data Strategy — 29 Aug 2026*

§163 ended with a rule: **before writing to any broker whose registry filings have
stopped, check who owns the domain now.** It ran on the next batch and caught a
second succession within the hour — this one benign, and worth recording precisely
because the outcome was different.

`queue_batch` offered `nova_list` (Nova List Company, filings 2020–2023 and 2024,
then nothing). `novalist.com` redirects to `onpointdatastrategy.com`, under a banner:

> *"NOVA and Sunrise Data Services have now merged into 'OnPoint Data Strategy.'"*

OnPoint's California filing begins in 2025, exactly where Nova's stops. Same
signature as Near → Azira. But two things differ, and they change the response
entirely:

| | Near → Azira | Nova → OnPoint |
|---|---|---|
| domain now holds | an unrelated crypto company | the successor itself |
| successor in our registry | yes, but unlinked | yes, but **never contacted** |
| right action | refuse to send; follow up with successor | **one letter covering all three** |

So instead of two dead ends and a defensive note, this produced a single letter to
OnPoint that expressly covers **OnPoint Data Strategy, Nova List Company and Sunrise
Data Services**, and any file inherited from either predecessor. `nova_list` is
closed as handled-via-successor rather than left pending, and the note says to
reopen it only if OnPoint disclaims the Nova data — in which case their reply should
name whoever holds it.

Sunrise Data Services, incidentally, appears nowhere in this repo's registry at all.
The merger banner is the only reason it is now in scope. **A successor's own
marketing copy can name predecessors the register never captured** — worth reading
for that alone.

### The general shape

Lapsed filing years are not a reason to skip a broker. They are a reason to look
harder, and they resolve into one of three states:

1. **the domain now belongs to a stranger** — do not send (§163, Near);
2. **the domain redirects to a live successor** — write to the successor, naming
   every predecessor, and close the old row as handled rather than pending;
3. **the domain is dead and no successor is findable** — mark unreachable and record
   what was checked, so the next pass does not repeat the work.

Thirty seconds of checking distinguishes them, and only the first is dangerous.

### And one more from the same batch

`new_mexico_data_insights` carried a domain mismatch — registry domain
`newmexicodatainsights.com`, filed contact `privacy@eleris.com`. The same check
resolved it benignly: Eleris describes itself as "behind eight consumer brands we own
and operate", so it is plausibly the parent rather than an unrelated acquirer.

The mismatch then became the letter's opening question rather than a reason to stop:
**does the request reach all eight brands, or only the registered one?** If the
brands share a database, a deletion at one and not the others is not a deletion — and
a consumer has no way to discover the other seven, because nothing names them.

That is the useful generalisation. **A domain mismatch is a signal to check identity
before sending, and — once identity checks out — a question worth asking in the
letter.** The same fact that could have been a §157 disaster is, when it resolves
safely, a lever: a parent that operates several brands has just been asked to
enumerate them.

Related: §157, §159, §163.

---

## §165

**The mailbox that accepts everything and reads nothing.**
*North American Media — 29 Aug 2026*

§160 and §162 recorded published privacy addresses that do not exist. This is the
version that does not announce itself.

`angelan@namericanmedia.com` is the contact published for North American Media on
the California data broker register. The letter was **accepted** — SMTP fine, no
bounce, nothing anywhere in the delivery path to suggest a problem. Fifteen minutes
later an autoresponder arrived:

> *"This email is no longer active. If you need assistance, please email
> erinb@namericanmedia.com."*

### Why this is worse than a bounce

A hard bounce is a gift. It is loud, immediate, machine-readable, and it forces the
sender to do something. This project has three of them on file this week and each
produced a working re-route within the hour.

An abandoned mailbox produces none of that. The send succeeds. `queue_batch` moves
on. The tracker says `submitted`. The statutory clock is, as far as the consumer
knows, running. Nothing ever comes back, and the request is indistinguishable from
the very large number of requests that companies simply ignore — which is precisely
the failure mode this whole document exists to separate out.

**The only thing that revealed it was a courtesy.** Somebody at that company set an
autoresponder pointing at a colleague. Had they not — or had it been switched off
when the mailbox was decommissioned, which is the more usual housekeeping — the
letter would have vanished in complete silence and been recorded here as sent.

### The taxonomy, now three deep

| state | how it presents | how it is detected |
|---|---|---|
| **address does not exist** | hard bounce in seconds | automatic, unmissable |
| **domain gone / re-registered** | delivers to a stranger (§163) | only by checking who owns the domain first |
| **mailbox abandoned** | delivers, and is never read | **only by luck, or by silence over time** |

The third has no detector. There is no protocol-level difference between a message
sitting unread in a decommissioned mailbox and one sitting unread in a busy one.

### What follows operationally

Silence is not evidence of being ignored. It is evidence of *nothing*, and the two
things it could mean — deliberate non-response, or nobody home — call for opposite
next steps. That argues for a **second-address pass** over the long tail of
`submitted` brokers that have never replied: where a site or policy publishes a
different address from the register, the cheapest test is to write to it and see
whether the silence continues. That is a substantial piece of work and is noted here
rather than started tonight.

The re-send says so to them, plainly and without reproach:

> *"the register directs consumers to a mailbox nobody reads, and because it accepts
> mail rather than rejecting it, nothing on either side would ordinarily reveal
> that ... the next person who writes will not get an autoresponder pointing them
> anywhere if it is ever switched off."*

That framing — §162's lesson, that a message opening with something useful about the
recipient gets read — is now the standard shape for a re-route letter.

Related: §149, §160, §162, §163.

### §165a — measuring the silent tail before acting on it

§165 argued for a second-address pass over brokers that have gone quiet. Before
starting one, it is worth knowing how big it is and whether it is ripe. It is not,
and the numbers say so clearly.

**Submitted, no reply recorded, by age since last activity:**

| age | count |
|---|---|
| under 3 days | 215 |
| 3–7 days | 131 |
| 7–14 days | 345 |
| **over 14 days** | **0** |

Nothing is older than a fortnight, because the campaign itself is only that old. And
the statutory response window under the California statute is **45 days**, extendable
by another 45. So at 7–14 days, silence means nothing at all: every one of those 345
is comfortably inside the period in which a company is entitled to say nothing.

**A second-address pass now would be premature and would read as harassment.** The
trigger is roughly 45 days from send — mid-October for the earliest cohort — at which
point silence starts to carry information.

### The cohort that is actually worth targeting first

Not all silence is equally suspicious. §165's failure mode has a specific profile: a
mailbox tied to *a person* rather than a function. A `privacy@` address survives the
person who read it leaving; `firstname@` does not.

So the sharper query is: of the brokers written to and not heard from, how many were
written to at a **person-shaped address**?

**117** — of which **23** already have an `optout_url` on file as a ready second
route.

That is a tractable list rather than a sweep of 345, and it is the right one: these
are the addresses most likely to have quietly stopped being read, and the ones where
a re-route has somewhere obvious to go. `verify_emails.is_role_address` already
draws the distinction, so the cohort can be regenerated at any time.

**Plan of record:** wait for the 45-day mark, then work the 117 person-shaped
addresses first, starting with the 23 that have a form as a fallback. Do not sweep
the whole silent set.

One thing the measurement turned up incidentally, which is why it was worth running:
`minerva` (filed 2024, `justin@minervadata.xyz`) and `minerva_bi` (filed 2025–2026,
`justin@minerva.io`) both appear in the person-shaped cohort, share a first name and
a company name, and their filing years abut exactly — the §163 signature for a third
time. But `minervadata.xyz` has live mail and **no A record at all**, so there is no
site to check the identity against. Where the domain cannot answer, ask the mailbox:
a one-question follow-up went out, and the two registry rows are annotated and
deliberately **not** merged pending a reply. "Minerva" is a common enough name that
the pattern could be coincidence.

Related: §163, §163a, §165.

---

## §166

**An audit of the bounce pipeline, because §165 implied one was overdue.**
*29 Aug 2026*

§165 established that a delivered message is not a received one, and that the only
failure mode with no detector is the abandoned mailbox. That raised an obvious
adjacent question the project had never actually tested: **of the bounces that ARE
detectable, how many were caught?**

A bounce arrives as an ordinary email. If nobody reads it, the tracker still says
`submitted` and the send is recorded as successful — the same silent failure, reached
by a shorter road. So the pipeline was audited from both directions.

### Direction one: from the mailbox

The account holds **201** delivery-status-notification threads. The most recent
**50** were examined in full, and each was resolved to the address the original
letter went to. Of the 42 distinct addresses that were hard failures (as opposed to
transient "Delay" notices):

**42 of 42 were already recorded in `data/dead_addresses.json`.** None had been
missed.

Three brokers showed `submitted` despite a bounce against their address, and all
three resolve correctly on inspection:

| broker | why `submitted` is right |
|---|---|
| `databaseusa` | the request succeeded through a **web portal** on 18 Aug; only a later *supplementary* letter bounced, and the history says so |
| `researchusa` | status came from the **other agent** via the shared ledger on 28 Aug, not from the bounced email |
| `multimedia_lists` | bounced, then **re-routed** to a working address the same evening (§162) |

### Direction two: from the record

The mailbox check covers only the 50 threads read. The complementary test is
complete and free: for every one of the **60** entries in `dead_addresses.json`, is
the broker's state consistent?

  - **29** are no longer any broker's `email_to` — they were replaced with working
    routes, which is the desired outcome.
  - **31** are still set as a broker's `email_to`, and all but three carry either a
    terminal status (`unreachable` / `not_found` / `manual_required`) or
    `email_verified_by: bounced`.

The three exceptions were checked individually. Two are correct — `captcha_blocked`
and a portal handoff, where the stale email field is inert because the real route is
a form. **One was a genuine inconsistency:** `multimedia_lists` had been re-routed to
`sales@` in practice, and the registry's `email_to` still pointed at the dead
`compliance@`. Fixed.

### And the guard that made the exceptions harmless

`queue_batch` loads `dead_addresses.json` and holds any broker whose address is in
it. All three exceptions were confirmed held:

```
sourceit_technologies    dataprivacy@sourceitmarketing.com    in_dead_set=True
multimedia_lists         compliance@multimedialists.com       in_dead_set=True
paramount_direct_marketing  ccpa@paramountdirectmarketing.com in_dead_set=True
```

So a stale `email_to` cannot cause a re-send to a known-dead mailbox. That guard was
added after exactly that happened once, and it is doing its job.

### What this does and does not establish

**Established:** every recorded bounce has been acted on, no broker is sitting in
`submitted` on the strength of a message that bounced, and the dead-address guard
prevents the failure recurring through the queue.

**Not established:** bounce threads 51–201 were not individually examined. The
`dead_addresses` cross-check covers every bounce that was *recorded*; it cannot see a
bounce that was never recorded at all. The only evidence on that rate is the sample
above, which found none in fifty — encouraging, and not proof.

That residual gap is the same shape as §165's: you cannot detect a thing you never
looked at. The difference is that this one is bounded and cheap to close if it ever
matters — the threads are all still in the mailbox.

Related: §160, §162, §163, §165.

---

## §167

**"We hold no names" and "send us your device ID" are the same sentence.**
*OpenX — 29 Aug 2026*

§150 recorded a trade: the durable opt-out required surrendering the identifier that
made the tracking possible. §161 sharpened it: the identifier demanded was itself
defective, by the company's own description. OpenX supplies the limiting case, and
it does so honestly, which is what makes it worth writing down.

Their privacy autoresponder is not a deflection. It answers, unprompted, the exact
question the letter had conceded in advance:

> *"we process only pseudonymous data (such as cookie IDs, mobile advertising IDs,
> and connected television IDs) in connection with our ad exchange and related
> services. **We do not collect directly identifiable information like names, email
> addresses, or phone numbers in these contexts**, and cannot use this kind of
> information to process data subject requests."*

That is a clean architectural statement and it was recorded as a real answer.

And then, in the same message, the intake requirement — **mandatory**:

> *"The device identifier(s) you would like your request to apply to ... We are
> unable to process requests that do not include this information."*

### The trap, stated as plainly as it goes

The company holds no name, no email address, no telephone number. **So there is no
link between this person and their systems.** None. The file is genuinely
pseudonymous.

To exercise the right, the consumer must send a device identifier — from a named
email address, in a named thread, with a date on it.

**The act of asking to be excluded creates the only record connecting the person's
identity to the company that has ever existed.** Not as a side effect, and not
through carelessness: it is the required input. The mechanism cannot function
without manufacturing precisely the association it is being used to sever.

That is worse than §150's trade, where at least something already existed to be
protected. Here, complying with the process is strictly worse than doing nothing —
unless the exclusion is worth more than the linkage it creates, and the consumer has
no way to price either.

### Two further defects, carried over

  - **Not durable.** A mobile advertising ID is resettable, and resetting it is the
    commonest privacy advice given to phone owners — so following that advice
    silently voids the opt-out. On iOS after App Tracking Transparency, a user who
    declined tracking has no identifier at all: the person most likely to want the
    opt-out cannot supply the key it requires.
  - **Partial by construction.** A person has a phone, a laptop, a tablet and a
    television. An identifier-scoped opt-out covers one.

### What was actually done

Everything cooperative was supplied — country and state, and the request type, split
into two because deletion and opt-out are different rights and often mutually
exclusive. Only the device identifier was refused, with the reasoning above stated to
them in terms, and without rancour: *"I am not suggesting the requirement is
unreasonable from where you sit — if the system genuinely holds nothing else, there
is nothing else to match on."*

**The counter-offer is the useful part, and it turns on one qualifier in their own
sentence.** They said they hold no names *"in these contexts."* So:

> Is there **any** product, partnership, identity partner or matching arrangement in
> which a **hashed email address** is accepted, resolved, or joined to a cookie,
> mobile or CTV identifier?

A hash is not directly identifiable either. It sits entirely within a
pseudonymous-only architecture — and unlike a device ID it survives a reset, covers
every device at once, and is provably the requester's. If such a path exists, they
can hash the twelve addresses themselves. If it genuinely does not exist anywhere in
the chain, that is a complete answer and was accepted in advance as one.

**The general rule this gives the project:** where a company demands the identifier
it tracks you by, do not argue about whether the demand is reasonable. Ask instead
whether *any* email-derived key exists anywhere in their stack — and make refusing
the device ID and offering the hash a single move, so the letter is a proposal
rather than a refusal.

### One aside worth keeping

The portal offered as the alternative *"will walk you through the process of
submitting one, including by providing instructions to help you locate your device
identifiers."* The form exists, in part, to extract the identifier. That is not
sinister — it is the only key they have — but a consumer should understand that the
easier route and the more revealing one are the same route.

Vendor recorded: SixFifty (`app.sixfifty.com`), second tenant found, now in
`_FAMILIES.md`.

Related: §150, §161, §161a.

---

## §168

**Three published privacy policies, three different contacts, one of them at a domain that no longer exists.**
*Proxima Platform — 29 Aug 2026*

`queue_batch` offered this broker with three warning flags at once, and every one of
them was misleading:

  - **lapsed filing** — registered for 2024 only, nothing since (§163 says check who
    owns the domain);
  - **domain mismatch** — the registry contact is at `outlook.com`, not the company
    domain (§157 says check identity);
  - **person-shaped address** — a named individual's personal webmail, the profile
    §165 flags as most likely to become an abandoned mailbox.

Three flags is normally the shape of a broker not worth writing to. **The checks
said the opposite.** The site is live and the business is substantial: a data and
analytics agency whose own copy claims *"over 2,000 deterministic data points ...
Transactional – Demographic – Behavioral – Psychographic"* and a *"multi-relational
view of the Individual"*, focused on **pharmaceutical, health-wellness, luxury and
cannabis** markets, operating registration portals including an **HCP portal, a
Patient portal, a Cannabis portal and a Smart TV portal**.

That is worth recording on its own: **the flags are a prompt to look, not a verdict.**
Had the rule been "three flags, skip it", this would have been the most sensitive
holding in the batch, skipped.

### The contact problem

The site publishes several privacy policies, and each names a different address:

| policy | contact | state |
|---|---|---|
| Consumer Privacy Policy | `info@quantummedica.co.uk` | **no MX record at all; site does not resolve** |
| CCPA page | `alexyaybar@ohomail.com` | live (Zoho) |
| Smart TV policy, and the CA register | `alex.de.aybar@outlook.com` | live |

So the policy a consumer would read *first* — the general Consumer Privacy Policy —
points at a domain that is gone. Not a dead mailbox on a live domain (§162), not an
abandoned one that still accepts mail (§165), but a whole domain with no mail
exchanger.

**And note how it was found: by DNS, not by a bounce.** Nothing was sent there. The
project's usual detector is the send itself (§162: "the bounce is the test result"),
but here checking three published addresses before writing cost nothing and
established the answer for free. That is a cheap addition to the routine when a
broker publishes more than one contact — and publishing more than one is itself the
signal, because addresses only diverge when nobody is maintaining them together.

The letter went to both live addresses at once, opening with the defect (§162's
framing) and saying plainly that until it is fixed, the only requests reaching them
are from people persistent enough to try a second address.

### What the sensitive categories required

Three of the four markets are ones where being wrong costs the person rather than the
advertiser, so the substance follows the §1798.121 pattern — limit-use asked
separately from deletion — with the cannabis argument carried over verbatim from New
Frontier Data: an attribute marking a named individual as associated with cannabis
can bear on employment screening, firearm eligibility, licensing, immigration, family
proceedings and federal benefits, **and none of those consequences depends on the
inference being correct.**

Two asks are new and worth reusing:

  - **A separate privacy policy implies a separate collection.** They publish a Smart
    TV policy; that is a reason to ask what the Smart TV portal actually collects,
    how long it is kept, and whether it joins to a name. A company that writes a
    dedicated policy for a data stream is telling you the stream exists.
  - **Psychographic attributes deserve their own paragraph.** Transactional and
    demographic data are at least things a person might recognise. Psychographic
    inferences are claims about personality and disposition that the subject never
    stated, cannot verify and cannot correct — and when the vendor advertises a
    "multi-relational view of the Individual" built from them, that view is precisely
    what the request is about.

Related: §157, §162, §163, §165.

---

## §169

**I was editing a generated file all night, and a merge is what told me.**
*29 Aug 2026*

The other agent pushed a commit titled *"Catch two bounces the registry's own
verified flags had missed."* Pulling it reverted ten registry corrections made
during this session — including the note on `near_north_america` whose entire job was
to stop a full identifier set being sent to the crypto company that now owns
`near.com` (§163).

No conflict. No warning. `git pull --rebase` applied their commit on top of mine and
their older whole-file JSON snapshot simply won.

That was the visible failure. Investigating it produced a worse one.

### The real bug: `data/brokers.json` is generated

```
$ head scripts/build_registry.py
"""Merge the hand-curated broker definitions with the scraped Optery directory
into a single data/brokers.json registry."""
CURATED = ROOT / "data" / "curated_brokers.json"
OUT     = ROOT / "data" / "brokers.json"
```

`curated_brokers.json` is the **source**. `brokers.json` is the **output**. The build
script even prints *"edit data/curated_brokers.json instead"* when it runs.

Every registry edit made this session went into `brokers.json`. Comparing the two
files at my own last commit, before any merge:

| broker | generated `brokers.json` | source `curated_brokers.json` |
|---|---|---|
| `martin_data` | customerservice@usinfosearch.com | ccpa@usinfosearch.com |
| `multimedia_lists` | sales@multimedialists.com | compliance@multimedialists.com |
| `north_american_media` | erinb@namericanmedia.com | angelan@namericanmedia.com |
| `media_resource` | info@mrginc.com | aliciab@mrginc.com |

**Every one of those repairs was going to disappear at the next `build_registry.py`
run regardless of what any other agent did.** The dead addresses were the ones
re-routed hours earlier after they hard-bounced; the source file still pointed at all
of them. And the problem predates tonight — `astoria`, `graph8` and `optimal` carried
hand edits from earlier sessions that had never reached the source either, including
an address verified by the broker's own reply.

The merge did not cause the data loss. **It surfaced a loss that was already
scheduled**, and did it while there was still a git object to recover from.

### What was actually done

Sixteen hand-edited entries were ported from the generated file into the source, the
registry rebuilt, and the values confirmed to survive a rebuild. Three genuine
improvements from the other agent were kept rather than overwritten:
`foundry` (a bounced address replaced with the DPO address from their published
policy), `connect_computer` and `tymax_media` (verification flags corrected to
`bounced`). Their `martin_data` alternative — an accounts-desk address from a
same-domain sibling registration, which they themselves flagged unconfirmed — is
recorded in the note as a fallback rather than adopted, because the address the
company's own privacy policy names is better sourced than a sibling filing.

### The guard, and why it is an error rather than a warning

`dead_addresses.json` survived, because the other agent had no reason to touch it. It
is append-only, hand-maintained, and it records every address observed to bounce
along with its replacement. That is what made recovery take minutes. It is also,
therefore, the right thing to validate against.

`validate.py` now fails when a broker's `email_to` appears in `dead_addresses.json`
**while carrying a live verification flag**:

```
ERROR: north_american_media: email_to 'angelan@namericanmedia.com' is recorded DEAD
in dead_addresses.json (2026-08-29) yet email_verified is true via
'ca_data_broker_registry'. Nobody who knew it was dead would set that, so a
correction has probably been overwritten -- check whether the edit was made in
data/brokers.json (generated) instead of data/curated_brokers.json (source).
Known replacement: erinb@namericanmedia.com
```

The distinction matters. Keeping a dead address in `email_to` is normal and useful —
flagged `verified: false` / `verified_by: bounced`, held by `queue_batch`'s
dead-address list, the row still records what was tried. That is a warning at most,
and there are twenty-nine such rows.

**A dead address with a live verification flag is different: that combination cannot
be produced by anyone who knows the address is dead.** It is a signature of an
overwrite, which is why it fails the gate rather than scrolling past in a list of
1,400 warnings — the failure mode being repaired is silence.

Run against the restored registry it found **two genuine pre-existing regressions**
nobody had noticed: `car_market_solutions` and `logiq`, both still claiming
verification via the California register for addresses recorded dead days ago. Both
corrected.

### Three rules from this

1. **Edit the source, not the output.** Before hand-editing any data file, check
   whether something generates it. `git log --oneline -- <file>` and the header of
   any `build_*.py` will say.
2. **A silent revert needs a loud detector.** Two agents sharing a large JSON blob
   will overwrite each other, and git cannot help — there is nothing for it to flag.
   The defence is a validator that knows what a correct state looks like and fails
   when it sees an impossible one.
3. **Keep at least one append-only, hand-maintained record.** `dead_addresses.json`
   was the fixed point everything else was recovered against. A file that is only
   ever added to is worth more in a collision than any amount of careful merging.

Related: §147 (the shared ledger), §162, §163, §166 — which audited the bounce
pipeline from two directions and did not think to check the verification flag itself.

---

## §170

**Checking the whole lapsed cohort at once, instead of one broker at a time.**
*29 Aug 2026*

§163 established the rule: before writing to a broker whose registry filings have
stopped, check who owns the domain now. It has fired on nearly every batch since —
Near, Nova, Minerva, Ray, Nymblr, ReachData, Reality Media — which is a strong hint
that it should not be a per-batch interruption at all.

ReachData made the point in one line. Its autoresponder said *"ReachData.com has
ceased operations and is no longer active"* — confirming the diagnosis the domain
check had already produced, and confirming that the cohort is real rather than
incidental.

So the cohort was measured and then cleared in a single pass.

### The measurement

| | count |
|---|---|
| pending brokers with an email route | 215 |
| **of those, lapsed** (no 2025 or 2026 filing) | **32** |
| of those, no registry years recorded at all | 70 |

Thirty-two is small enough to check exhaustively and large enough that meeting them
one at a time would keep interrupting the queue for the next month.

### The result

A parallel scan fetched each domain, compared the final host against the registered
one, looked for the registrant's corporate name in the page text, and checked MX.
Four outcomes, and each needs different handling:

**Live and matching — 12.** Send normally. No further thought required, and that is
the point: the check earns its cost by clearing the majority, not by catching the
minority.

**Redirects to a successor — 10.** `towerdata` → AtData, `lucid` → Cint, `anexinet`
→ Verinext, `compact_information_systems` → Deepsync, `v12_privacy` → Porch Group
Media, `precisely_software_placeiq` → Precisely, `valassis_communications` → RRD,
`bliss_point_media` → Tinuiti, `appscience` → appscience.ai, `windfall_data` →
windfall.com.

Seven of those carry the registrant's name on the successor site, which settles it.
**Three do not** — TowerData, Lucid and Anexinet — and those are annotated *ask,
don't assume*, because a redirect proves where a domain points and not who owns the
file.

**Site dead, mail live — 7.** `asl_marketing`, `homedata`, `lusha_systems`,
`skyhook_holding`, `sterling_data`, `ubermedia`, `yobi_ventures`. The nymblr shape: a
maintained mail tenant with no website. Safe to email, and email is the only channel
— which the letter should say, so it is not mistaken for skipping a form.

**Do not send — 2.**

  - `sma_communications`: **smacomm.com is parked for sale on HugeDomains** and has
    no MX at all. The company is gone and its domain is merchandise. Marked
    unreachable. This is §157's harm arriving through a lapsed registration rather
    than a compressed name guess — and it is the case the whole rule exists for.
  - `zipstorm`: the domain now resolves to `app.seekout.io`, with live MX. That is
    either an acquisition or a domain sale, and **the two need opposite handling** —
    acquisition means writing to SeekOut about ZipStorm-origin data; a domain sale
    means writing to SeekOut would be a letter to a stranger. The landing page is a
    JS app shell with no footer to read, so it is flagged *resolve before sending*.

### The lesson, which is about when to run a check rather than what it finds

A safety check that fires on most batches is not really a per-batch check. It is a
property of a **cohort**, and cohorts should be swept.

Running it per-broker cost a few minutes each time, interrupted the queue, and meant
the same reasoning was reconstructed from scratch on every encounter. Running it over
all 32 took one pass, produced routing for ten successions that would otherwise have
been discovered one at a time over weeks, and — more valuable — **cleared twelve
brokers to be sent without any further checking at all.**

The corresponding cohort still unexamined is the 70 pending entries with no registry
years recorded, which are Optery-derived and of unknown provenance. That is the next
sweep, and it is noted here rather than started, because it needs a different test:
those rows have no filing history to lapse, so the question is not "did this company
stop filing" but "was this ever a real route."

Related: §157, §163, §163a, §165a.

## §171 — the record that is not stored but computed

Every letter in this project up to now has assumed the same physical thing on the
other end: a row, in a file, that can be found and removed. "Delete my record"
presupposes a record sitting still.

Revenue Roll Inc., now trading as Tie, sells something else. Its own navigation
lists the products in sequence, and the sequence is the whole story:

    Website Visitor Identification  ->  Customer Identity Resolution
    under the heading:                  Grow Email Lists
    supported by:                       Primary Inbox Placement
                                        Protect Email Deliverability

Read forward: a person browses a merchant's store without signing in or giving an
address. The service resolves that anonymous session to a named individual with a
deliverable email. The merchant's list grows by one. Then the deliverability
products work to ensure the message that person never asked for lands in the
primary inbox rather than the spam folder.

The privacy consequence is structural, not rhetorical. **If the identification is
computed on demand from a graph, deleting the output row accomplishes nothing** --
the same match is recomputed the next time I visit any customer of theirs. The
deletion is real and it is also empty. It removes yesterday's answer while leaving
intact everything needed to produce it again tomorrow.

So the letter asks for the suppression as the substantive request and the deletion
as the lesser one, and asks the mechanism question directly: pixel, hashed-email
match, IP/device graph, cookie sync, or a licensed supplier's graph? That answer
determines whether anything they do for me survives the week.

And it asks them to say so if the honest answer is no. Verbatim: *"I would rather
record an honest 'we can delete but we cannot prevent recreation' than a
confirmation that means less than it appears to."*

**The general test, for the rest of the queue:** before accepting a deletion
confirmation, ask whether the company *stores* the fact about me or *derives* it.
A derived fact has no row to delete, and a confirmation about it is true and
worthless at the same time. This is §138 corroboration pointed at a new target:
not "what could only this request have produced" but "what could survive this
request being honoured."

Also noted for the record: their published timeline is 60 days extendable by 30.
The 90-day outer bound is right; the 60-day first step is longer than the 45 the
California statute allows. Flagged to them as a drafting point, not a complaint --
a published 60 sets their own team a deadline the law does not give them.

## §172 — the consent-first broker, and the button a non-member cannot press

Reklaim is the most sympathetic company on the register I have written to. The
pitch is *take back control of your data and earn rewards for sharing it on your
terms* -- a model that starts from the person rather than from the file, and one
that deserves to be said out loud in a document that is otherwise a catalogue of
evasions.

It is also on the California data broker register. A company registers there
because it sells personal information about consumers **with whom it has no direct
relationship**. Those two facts sit at right angles to each other, and the gap
between them is the entire letter:

> I have never installed the app, never registered, never answered a survey, never
> accepted terms, never been paid, and never consented to anything. So: do you hold
> any data about me? And if you do, since it cannot have come from my consent,
> where did it come from?

That is a question a consent-based business is uniquely obliged to be able to
answer and uniquely awkward to answer. It is not a gotcha. A consent-first company
can perfectly well have *acquired* a file that was never consent-based -- which is
why the letter asks that as its own numbered question rather than leaving it as an
implication.

**The reusable finding is the removal path.** The footer offers "Do Not Sell" and
"Delete Account". Both render only under JavaScript, so neither could be read; but
the second name alone gives it away. *The deletion route is account-shaped, and a
non-member has no account to delete.*

This is not malice, and the note to them says so. A company built around members
naturally builds a members' privacy flow. But the register listing says the data
reaches past the membership, and so **the people most in need of the button are
precisely the ones who cannot press it -- they have nothing to log in with.**

That is a new class, and it is going to recur: any company whose consumer-facing
product is an account will tend to build only the logged-in removal path, while
its brokered file covers people who never had one. Watch for a privacy page whose
only verbs are *delete your account*, *manage your preferences*, *log in to*.

The standing refusal applies here with extra force, and the letter states it:
**I will not create an account in order to be deleted from a file I never joined.**
That trades a new relationship for the removal of an old one, and it is the wrong
direction.

## §173 — provenance predicts freshness, and it predicts it backwards

§170 swept the brokers whose California registry filings had lapsed. This tick swept
the other cohort: 399 pending rows with **no registry years at all**, 72 of which
carry an email route. These did not come from the register. They came from Optery's
broker directory — a commercial removal service's working list.

I expected a graveyard. The §170 cohort was full of dead domains and abandoned
mailboxes, and these rows had never been attested to by anyone under penalty of
perjury. The test was framed as *"was this ever a real route"* rather than *"did this
company stop filing."*

**All 72 have live MX. Not one dead route.**

Every failure in the output was a bot-block, not a death: 403 from Cloudflare on
b2bhint, fullcontact, getprospect, names_and_facts, salesintel, thryv, findlaw and
getemail_io; 405/406 from equilar, prezi, buyersroad and traded_media. One genuinely
dead site (opendatausa, `certlaw.com`, connection refused) and two clean rebrands
(edgein -> mentibus.xyz, everyday_health -> everydayhealthgroup.com). Nothing else.

Compare: `data/dead_addresses.json` now holds 61+ entries, and the overwhelming
majority came from register rows.

The reason is structural, and once seen it is obvious:

  - **A register filing is a one-time attestation.** A company files a privacy
    contact, and nothing ever forces it to look at that field again. The address
    rots in place, undisturbed, for years. Nobody is downstream of it.
  - **A removal service's directory is a working tool.** When an address dies, the
    service's own requests bounce, and the breakage is visible to the people who
    maintain it. It gets fixed because it has to be.

So the more official source produces the less reliable address. **The attestation
made under legal compulsion decays; the list maintained for commercial use does not.**

And the inversion runs the other way too, which is the part worth holding onto:

  - The register row is **weak evidence of a live route** and **strong evidence the
    company is a broker** — somebody signed a filing saying so.
  - The Optery row is **strong evidence of a live route** and **weak evidence the
    company is a broker** — it is a third party's research, and nobody attested to
    anything.

Two kinds of confidence, inversely correlated, and I had been treating them as one.
That is why this cohort contains Salesforce, OneTrust, Transcend, Prezi, Scribd,
Subsplash and MapQuest alongside genuine people-search sites — and why OneTrust and
Transcend appear here as targets while also appearing in `_FAMILIES.md` as the
compliance vendors whose webforms other brokers hand me. A deletion demand sent to
the company that operates other companies' deletion webforms is a category error,
and only the provenance distinction catches it before the letter goes out.

**Practical rule going forward:** trust a register row for *what the company is* and
re-verify its address; trust a directory row for *the address* and re-verify what
the company is. Never carry confidence across the gap.

## §174 — the same two words, pointing in opposite legal directions

Nineteen rows in the registry mention background checks or consumer reporting. They
do not belong to one category. They belong to two, and the two are legal opposites.

**The disclaimers.** Almost all of them — advancedbackgroundchecks,
smartbackgroundchecks, fastbackgroundcheck, easybackgroundchecks, background_alert,
top4backgroundchecks and the rest — are people-search sites wearing the words as
marketing. Every one carries the standard notice: *not a consumer reporting agency,
do not use for FCRA purposes.* That sentence reads like a company distancing itself
from responsibility. It is doing the opposite of that for me: **by disclaiming FCRA
status, they keep themselves inside the CCPA, and my deletion right survives.** The
standard letter is correct for them.

**The credential.** HireRight is the other kind. Its notice says, without hedging:

> "We are a background screening company (a 'consumer reporting agency') that the
> federal Fair Credit Reporting Act governs... We are a consumer reporting agency
> governed by the FCRA, so this exemption applies."

That is honest, accurate, and it removes the deletion right. CCPA §1798.145 exempts
information collected, used and disclosed under the FCRA. Sending my standard
deletion demand there asks for a right that does not exist and misses the rights
that do.

**So the label inverts the instrument.** The claim that sounds like evasion
("we are not a CRA") is what preserves the deletion right. The claim that sounds
authoritative and compliant ("FCRA-governed screening") is what extinguishes it.
Reading the phrase "background check" on a homepage tells you nothing; only the
company's own statement about its FCRA status does.

The right letter to a real CRA, and what I sent:

  1. **§609(a)(1)** — all information in the file.
  2. **§609(a)(2)** — the sources of it.
  3. **§609(a)(3)** — *the identification of each person who procured a consumer
     report on me*: two years back for employment purposes, one year for any other.

Point 3 deserves its own line in this file. **It is the recipients question, and the
FCRA simply owes the answer.** I have asked well over a hundred companies who
received a copy of my data. The answer is nearly always a refusal, sometimes polite,
sometimes a flat "we do not disclose client relationships." Here a consumer can be
told, by statute, whether or not they ever applied for anything. If this comes back
answered, it will be the first genuine recipient disclosure the project has obtained.

Part two of the letter works a narrower point: **the FCRA exemption is
activity-scoped, not entity-scoped.** It exempts information to the *extent* it is
FCRA-regulated. A CRA is not exempt from the CCPA for everything it does — marketing
data, web and advertising identifiers, prospect records and analytics all sit
outside. So the letter asks what is held outside the regulated activity and makes a
full delete/opt-out/suppress request as to that, while inviting the plain answer
"everything we hold about you is FCRA-regulated" as a good one.

**And one honest limit, recorded rather than argued.** §610(a)(1) conditions
disclosure on proper identification, and that protection exists for my benefit — a
file released to an impostor is a real harm. This is the one place in the whole
project where the standing refusal to email an SSN or a government ID may genuinely
block a right rather than merely inconvenience a form. The letter says so directly,
offers sixteen addresses across four states and thirty years as the stronger
identification it actually is, and asks what alternative channel exists — secure
upload, postal, knowledge-based — rather than treating the requirement as bad faith.
If there is no route that works without emailing one of those two items, that gets
recorded as a limit of the process, not as a refusal by them.

## §175 — three replies in one hour, and each broke a rule I had just written

Sent three letters, and the responses arrived fast enough to test yesterday's
generalisations against the same day's evidence. All three came back wrong-footed.

**(a) The autoresponder that is not a deflection.** §161a named the class *"the
deflection that reads as a result"* — the auto-reply that absorbs a request and
looks like an answer. HireRight's is the counter-example, and it deserves recording
because I would otherwise have filed it under the same heading and been wrong:

> "If you are an individual contacting us about our privacy policy, you have sent
> your email to the right place! We will get back to you."

It then routes by need — disputes here, disclosures there, expungements to
`consumers@`, documents to `documentation@` — and separates individuals from
customers from prospects. It confirms receipt, promises a human, and adds routes.
That is an autoresponder doing its job.

**So the §161a test needs sharpening.** The tell is not *"an automated reply came
back."* It is *does the automation stand in place of an answer, or in front of one?*
ReachData's said the company had ceased operations and fired verbatim again against
a follow-up containing no identifiers — a wall. HireRight's says a person will
follow up and tells me where else to look — a doorway. Same mechanism, opposite
function.

**(b) The newer published address is the dead one.** §173 had just concluded that
directory addresses stay alive and register filings rot. Reklaim inverts it inside a
single company:

  - `privacy@reklaimyours.com` — the **older** California register filing —
    delivered and autoresponded.
  - `privacy@reklaimyou.com` — published on their **current** privacy policy at the
    domain they actually use now — hard-bounced, `550 5.1.1 ... does not exist`.

The company moved from reklaimyours.com to reklaimyou.com, published a contact at
the new domain, and never created the mailbox. The stale filing works; the current
policy does not. §162 recorded "the privacy address on their own live policy does
not exist" once before; this is the second, and the pattern is now worth expecting
rather than noting. **Recency is not freshness.** When two addresses exist, try both
— the wrong guess here would have been the confident one.

**(c) The mailbox that lives while the person does not.** The Alesco/Response
Solutions contact answered immediately:

> "Michael Sklorenko is no longer with the company. Please contact Steve Bell at
> steve@alescodata.com for assistance."

This is the 117-address person-shaped cohort caught in the act, and it is worth
being precise about what happened, because it is neither of the two failure modes I
had names for. **It did not bounce** — the mailbox exists and answers. **It is not
an unread mailbox (§165)** — someone configured a forward-on. The address works
perfectly and the person behind it is gone.

That is the failure the register cannot see. A personal-name privacy contact stops
working the day its owner resigns, and nothing in the filing process notices, ever.
A role address — `privacy@`, `compliance@`, `optout@` — survives staff changes by
construction. The covering note to the successor says exactly that, because it is
free advice worth more to them than my request is.

Filed under kind `departed_employee` rather than any existing kind: mailbox live,
recipient gone, successor named.

**(d) And my own guard caught it, for a reason I did not design it for.** The
validate rule written yesterday — *dead address + live verification flag = probable
overwrite* — fired on `response_solutions` within the hour. It was a true positive
and my stated rationale was wrong: nothing had been overwritten. The address had
simply been alive when verified and died since.

The signature is identical either way, which is the useful part. I have widened the
message rather than narrowing the rule, because the check does not need to
distinguish an overwrite from a fresh death to be worth acting on: **in both cases
the registry is pointing at a route that no longer works, and that is the thing that
needs fixing.** A check that catches a second failure mode you did not anticipate is
a better check than you wrote, not a false alarm.

## §176 — the identifier a rebrand cannot afford to change

A white-label people-search operator can vary almost everything per brand: the
domain, the logo, the company name in the footer, the support phone number, the
support mailbox. Each of those is cheap. What it does not usually vary is the paid
third-party account behind the page — the LiveChat seat, the analytics property, the
tag-manager container. Those cost money and effort per brand and buy nothing, so one
gets reused across the estate.

That reuse is sitting in the page source of every front end, and it is the cheapest
family-detection method I have found.

    window.__lc.license = N     LiveChat account -- strongest, it is a paid seat
    UA-… / G-…                  Analytics property -- strong
    GTM-…                       Tag Manager container -- good, with the caveat below

Scanned all 1371 registry domains; 682 returned a usable fingerprint.

**The find.** `courtrec.com` and `publicrecords.info` came in as two ordinary pending
rows, presenting as separate services with separate support numbers. Both carry
`__lc.license = 7139371` — and so do `publicrecords.us`, `propertyrecord.com` and
`propertyrecs.com`. Identical page structure, identical FAQ word for word, identical
Daniel's Law paragraph. **Three of the five had already been written to separately,
under three unrelated-looking addresses** (`support@publicrecords.us`,
`andy@Propertyrecord.com`, `privacy@propertyrecs.com`), with no indication anywhere
that they were the same operation.

So the letter changed shape. Instead of two more per-brand requests it asks the
operator to apply the removal at the level where the data actually lives, names all
five sites, and asks them to name any sibling I missed — on the reasoning that *a
person who removes themselves from four of five sites has not removed themselves
from anything.*

**The control.** The ten-site California licensing family — alarmscalifornia.org,
californianursing.org, dentistscalifornia.org and seven more — came back sharing one
analytics property. That family was already known, and every row already routed to
`contact@licensedata.org`. The method reproduced, exactly, a family established by
other means. A technique that only ever finds new things is a technique you cannot
calibrate; this one agreeing with a known answer is what makes the new answer
credible.

**The caveat, which is real.** A shared identifier proves a shared *operator*, which
is usually but not always a shared *owner*. `UA-7117339-4` linked smacomm.com,
bigbendtransit.com, fandominc.com, thepublicindex.com, torrelabs.com and
wellnesscom.com. A transit authority, a wellness directory and a public-records site
have no plausible common owner — that is one web agency reusing its own analytics
property across client sites. **Treat a cluster as a lead to verify, never as a
finding.** Corroborate with page structure, shared copy, or a common contact address
before writing to anyone as a family. The LiveChat cluster earned its letter because
the FAQ text matched word for word; the agency cluster gets nothing.

**A second, unplanned yield: duplicate registry rows.** The same scan exposed a dozen
pairs that are one company under two ids — propertychecker/propertychecker_com,
salesgear/salesgear_io, windfall/windfall_data, versium/versium_analytics,
spectrum_data/spectrum_mailing_lists, seamless/seamless_ai, retention_com/…_rb2b and
others. These are not families; they are dedup candidates, and each one is a letter I
would otherwise send twice to the same company. Listed in `_FAMILIES.md`.

Saved as `scripts/fingerprint_scan.py`, read-only, with the caveat in its docstring.

**Why this belongs in a file about silent failures.** The per-brand request is the
archetypal silent failure. It succeeds — the brand really does remove you — and it
accomplishes nothing, because the record lives one layer down and four other front
ends still serve it. Nothing bounces, nothing refuses, and the confirmation is
honest. §138 asks what only this request could have produced; here the better
question is *what layer did this request reach*, and the answer had been "the wrong
one" five times over without a single sign of trouble.

## §177 — fifty-six letters queued to mailboxes that already had the request

The §176 fingerprint scan turned up a dozen duplicate registry rows as a side
effect. Checking whether the registry already knew about duplicates in general
produced a much larger number than the scan did.

**83 rows carry a `duplicate_of` link. 56 of them were still sitting at `pending`
while their canonical was already settled.** About a tenth of the entire pending
queue. Every one was a letter waiting to be sent to a company that had already
received one.

The registry knew. The status tracker did not. Nothing connected them, so the
information sat in one file being contradicted by another, and neither file was
wrong on its own terms.

**The split that matters.** `duplicate_of` does not mean one thing, and treating all
56 the same way would have been the second mistake:

  - **25 rows carry the identical `email_to` as their canonical.** One letter
    physically reached that mailbox. `alliant_cooperative_data_solutions` and
    `alliant` both point at `compliance@alliantdata.com`; `truth_now` and
    `checksecrets` both at `support@checksecrets.com`. Sending again puts a second
    copy of the same request in front of the same person. These are now marked
    covered, with a note recording *why* rather than just *that*.

  - **31 rows point somewhere different**, and those were deliberately left pending.
    `towerdata` → `atdata` is settled at `privacy_support@atdata.com`, but the
    `towerdata` row holds `privacy@towerdata.com`. `lucid` → `cint` the same way,
    and `v12_privacy`, `precisely_software_placeiq`, `unacast`, `anexinet`. **An
    acquired or renamed entity often keeps a legacy file the successor's privacy
    desk never sees, and the old address is the only route to it.** Closing those as
    duplicates would quietly discard the more valuable target of the pair. They are
    stamped as second addresses for a contacted company, to be written to on their
    own merits.

**On what status a covered row should get.** Not `confirmed` — no confirmation was
received for that row, and claiming one would corrupt the only number in the project
that means anything. `submitted` is honest: a letter really did go to that address,
naming me, and whether the company files it under one brand or the other is internal
to them. Where the canonical was `manual_required` or `captcha_blocked`, the
duplicate inherits that instead, because the same obstacle sits at the same address.

Where the canonical was `not_found` — the stirista pair — I inherited **nothing** and
left the row pending. §161a is the reason: `not_found` is terminal, it settles a
broker forever, and propagating a terminal nil result to a row that never received
one is exactly the kind of tidy bookkeeping that ends an enquiry by accident.

**The guard.** Added to `validate.py`: a pending row whose `duplicate_of` is already
submitted or confirmed *at the identical address* now raises a warning. Verified by
simulation — flipped `seamless` back to pending and watched it fire, then restored
the file. The check deliberately says nothing when the two addresses differ, because
that case is not a duplicate at all.

**Why this is a silent failure and not just untidiness.** Nothing here would ever
have surfaced as an error. The duplicate letters would have sent successfully, been
received, and probably been answered — politely, by a privacy team wondering why
this person was asking twice. The cost is not a bounce; it is credibility, the send
cap spent twice on one company, and a pending count inflated by ten percent that
made the remaining work look larger and less finished than it was.

The recurring shape, now three sections running: **the failure is not that a request
fails, it is that a request lands somewhere adjacent to where it needed to land.**
§171 the record recomputed after deletion, §176 the sibling site still serving it,
§177 the second letter to a mailbox that already had the first.

## §178 — "send us the link to your profile"

Two people-search sites replied within forty seconds of each other, from different
domains, with the same message word for word:

> "To ensure we accurately locate your specific record and avoid inadvertently
> removing another individual's information, we need a few more details... Profile
> Page URL(s): The exact link(s) to the page(s) you wish to have removed."

Two things worth separating here, because they pull in opposite directions.

**The stated reason is genuinely good.** Avoiding the removal of a stranger's record
is the concern I raise in my own letters — the requester's name is a common one, and a
match on name-plus-street will eventually take down the wrong person. A company that
says this is being careful, and the reply says so before it says anything else.

**But the specific item asked for inverts the positions.** To produce a profile URL I
have to search their site for myself: type my own name, address and date of birth
into a people-search engine, open the result, and copy the link. That means

  - submitting my identifiers to the very index I am asking to be removed from,
  - generating a query log tied to me on their infrastructure, and
  - in most cases hitting a paywall or an account prompt before the page I would be
    citing is even visible.

**They have a search engine over their own database and I do not.** Asking the
person who wants out to first go in and find themselves is asking for the one thing
the request exists to make unnecessary. The reply declines that single item, supplies
everything else in more detail than a search needs, and asks them to say plainly if
the process genuinely cannot proceed without it — so it gets recorded as an answer
rather than left as a stall.

Note what is *not* being claimed. This is not accused of being a deliberate
obstruction, and it probably is not one. It is a support template written for the
common case, where the requester found their listing on Google and is annoyed about
it. It fails for the requester who has not looked and does not intend to.

**A second finding, free.** Two identical templates from `searchpeoplefree.net` and
`usphonelookup.com` corroborate a shared platform independently of the §176
fingerprint method. **A support template is a fingerprint too** — cheaper to check
than page source, and it arrives unprompted. Where §176 reads what the operator
deploys, this reads what the operator writes; two brands that answer in the same
words are one desk. So `usphonelookup` was asked directly whether one team can action
both, and if not, to name the sites they can and cannot reach.

**And the phone-specific caution, which belongs on every phone-lookup letter from
here on.** Prior numbers get reassigned. Somebody else answers them now. So the
request must be *detach my identity from the number*, never *suppress the number* —
blacklisting a reassigned number takes a stranger's listing down along with mine, and
reversing that later is far harder than getting it right the first time. The same
logic applies to prior addresses, and it is the exclude-only principle pointed at the
requester's own risk of causing collateral damage rather than at the broker's
convenience.

## §179 — the gate that printed FAILED and committed anyway

Immediately after writing §178 the redaction gate reported:

    1 personal-data occurrence(s) in files git would publish
    GATE FAILED

and the commit and push ran regardless. The requester's full name reached a public
repository, in a §178 aside about common names, and I found out by reading the output
of a step that had already been overtaken.

**The bug was in the gate, not in the writeup.** For weeks every commit had been
guarded by an inlined version of this:

    R=$(python3 scripts/redact.py 2>&1|grep 'personal-data occurrence')
    V=$(python3 scripts/validate.py 2>&1|grep 'curated brokers')
    case "$R $V" in "0 personal-data"*"| 0 errors"*) echo "GATE PASSED";;
                    *) echo "GATE FAILED";; esac
    git add -A && git commit -q -F - <<'EOF' ... EOF
    git push -q origin main

The `case` statement's failure branch is `echo`. It prints a verdict and falls
through. **There was never a `&&` between the gate and the commit** — the two were
sequential statements, and `git commit` ran on its own terms whatever the check said.

It passed as a guard for weeks purely because it had not yet said FAILED at a moment
when the next line was a push. Every one of those green "GATE PASSED" lines in the
history was true and meaningless: the gate was reporting, not gating.

**The general shape, which is the reason this is in this file.** A check whose
failure branch is a print statement is not a check. It produces exactly the
observable behaviour of a working guard for as long as nothing fails, which is
exactly as long as you cannot tell the difference. This is the §138 corroboration
test turned on my own tooling: *what could only a working gate have produced?* Not a
PASSED line — a failing build produces those too, right up until it doesn't.

Fixed as `scripts/gate.sh`, which `exit 1`s. Proved both directions rather than
assuming: appended the name to the file and confirmed exit 1, reverted and confirmed
exit 0. Call sites become `scripts/gate.sh && git commit ... && git push`, so the
shell enforces the ordering rather than my remembering to read the output.

**On the leak itself.** The name is now redacted at HEAD, and the sentence lost
nothing — *"the requester's name is a common one"* carries the argument exactly as
well, which is what `redact.py`'s own error text tells you to do: replace the value,
do not trim the sentence. The value is the only part that cannot be unpublished.

It sits in one commit's diff in a public history. `git log -S` shows the name in six
commits, five of which predate this and are covered by the standing decision to leave
historical occurrences alone. **Rewriting published history is not mine to decide, so
it is flagged for the user rather than done.** Fixing forward and disclosing is the
proportionate action; a force-push to a public repository on my own initiative is not.

## §180 — the mail tenant as evidence of a maintained file

Working the §177 second-address rows produced a test I had not articulated. When a
company is acquired and its domain redirects to the successor, the question is
whether anyone still stands behind the old name. **The mail configuration answers
it, and the answer is graded.**

Three of today's targets, in ascending order of how strongly they argue for writing:

  - **`aslmarketing.com`** — redirects to `deepsync.com/asl-marketing`, plain Google
    MX. Someone kept the mailbox. Weakest of the three, but not nothing: a truly
    abandoned domain loses its MX along with everything else.

  - **`v12data.com`** — Microsoft 365 tenant, and the address is `v12privacy@`.
    Stronger, and for a different reason: **the address is purpose-built.** Nobody
    provisions a mailbox named for privacy requests about a specific brand unless
    they intend to receive privacy requests about that brand. The name is the intent.

  - **`towerdata.com`** — Proofpoint. That is a paid enterprise mail-security
    gateway, licensed per domain. **Enterprise mail filtering does not survive a
    rebrand by accident.** Somebody renews it, which means somebody expects mail
    worth filtering, which means somebody reads what gets through.

So the argument to open a legacy letter with is not "your site redirects, do you
still exist" — it is the specific observation about their own infrastructure. It is
verifiable, it is not accusatory, and it forestalls the obvious brush-off that the
request belongs with the acquirer.

**The corresponding letters differ by what the company's business made of me.** This
is the part worth generalising, because the identifier list is identical every time
and the letter should not be:

  - TowerData sold **email intelligence** — resolving an address to a person and
    appending attributes. So the twelve email addresses stop being one search key
    among several and become *the* key, and the letter is built around them. It also
    asks them to search **MD5, SHA-1 and SHA-256** of each, lowercased and trimmed:
    an enrichment file is frequently keyed to a digest, and **a plaintext-only search
    reports "no match" while the record sits there under its hash.** That is a silent
    failure with a one-line fix, and the fix has to come from me because they will
    not think to do it. As with the MAID refusal, the hashes are deliberately not
    computed on my side — they should not have to trust my arithmetic.

  - V12 sold a **consumer file organised around life events**, above all moving
    house, because a person who has just moved buys everything again at once. The
    sixteen prior addresses are therefore not background — they are the product. So
    that letter asks for a new-mover record *per move*, historic ones included, and
    the source of each.

  - The V12 letter also carries a question I had not asked anyone before, and it
    generalises to every mover-file and every people-search site: **is the
    suppression keyed to me, or to my current address?** A suppression attached to an
    address is undone by the next move — which is exactly the event the file exists to
    capture. It would be suppressed at the address I left and freshly published at
    the one I arrived at, and the confirmation would still have been honest.

Same doctrine as §171 and §176: the request lands somewhere adjacent to where it
needed to land, and nothing about the reply reveals it.

## §181 — the privacy function with nobody behind it

MediaMath's registered privacy address was recorded `failed` back on 19 August, with
a note I did not appreciate the significance of at the time. Working the §177
second-address rows brought it back, and it is the most complete example of a silent
failure the project has found.

`privacy@mediamath.com` is not a mailbox. It is a **distribution list that fans out
to four named individuals**, and delivery failed to **all four**, each with the same
error: the recipient's mailbox is full and cannot accept messages.

Read the sequence carefully, because every step of it looks fine:

  1. The domain resolves. The MX record is valid.
  2. The receiving server **accepts** the message. SMTP returns success.
  3. *Then* it fans out, and fails to every member of the list, because four separate
     people have each stopped emptying an inbox.

**From the sender's side, step 2 is what a delivered message looks like.** The
failure arrives afterwards, as a separate report, and only if you read it does the
truth appear. A requester who fires and forgets — which is what most people
reasonably do — records a successful submission and waits forever.

And the thing being described is not a dead company or a stale address. It is a
**privacy function that is still formally in place**: still constituted, still
staffed on paper by four named people, still published on a public register as the
route by which consumers exercise their statutory rights — and with nobody behind it
at all. Not one person left who empties the inbox.

**Why the four-way over-quota pattern is diagnostic.** A single full mailbox is an
individual on holiday. Four, simultaneously, on one alias, is an organisation that
has stopped existing in the relevant sense. Every person on the rota has left or
disengaged, and nobody reassigned the list — because reassigning it was somebody's
job and that somebody is one of the four.

**The response is to escalate to whoever is still solvent.** MediaMath's assets went
to Infillion, so the letter puts three questions there:

  - Did the acquisition include consumer data — identifier graphs, segment
    memberships, cookie and device mappings, log-level bid data, audience files?
  - If not, **where did it go?** Data does not evaporate in an insolvency. It is
    sold, transferred, retained by a trustee, or left on infrastructure somebody is
    still paying for. Naming the holder is enough.
  - **Who is answering requests sent to MediaMath?** On the evidence, nobody, and the
    register still directs people there.

Framed without blame, deliberately. A company in insolvency has larger problems than
a distribution list, and four people who moved on to other jobs are not at fault for
a mailbox nobody reassigned. The consequence is what matters: **a consumer following
the official published route exactly gets no answer and no visible error.**

**The general rule this adds to the bounce taxonomy.** `dead_addresses.json` has
kinds for bounced domains, abandoned mailboxes, restricted groups, departed
employees. This is a new one — *the alias that accepts and then fails to everyone* —
and it is the most deceptive of the set, because the two most common ways of checking
an address both pass it: the domain resolves, and the server accepts. Only the
asynchronous delivery report tells you, and only if someone reads it.

Which is the same lesson as §179, arriving from the other direction. There, my gate
printed FAILED and committed anyway. Here, a mail server prints OK and delivers to
nobody. **In both cases the observable signal was decoupled from the outcome it was
supposed to represent, and in both cases the only way to catch it was to look past
the signal at the thing itself.**

## §182 — the privacy address that works for staff and rejects every consumer

§181 sent me back through `dead_addresses.json` looking for other accept-then-fail
aliases. I found something else instead, and it is more common than the MediaMath
case by a factor of six.

**Six of the sixty-five dead addresses are restricted Google Workspace groups.**

    privacy@rampedup.io          privacy@venpath.net
    security@audiencepoint.com   privacy@modigie.com
    privacy@graph8.com           privacy@date-detective.app

The rejection text varies slightly but says one thing: *"the group you tried to
contact (privacy) may not exist, or you may not have permission to post messages to
the group"*, or *"The group privacy isn't set up to receive messages from [the
requester]."*

**These are not dead addresses. They are working addresses with the wrong permission
setting.** A Google Group defaults to accepting mail from members of the
organisation. Someone creates `privacy@` so the compliance team has a shared inbox,
tests it by emailing from their work account, sees it arrive, and ships it. It works
perfectly — for everyone inside the company. Every message from outside is rejected
at the door.

For a `privacy@` address, "everyone outside the company" is the entire population it
exists to serve.

**The graph8 case proves the company genuinely does not know.** Their own support
desk gave me that address — *"our privacy team handles these"* — on the same day the
group rejected my mail. Two functions of one company, one publishing an address and
the other refusing it, neither aware of the other. Nobody is being evasive. The
configuration is simply invisible from the inside, because from the inside it works.

**Why this is the most self-concealing failure in the file.** Compare the taxonomy:

  - `no_such_mailbox` (44 entries) — bounces, visibly. Everyone learns.
  - `dead_domain` (8) — the domain is gone. Obvious.
  - `accepts_then_fails` (1, §181) — deceptive, but a delivery report does eventually
    arrive if you read it.
  - **`restricted_group` (6) — the sender gets a rejection and the company gets
    nothing.** The consumer sees a failure they will likely read as "this broker
    won't talk to me." The broker sees a privacy address that has worked flawlessly
    in every test they have ever run. Neither party has any reason to suspect a
    misconfiguration, and both are behaving reasonably.

So the response for this kind is different from all the others, and is now recorded
as such: **tell the company.** For a bounced mailbox the company probably knows and
does not care. For a restricted group they almost certainly do not know, and one
sentence from me fixes a channel for every consumer who writes after me. That is the
rare case where reporting the defect is worth more than my own request.

### The file now says what to do, not just what failed

Restructuring `dead_addresses.json` was the other half of this. **56 of the 65
entries were bare strings** — usually the SMTP code and a date, which is good
evidence and no guidance. All 65 now carry a `kind` and a `response`, backfilled
from the free-text evidence, with **every original string preserved verbatim**;
nothing was rewritten, only classified.

    44  no_such_mailbox        8  dead_domain         6  restricted_group
     2  departed_employee      1  accepts_then_fails  1  null_mx
     1  rejected_ambiguous     1  abandoned_mailbox   1  dead_domain_mailbox

Two of those are singletons worth naming anyway:

  - **`null_mx`** (`privacy@crawlbee.com`) — the domain publishes an RFC 7505 null MX,
    an explicit declaration that it accepts *no mail at all*. That is configuration,
    not decay. Somebody chose it. No retry, no alternate spelling, no investigation
    will ever produce a delivery — and a registered broker whose domain refuses all
    email has closed the cheapest consumer channel by design.
  - **`rejected_ambiguous`** (`support@structure.ac`) — the server refused outright
    and it is genuinely unclear whether the mailbox is dead or the server is filtering
    unfamiliar senders. Deliberately left unsettled. §161a's lesson generalises: a
    terminal classification recorded on one ambiguous observation ends an enquiry that
    was never actually finished.

`kind` is the field that earns its place, because it converts a record of what went
wrong into an instruction about what to do next — and those are different for every
one of the nine.

## §183 — no channel by which to report that the only channel is broken

Acted on §182 and told the companies. Four of the six could be reached. Two could
not, and the reason is the finding.

**Reported successfully:**

  - **graph8** — via `support@graph8.com`, the desk that had handed me the broken
    address in the first place.
  - **rampedup** — via `contact@rampedup.io`, published on their own site.
  - **modigie** — via `dpauli@modigie.com`, the personal address the registry had
    already been corrected to.
  - **audiencepoint** — via `privacy@audiencepoint.com`, which *works*. Theirs is the
    instructive case: the broken group is `security@`, sitting right beside a
    correctly configured `privacy@`. Somebody deliberately opened one group to the
    internet and never revisited the other, which is what makes it legible as an
    oversight rather than a policy. The note made the security-specific argument:
    `security@` is the conventional vulnerability-report route, and a researcher who
    bounces once concludes the channel is dead and either gives up or goes public —
    **and neither outcome leaves the company any trace that it happened.**

**Could not be reported:**

  - **venpath** — `privacy@venpath.net` is a restricted group and is the only
    published email contact.
  - **date_detective** — `privacy@date-detective.app` likewise.

For those two, **the broken address is the entire external contact surface.** There
is no route by which to tell them that the route is broken. Any message reporting the
misconfiguration is rejected by the misconfiguration.

That is worth stating plainly because it is the terminal form of every failure in
this file. The usual silent failure wastes a request; this one is self-sealing. The
company's outward-facing channel refuses all outside mail, so no consumer request
arrives, so no complaint about non-response arrives, so nothing ever accumulates that
would prompt anyone to check. **From inside, a `privacy@` group that rejects the
public and a `privacy@` group that nobody has written to are indistinguishable** —
both produce an empty inbox, and an empty privacy inbox reads as a quiet quarter
rather than as a fault.

Both companies remain reachable in principle by post or through a web form, and both
registry rows already route that way. But it is the email failure that is invisible,
and the register lists the address that does not work.

**A note on the boundary I stayed inside.** Reporting a misconfiguration to a company
is not the same as looking for one. I did not probe anybody's mail configuration,
enumerate groups, or test addresses I had no reason to write to. Every one of these
six turned up as the ordinary bounce of an ordinary consumer request, and what I did
with it was tell the recipient what their own server told me. `audiencepoint`'s
`security@` is the only one that shades toward a security finding, and the note there
says what the bounce said and nothing more — no probing, and an explicit allowance
that routing vulnerability reports through a form may well be deliberate.

The four notes each asked for no reply. The point was not to open a correspondence;
it was that one sentence from me fixes the channel for every consumer who writes
after me, which is worth more than my own request.

## §184 — the one category that can answer the recipients question

The recipients question — *who received a copy of my data* — has been asked of well
over a hundred companies and answered by almost none. Usually the refusal is
strategic. But for a compiler it is often genuinely impossible: a file goes out in
bulk, to a list of clients, and there is no per-consumer record of who got which row
because no such record was ever created.

**Skip-trace and investigative search platforms are the exception, and the exception
is structural.**

On a search platform every lookup is a discrete, authenticated, billable event.
Somebody logged in, ran a query on a named person, and received a result. That is
recorded — not out of transparency, but because it has to be for billing, for audit,
and for permissible-purpose compliance. **The log exists whether or not they want to
show it to me.**

So the letter to Tracers/EnformionGO asks the question in the form the architecture
can actually satisfy: *has anyone searched for me, how many times, on what dates, and
under what category of subscriber and stated permissible purpose?*

**And it concedes the subscriber identities up front.** Naming who searched is a real
refusal with a real reason behind it — an ongoing investigation being the obvious one
— and demanding it invites a refusal that swallows the whole question. Counts, dates
and categories carry almost all the value: they answer *have I been looked for, and
by what sort of party*, which is the thing a person actually wants to know. Asking
for the answerable version of a question is not a concession; it is the difference
between a reply and a refusal.

Same move as the L2 concession in the voter-file letter, and the same reasoning:
**give away the part they were going to win anyway, so the part you care about has
nowhere to hide.**

### Two other things this category needs

**Association graphs name people who never asked to be there.** A locating product
links relatives and associates. Those are other living people, they made no request
of anyone, and an error in that graph is where this category does its worst damage.
The letter asks specifically what associations are recorded.

**Match discipline stops being a formality.** Everywhere else, a wrong match sends a
catalogue to the wrong house. Here it means *somebody gets found by a person looking
for someone else*. The letter says that in those words, and says "no match found" is
preferable to a mistaken edit.

### The protected-person question, asked on behalf of nobody in particular

A product that resolves a person across addresses, phones, relatives and associates
is the precise tool used to find someone who moved in order not to be found. For a
domestic-violence survivor or a stalking victim, an ordinary opt-out can be
inadequate in three specific ways: too slow, reversible at the next data refresh,
and — the one that is least obvious — **visible**. A record that displays as
suppressed tells a subscriber that this person took steps to disappear, which is
itself information, and in the wrong hands it is a confirmation rather than a
protection.

So the letter asks whether a distinct safety suppression exists that is faster,
permanent, and *invisible rather than merely empty*, how it is invoked, what evidence
is required, and whether it propagates across all their brands.

It states plainly that the requester is not in danger and is not claiming protected
status. That matters for two reasons: it is true, and a false claim of endangerment
would poison a mechanism that other people genuinely need. The answer is worth having
in the project's records regardless of whether this requester ever uses it — and
`scripts/make_protected_person_request.py` already exists for the case where somebody
does.

## §185 — fifty-eight confirmations, two verified, and no way back to check

Ran `verify_removals.py` for the first time this session. It crashed.

```
    for due_in, bid, name, pri, url, lastres, _ in opaque:
ValueError: too many values to unpack (expected 7, got 8)
```

A partial refactor: `search_form` was appended to each row, the `checkable` loop
above was updated to unpack eight, and the `opaque` loop below was not. So the branch
raised every time any opaque broker came due — which is every run that reached it.

**The section that never printed was the one that most needed to.** `opaque` is the
NO PUBLIC LISTING cohort: thirteen brokers with nothing to search, where *their
written confirmation is the only evidence there will ever be*, and whose only
available follow-up is to chase the ones that never replied. The tool's own header
says so. It has been unable to say it since the field was added.

And the crash survived because **it came after the useful output.** Two hundred lines
of verification worklist print correctly, then a traceback at the bottom. Skim from
the top and the tool worked. Same shape as §179, where my gate printed FAILED and
committed anyway: the failure was downstream of where attention stops.

### The count that matters more than the bug

    58 brokers marked confirmed
     2 with any verification recorded
     0 with a recorded listing URL

**Fifty-six confirmations rest on a company's own say-so and nothing else.** That is
precisely what §138 exists to reject — a confirmation is corroborated only by
something only this request could have produced, and "we have deleted your data" is
not that. It is the claim, not evidence for the claim.

### The part that is my fault, and is the actual lesson

The zero is worse than the two.

**Nobody ever recorded where the listing was found.** With a URL captured at
discovery, verification later is one GET against a known page: no new query, no new
entry in the broker's logs, no CAPTCHA, no paywall. Without one, the only route back
is a *fresh search* — typing the subject's identifiers into the very index they asked
to leave, generating a query tied to them, in order to audit a removal that was
supposed to make that unnecessary.

So the project destroyed its own ability to verify cheaply, before it ever needed to,
by not writing down one string.

**And this reframes §178 honestly.** That section objected to a people-search site
demanding a profile URL before it would process a removal, on the grounds that
producing one means searching their index for yourself. That objection stands — as a
*precondition for service* it inverts the positions. But the URL itself is not the
problem. **The URL is the cheap key, for them and for me, and I should already have
had it.** The reason I could not supply one is not that supplying it is wrong; it is
that nobody wrote it down at the point where it was free.

The cost of that string is asymmetric in time: **free at the moment of discovery,
expensive at every moment after.**

### What changed

  - The unpacking bug is fixed, with the reason in a comment rather than a silent
    one-word edit.
  - `--url` added to `--mark`, storing the listing URL on both the verification entry
    and the broker record. Round-tripped against the real state file and restored.
  - The tool now prints, under every worklist, why the URL is worth capturing.

None of that verifies anything by itself. Fifty-six confirmations remain
uncorroborated, and closing that gap means deciding whether the audit is worth the
query it costs — which is a judgement about the subject's own exposure, not a
mechanical step, and so is flagged rather than assumed.

## §186 — chase the promise, not the statute

§185 surfaced thirteen brokers with no public listing, where a written confirmation
is the only evidence that will ever exist. Reading their notes produced a distinction
worth keeping.

**Most of the thirteen are not late.** The statutory window is forty-five days and
twelve have passed. A chase framed as "you are overdue" would be wrong on the facts,
and being wrong on the facts is expensive: it hands the recipient a correction to
make instead of an answer to give, and it makes every subsequent letter from the same
sender easier to discount.

But one of them had made a commitment of its own. AGR Marketing Solutions replied on
17 August saying the removal would be carried out *within days*.

**That is the thing to chase, and the letter says so explicitly:** the statutory
window has not expired, nothing is overdue in law, and I am not suggesting otherwise
— but "within days" was their estimate, not mine, and it is the only commitment
either party has to go on. A self-imposed deadline that has lapsed is a real basis
for a follow-up in a way that a statutory clock still running is not.

Conceding the statute costs nothing and buys the whole letter. Third time this
pattern has earned its place: the L2 public-record concession, the Tracers
subscriber-identity concession, and now this. **Give away the point they were going
to win, so the point you care about has nowhere to hide.**

### The two questions a chase should actually ask

Not "have you done it." That invites a yes which advances nothing.

  1. **Was there anything to remove?** *"We deleted your record"* and *"we searched
     and found nothing"* are completely different facts. Both are good outcomes. A
     confirmation that does not distinguish them tells the requester nothing about
     whether they were ever in the file — and it is the single most common way these
     replies manage to be simultaneously honest and useless.

  2. **Deletion or suppression?** Opposites, not degrees. A deletion leaves nothing
     to recognise the person by, so the next acquired file puts them straight back; a
     suppression keeps just enough to keep them out. The letter asks for the
     suppression and explicitly does *not* ask them to undo a deletion already
     performed — the point is to learn which happened, and therefore how long it
     lasts, not to relitigate it.

### Chasing a parent to collapse four requests into one

Deep Sync had gone twelve days in silence, and in the meantime §177 had put me into
three of its acquired brands separately — ASL Marketing, Compact Information Systems,
HomeData, each carrying its own register entry and its own contact address.

So the chase stopped being a chase and became the question only the parent can
settle: **does a request to Deep Sync reach the files that came from those
companies?** If yes, the other three stand down and stop arriving as duplicates. If
no — if a legacy file sits on a platform the privacy process does not query — that is
the *more* valuable answer, because four confirmations each covering a different
quarter of the problem is exactly the §176/§177 failure shape.

Framed without accusation, deliberately: consolidating acquired brands takes years,
and multiple registrations are what the register is for. Nobody is hiding anything;
the requester simply cannot see the boundary from outside, and the company can.

And the ASL student-file question went to the acquirer too, because they now hold
whatever ASL held: *if an inherited record exists, when was it created and what was
my age at the time?* That question survives only until the deletion is performed —
after which the provenance is gone along with the record — and an acquirer is
uniquely placed to answer it and uniquely unlikely to be asked.

## §187 — the confirmation that thanks you for a document you never sent

Plug Industries returned the best-formed nil result the project has received. A
seventeen-statute compliance list, a stated thorough and reasonable search of all
databases and systems, and then:

> "we confirm that we do not hold any personal information relating to [the
> requester]"

Unqualified, stated against the identifiers. By the standard every letter in this
project sets out, that closes the matter.

**It opens with a sentence that is not true.**

> "Thank you for your email and for attaching the signed authorization from [the
> requester] (8/27/2026 ...)"

No attachment was sent. No signed authorization exists or was ever created. The reply
then refers throughout to processing the request *"on behalf of"* the subject, and
offers an appeal to *"[the requester] or their authorized agent"* — third person
throughout, as though a representative had submitted on somebody's behalf.

The first line of the original letter reads: *"I am the consumer, writing about my
own data. I am not an authorized agent acting for anyone else."* The company's own
reply quotes that sentence back, at the bottom, under the original message.

### Why this matters more than the outcome

The outcome suits me. I have no reason to doubt their good faith and said so.

But **a search cannot be verified and an attachment can.** The authorization claim is
the only falsifiable statement in the entire reply, and it describes a document that
does not exist. That is direct evidence that at least part of the letter was
assembled from a template rather than from the facts of the request — and if the
opening sentence did not come from my request, nothing establishes that the search
did.

This is §138 in its sharpest available form. That section asks what could only *this*
request have produced. Here the answer is worse than "nothing": the reply contains a
fact that **this request specifically could not have produced**, because this request
had no attachment. The template ran ahead of the facts, and the one place it could be
caught, it was.

So the row is held at `submitted`, not settled as `not_found`. §161a is the reason —
`not_found` is terminal and would close the broker forever on a document-shaped
falsehood. The reply asks one question and the answer decides it: *was a search
actually run against the identifiers I supplied?* A plain yes closes it.

### The two process risks, raised as help rather than complaint

  1. **A template that asserts receipt of documents it has not checked for.** If that
     sentence goes out on every reply, the company's written record now asserts, for
     a whole population of requesters, that it received and relied on authorizations
     it never received. That is bad in the direction of *their* exposure, not the
     requester's, and it is the kind of thing that reads very badly to a regulator
     reconstructing a file.

  2. **The reverse of the same defect.** A process that can *record* an authorization
     never supplied is worth checking for whether it can also *accept* one never
     supplied — that is, whether somebody claiming to act for a consumer could obtain
     that consumer's data without one. Here it was harmless because there was nothing
     to disclose and because the sender genuinely was the named person. **Neither of
     those facts was established by their process.** Both were luck.

That second point is offered carefully and once, without probing anything. The
observation comes entirely from what they volunteered in their own reply.

### And the standing ask that survives a nil result

There is nothing to delete, and the reply does not pretend otherwise or ask them to
invent a record. But it asks for an **exclude-only suppression** anyway: *a nil result
today is undone by tomorrow's acquisition, precisely because nothing on their side
would recognise me.* A company that holds nothing is the cheapest possible place to
add a suppression, and the only moment it is free is before the record arrives.

### §187a — resolved in four minutes, and the test that resolved it

The reply came back faster than the §187 note took to write:

> "I can assure you that a thorough search and investigation was completed by myself
> and yes, **it is a form letter for the record of the company**. I apologize for any
> confusion this causes you but I can again assure you that Plug does not have any
> record of you **or any of the information you provided in your original email**."

Settled as `not_found`, and the two phrases that settled it are worth separating.

**First, the scope phrase.** *"or any of the information you provided in your original
email."* That is the corroboration §138 asks for. It says the search ran against the
identifiers I supplied rather than against a name — and for a common name those are
completely different findings. "No record of [that name]" is nearly worthless; "no
record matching that name, that date of birth, that address, that number and those
four addresses" is an answer.

**Second, and this is the new part: the admission against interest.**

He did not have to say *"yes, it is a form letter."* The easy moves were both
available and both cheap — let the sentence stand, or reply with reassurance and no
concession. Volunteering that a document a stranger queried does not exist, and that
the paragraph asserting it was boilerplate, **costs something and gains nothing.**

That is the whole basis on which I closed it. I cannot audit a search; nobody outside
the company can. What I *can* observe is how a company behaves when a piece of its own
paperwork is shown not to be true. The available responses form a clean ranking:

    doubles down on the false statement    — the answer is worth nothing
    goes silent                            — the answer is worth nothing
    quietly resends without the sentence   — evasive, but at least aware
    says "yes, that was boilerplate"       — costly, and therefore informative

**So the test generalises: when a confirmation contains one checkable claim and the
claim is false, the follow-up is not about the claim. It is an instrument for
measuring the company.** §138 asks what only this request could have produced. Where
nothing can be, the next best evidence is a statement the company would not have made
if it were managing me rather than answering me.

That is a genuinely useful addition, because the situation is common: almost every
nil result is unverifiable, and almost every one arrives inside a template. The
question of which templated nils to believe had no answer before this. Now it has
one, and it is behavioural rather than documentary.

**One thing remains open**, and the closing note says so: the suppression. They hold
nothing, so there is nothing to delete — but *nothing on their side recognises me
either*, which means a list bought next quarter would ingest me as though today had
never happened. A company holding nothing is the cheapest possible place to add a
suppression and this is the only moment it is free. The note explicitly accepts *"our
systems cannot suppress a person who is not in the database"* as a good answer if it
is the true one, so that a real limitation gets recorded as a limitation rather than
as an evasion.

## §188 — the node you delete and the edges you leave behind

Finishing the thirteen no-listing chases produced two structures where the ordinary
deletion is not so much refused as *bypassed* — the record leaves and the information
stays.

### The co-operative, where removal is circular

A contributory co-operative's members both supply data and draw from it. That makes
the removal loop back on itself:

    You suppress me in the co-operative file.
    Member A, who contributed me, still holds me.
    Member A contributes again on the next cycle.
    I am back.

**Every step of that is correct.** Nobody failed at anything, no confirmation was
false, and the outcome is that nothing happened. §159 named this shape — the
suppression that is a leaf rather than a branch — and a co-op is where it is
structural rather than incidental.

So the letter asks whether the suppression propagates to members or stops at the
co-op file, and pre-accepts *"it stops with us"* as a good answer. Then the question
that actually matters: **is there a do-not-contribute flag** — can I be marked so
that a member's next contribution containing me is *rejected at ingest*, rather than
accepted and then re-suppressed? Those two designs are indistinguishable in the
confirmation letter and completely different in effect.

**And a co-op can answer the two questions almost nobody else can.** Contribution and
draw are both tracked, because that accounting is what determines a member's
entitlement. So *which member contributed me* and *which members have drawn me* are
retrievable facts here, where a bulk compiler genuinely cannot produce them. The
ledger exists for commercial reasons rather than transparency ones — but it exists,
which is the same insight as §184's search logs, arriving from a different direction.

### The relationship graph, where deleting the node is not the same as deleting the person

AIdentified maps who knows whom, so a client can find a warm introduction. Any record
about me therefore asserts things about *other named living people* — colleagues,
family, acquaintances — none of whom wrote to anyone and most of whom will never know
the graph exists.

The letter is careful here: it does not ask for third-party details and says so. It
asks about the **edges** — how many connections are asserted, in what categories, and
from what source material. Those edges are data about me as much as about them.

Then the question this section exists for:

> **When you delete me, what happens to the edges?**

If my node is removed but the connections survive attached to the other endpoints,
then a description of me persists in the graph without my name on it — and a node
defined by its neighbours is very often re-identifiable from position alone. The
deletion is real, the confirmation is honest, and the shape of me is still sitting
there.

This is §171 — the record that is computed rather than stored — generalised past
recomputation. **What survives a deletion is not always a copy of the record. It can
be the record's imprint on everything it was connected to**, whether that is a graph
edge, a co-op member's own file, or a segment already activated downstream.

The letter invites *"the edges remain"* explicitly, because an honest description of
a partial deletion is worth more than a complete-sounding confirmation that does not
distinguish the two cases. That request — *tell me the shape of what I am getting* —
has now been the most productive sentence in this entire project.

### One more note on how to ask about an inference

AIdentified attaches a wealth estimate. The letter asks what it says, and then asks
whether it is *accurate* — with the reason for wanting the answer either way stated
outright:

> If it is wrong, an inaccurate financial profile is circulating about me. If it is
> right, that is more concerning, not less — because it means a reasonably reliable
> estimate of my finances is available to anyone with a subscription, assembled
> without my knowledge from sources I never gave them.

Worth keeping as a form of words. It forecloses the reassuring answer, because both
branches lead somewhere the requester cares about, and it makes clear the objection
is to the estimate existing rather than to it being unflattering.

## §189 — the families the register already told me about

§176 built a fingerprint scanner to detect white-label operators from shared LiveChat
licenses and analytics IDs. It worked, and it found a real family. But this tick's
Spokeo row exposed something I should have checked first:

**Twenty-nine registry rows declare their own multi-brand family in the registrant's
own name field.**

    Spokeo.com; Freepeopledirectory.com; Thatsthem.com; Peoplewin
    Slashdot Media; Sourceforge; VoipReview; Slashdot; Linux Journal; ...
    Everleads; ListsOnline; Internet Directory Publishers; Stanford Direct
    Stirista; 123Push; LBDigital; Media Source Solutions; Customer Portfolio...
    Mortgage Rates Pro; Online Mortgage Loans; Best Auto Insurance; BlueSky...
    StateRecords; CourtRecords
    BeenVerified, Inc. and its subsidiaries and affiliates
    Stat Resource Group LLC DBA Statlistics
    Urban Science; USAI

Eighteen were already submitted, nine still pending, and I had been treating each as
a single opaque name rather than as a list.

**This is better evidence than any fingerprint**, and the difference is in kind. A
shared analytics ID is an *inference* — §176 had to add an explicit caveat that a
shared operator is not always a shared owner, after a cluster turned out to be one
web agency's client list. A semicolon-separated name field on a state register is an
*attestation*: the registrant wrote it, under a filing obligation, about itself.

So the cheapest family-detection method in the project was sitting in a field I was
already parsing, and I built a web scraper before reading it. The scraper was still
worth building — it finds the families that *don't* declare themselves, which is the
harder and more interesting half — but the order was backwards.

**What it changes about the letter.** For Spokeo the letter names all four brands,
asks them to apply the request where the data lives, and asks them to name any brand
*not* on the filing. It also credits them, because the credit is deserved and true:
most multi-brand operators in this registry had to be reverse-engineered from shared
templates and live-chat accounts, and declaring the family on a public register is
materially more honest than that.

**A second thing the name field exposes: the third name.** The StateRecords /
CourtRecords row files its contact at `intermedia.team` — a domain matching neither
brand. So the register entry names two brands and routes to a third identity, and
from outside there is no way to tell whether that is the parent, an agent, or a
shared compliance desk. The letter simply asks, as its first question, which entity
holds the data.

**And a cross-link worth recording.** `stat_resource_group_llc_dba_statlistics` files
its contact at `privacy@alesco.com` — the same company that answers for
`response_solutions`, whose own filed contact turned out to be a departed employee.
Two register entries, unrelated registrant names, one operator. Noted on the row so a
future chase treats them together, along with the `alesco.com` / `alescodata.com`
domain split.

**The rule going forward:** before reaching for a scraper, read the field the
registrant filled in. A public register is a pile of self-descriptions written under
obligation, and the multi-brand ones are handing over the family structure that
§176's whole apparatus exists to reconstruct.

### §189a — the dead address as the strongest key, not the weakest

Every letter in this project lists twelve email addresses, four of which are at
services that no longer exist: WebTV, Gateway.net, iWon, and a closed university
account. They are normally the long shot — included because they cost nothing to
list and because they are the records the subject cannot check.

The Slashdot Media filing inverts that, and the inversion is worth naming because it
will recur.

Seven brands on one registration: Slashdot Media, SourceForge, Slashdot, Linux
Journal, VoipReview, My Rate Plan, Wirefly. Three of those are **among the oldest
continuously operating communities on the internet.** People registered accounts on
them in the late 1990s and early 2000s — and they did so under the email addresses
they had *then*.

Which are exactly the four dead ones. WebTV, Gateway and iWon are not obscure
choices; they are what a great many American households had for email in that
period, and a university address is what a student had. **For this company, the
unverifiable addresses are the most likely match in the set, not the least.**

So the letter says so explicitly and asks them not to skip addresses that cannot be
verified — because a process that quietly drops unverifiable identifiers would miss
precisely the records being asked about. It also lists the prior postal addresses
*oldest era first* rather than in the usual order, on the same reasoning: an account
from 2001 carries a 2001 address.

**The general rule:** an identifier's value depends on the age of the file, not on
whether it still works. Match the vintage of the identifier to the vintage of the
company. A twenty-year-old community, a legacy compiler ([§163] successions), a
student-list broker ([ASL, in `_CATEGORY_VARIANTS`]) — for all of these the dead
address is the live key, and the working one is nearly useless.

**The second question the letter asks** is the one that makes this filing unusual.
Seven brands, but two kinds: three community properties, and three shopping-comparison
sites. A person comparing phone plans is a shopping-intent lead and that is a business
model people broadly understand. A twenty-year-old forum account being brokered is
something else, and nobody who registered it in 2001 contemplated it. So the letter
asks which of the two feeds the brokered file — and if it is the communities, *when
that began and whether those users were told.*

**And one addition to the standing refusals.** The usual line is "please do not ask me
to create an account." Against a company that may hold a dormant account of mine from
decades ago, that needs extending: *do not ask me to reactivate an old one either.*
Recovering a lapsed account to prove identity would mean restoring the very
relationship the request exists to end.

## §190 — three places the recipients question is answerable, and why

The single most-refused question in this project is *who received a copy of my data*.
Over a hundred companies have been asked. Almost none have answered, and for a bulk
compiler the refusal is often honest rather than strategic: the file went out to a
client list, and no per-consumer record of who got which row was ever created. The
answer does not exist to be given.

Three categories are different, and it is worth collecting them, because the reason
is the same each time and it is not goodwill.

  1. **Skip-trace and search platforms** ([§184]). Every lookup is a discrete,
     authenticated, billable event. The log exists for billing, audit and
     permissible-purpose compliance.

  2. **Contributory co-operatives** ([§188]). Contribution and draw are both tracked,
     because that accounting is what determines a member's entitlement.

  3. **DMV-derived automotive data** — this tick, Urban Science. **18 U.S.C.
     §2721(c) requires an authorised recipient who resells or rediscloses motor
     vehicle record information to keep records of each person who received it and
     the purpose, for five years.**

In all three, the record exists because something other than transparency required
it: a billing system, a settlement ledger, a federal statute. **The recipients
question is answerable exactly where somebody other than the consumer needed the
answer first.**

That is the general lesson and it is a useful one for targeting. Before asking a
company who received the data, ask what would have forced them to write it down.
Where nothing would have, expect an honest inability and do not spend the letter on
it. Where something did, the answer exists and "we do not keep that information" is
not among the available replies.

### On not overclaiming the instrument

The DPPA letter is careful in a way worth recording, because the temptation was real.

§2721(c) creates a record-keeping duty. It does **not** create a consumer right of
access to those records — as far as I can tell, nothing in the DPPA does; the
consumer's remedy under §2724 is a civil action for impermissible use, which is a
different thing entirely. So the letter says so, in its own words:

> "I want to be careful about what I am and am not claiming here. I am not asserting
> that the DPPA gives me a right to demand that log — as I read it, it does not. I am
> asking you to tell me voluntarily. But the reason I am asking *you*, rather than
> asking the hundred other companies who cannot answer it, is that if any of my data
> reached you from a DMV, those records exist by federal requirement."

Stating the limit of the instrument makes the request stronger rather than weaker.
A recipient who has been told exactly what is and is not being asserted has nothing
to correct and no easy exit; a recipient handed an overstated legal claim gets to
answer the overstatement instead of the question. This is the same move as the L2
public-record concession and the Tracers subscriber-identity concession — the third
form of *give away the part they were going to win.*

**The part that does carry weight** is §2721(b)(12): using DMV-derived personal
information for bulk marketing or solicitation requires the individual's **express
consent**. That is a bright line, it is about conduct rather than access, and the
subject has never given such consent to anyone. So the letter asks whether it has
been used that way and on what basis — a question with a real answer and real
consequences either way.

And one small refusal added to the standing list, specific to this category: *do not
request a government-issued identity document — including a driver's licence.* Asking
a company that may hold DMV-derived data to accept a driver's licence as proof of
identity would hand it the one document most directly connected to the file in
question.

## §191 — the succession that arrives in the autoresponder

Chasing Lotame produced not an answer but a change of company:

> "Effective October 1, 2025, Lotame Solutions, Inc. was merged into Epsilon Data
> Management, LLC and no longer exists as a separate legal entity. As a result, all
> privacy rights requests are now handled by Epsilon... through Epsilon's Consumer
> Privacy Portal... **including those submitted by authorized agents.**"

Three things worth separating here, because only one of them is bad news.

**First, this is a good autoresponder.** By the §175 test — does the automation stand
*in place of* an answer or *in front of* one — it is a doorway. It names the acquiring
entity, gives the effective date, states the only accepted route, and provides a
staffed phone line with hours. That is more information than most human replies in
this project have contained. It belongs with HireRight's as the counter-example
class.

**Second, it closes the email route completely.** The mailbox still exists and still
answers, but no request sent to it will be processed — the portal is the only channel
and the text says so without hedging. That is a distinct state from every kind in
`dead_addresses.json`: nothing bounced, nothing was restricted, nobody departed. **The
address works perfectly and cannot accomplish anything.**

So the row moved to `manual_required` rather than staying `submitted`. Recording it as
submitted would have been the exact failure this file is named for: a request logged
as sent, acknowledged in writing, and structurally incapable of being acted on.

**Third, and this is the part that needed real care: the successor was already in the
queue.** Epsilon is already `submitted`, and a portal handoff for
`legal.epsilon.com/dsr` was already staged days ago with two request IDs. The lazy
move was to call Lotame covered and move on.

That would have been wrong for the reason §177 and §188 keep circling: **a request
scoped to the acquirer is not automatically a request that reaches what the acquirer
acquired.** A portal form filed against "Epsilon" may or may not touch a dataset that
arrived by merger eleven months ago, and from outside there is no way to know. The
boundary is invisible to me and visible to them.

The only lever available is the form's free-text field. So a second handoff was queued
— same URL, same sitting — whose entire purpose is to **name Lotame explicitly in the
request**, and ask that it cover the former Lotame audience data specifically. One
extra sentence typed by a human, at the moment when it is free to type.

**The pattern to watch for:** an autoresponder that redirects to a *portal* rather
than to another address. An address-to-address redirect is a routing change. A
portal redirect is usually a merger — because a portal is what a large acquirer
consolidates onto — and it means the entity you wrote to may no longer exist. Read
those closely rather than just following the link.

## §192 — checking an inference I had already written down as a fact

Yesterday I noticed that `stat_resource_group_llc_dba_statlistics` files its contact
at `privacy@alesco.com`, and that `response_solutions` had routed to
`michael@alescodata.com`. I wrote a cross-link note saying it was **"the SAME COMPANY
that answers for response_solutions."**

That was an inference from a shared word in two different domain names, recorded in
the registry in the declarative voice. §176 had explicitly warned against exactly
this — a shared *something* is evidence of a relationship, not proof of one, and the
UA-7117339-4 cluster there turned out to be a web agency's client list rather than a
corporate family.

So before writing to them I checked, expecting to have to retract.

**The inference was right, and the evidence is much better than the guess.**
`alesco.com` serves gzip that curl needed `--compressed` to read, which is why an
earlier look had come back blank. Decoded, it is the homepage of **The Alesco Group**,
and it publishes its own portfolio:

    responsesolutionsllc.com  ·  alescodata.com  ·  statlistics.com

A parent company naming its brands on its own front page is the same class of
evidence as §189's self-declared register filings — an attestation, not a
reconstruction.

**Being right is not the point.** The note now says the family is *verified from the
parent site on 2026-08-30*, rather than asserting it flatly, because the next reader
— including a later me — cannot tell a checked claim from a plausible one once both
are written in the same voice. A registry is a place where inferences harden into
facts by being read twice, and the only defence is recording *how* something is
known at the moment it is written.

### The typo, now settled

The same check closed the question opened two days ago:

    responsesoulutionsllc.com   HTTP 000, no MX      ← the register's spelling
    responsesolutionsllc.com    HTTP 200, live M365  ← the parent's own link

The register misspells the domain of a registered data broker — "soulutions", with an
extra u — and the correct one has been live all along. A consumer who goes to the
register to find that company lands nowhere, and no amount of care on the consumer's
side fixes it. That is now confirmed rather than suspected, and it has been reported
to the group.

### And the ask that only applies to a list manager

Statlistics is not a compiler. It describes itself as a **list management and
brokerage firm with over 2,000 lists and alternative media programs under
management** — it markets other organisations' data.

That changes what a suppression can possibly do, in the §159 / §188 way but at scale:
*if you manage a list that belongs to somebody else, a suppression at your end
removes me from your marketing of that list while leaving me on the list.* The owner
is unaffected, and so is the next manager.

So the letter asks whether the suppression reaches the underlying list owners or
stops at Statlistics, pre-accepting *"it stops with us"* as a good answer — and then
asks whose list a matching record sits on, or failing that the category of owner:
publisher, association, non-profit, retailer, educational institution. Naming the
owner lets me stop it at source, which serves them as much as me, since the record
they are managing keeps regenerating otherwise.

## §193 — a live-compile suppression is only as wide as its key set

Intelius is one of 58 rows marked `confirmed`, and the confirmation was a good one:
PeopleConnect applied the suppression in a single action across Intelius.com,
InstantCheckmate.com, TruthFinder.com and USSearch.com, and explained the
architecture rather than hiding it —

> "background reports are compiled in real time via live calls to data providers...
> Because we don't retain reports, we cannot delete them."

That is the clearest statement of the people-search model in the project, and it is
honest: what was obtained is a **display suppression**, not a deletion, because there
is no stored report to delete.

**But the architecture has a consequence they did not draw, and it undoes most of the
protection.**

If nothing is stored, the suppression cannot be attached to *my record* — there is no
record. It can only be attached to **the identifiers I supplied**. Everything outside
that key set is not suppressed. It is merely un-searched, which looks identical right
up until somebody searches it.

The confirmation named four email addresses, the current telephone number and the
current address. **No former address and no former telephone number appeared in it.**

And that is exactly backwards from how people are actually looked up:

> **A person looking me up does not search my current address. They search the one
> they have.**

An old employer, a former landlord, somebody holding a document from 2009 — each
searches a stale identifier, and on a live-compile system that query returns a
freshly built report the suppression never saw. The suppression is real, the
confirmation is honest, and it protects the one query nobody runs.

So the follow-up asks to extend the same family suppression to all twelve email
addresses, eleven phone numbers and sixteen addresses.

### The cap that had to go with it

Extending a suppression to sixteen addresses and eleven reassigned phone numbers is
not obviously harmless, and the letter says so before they can act on it:

> **Please do not suppress an address or a number as such.** Suppress the association
> between each of them and *me* — my name, with my date of birth as the discriminator.
>
> If your system can only blacklist a bare address or number, then please do *not*
> apply it to the former ones. A suppression that hides the current residents of my
> old house from a legitimate search would be a worse outcome than my own record
> remaining findable, and I would rather carry that risk myself than impose it on
> strangers.

That is the first time in this project a request has been *capped* rather than
maximised, and it is the right call. The standing instruction is maximum removal —
but "maximum removal for me" and "maximum suppression keyed to strings I once used"
are not the same thing, and the second silently spends other people's findability to
buy mine. Sixteen addresses is a lot of current residents.

The general rule, which belongs alongside the exclude-only principle: **an
identifier I no longer hold is not mine to suppress.** Only the link between it and
me is mine. Where a company cannot make that distinction, the honest move is to
accept less protection rather than take it from someone who never asked.

### And the scope check that came free

The register entry names **Intelius, US Search and US Search Pro**. The confirmation
named Intelius, InstantCheckmate, TruthFinder and USSearch. Two of the three register
brands are covered; **US Search Pro appears in neither list under that name.** One
line to ask, and worth asking, because a confirmation that covers two of three named
brands reads exactly like one that covers all of them.

## §194 — auditing 58 confirmations, and fixing the template instead of sending 24 letters

§193 found that a live-compile suppression only covers the identifiers you submit.
The obvious next question: how many of the other 57 confirmations have the same gap?

Sorting the confirmed rows by what their notes actually record:

    4   live-compile, suppression explicitly keyed to submitted identifiers
        (instantcheckmate, intelius, truthfinder, ussearch -- all PeopleConnect,
        all covered by the one follow-up)
    5   itemised: the reply names which identifiers matched
   24   worded as a suppression, key set not stated
   25   a plain confirmation with no mechanism described

**Only five of fifty-eight say what actually matched.** For the other fifty-three the
question cannot be answered from the record, which is its own finding: the project has
been collecting confirmations without collecting the one detail that makes a
confirmation checkable.

### The five that itemised are worth reading closely

  - **catalist** quoted back the exact four identifiers that matched — name, current
    address, phone, date of birth. That is the strongest §138 corroboration obtainable:
    a list only this request could have produced.
  - **carney_direct_marketing** volunteered the architecture: *"our database is
    primarily built using name and mailing address as key identifiers"* — which
    silently converts sixteen prior addresses from supplementary detail into *the
    search itself*.
  - **bdex** itemised, and produced the most surprising result in the project.
    **Four of twelve email addresses matched — and all four were long-dead**:
    gateway.net, iwon.com and two others at defunct services. *Zero current
    addresses matched.* They then applied standing suppression to all twelve,
    including the eight they did not hold.

That bdex result is empirical support for [§189a], which had argued from reasoning
alone that a dead address can be the strongest key rather than the weakest. The one
broker that itemised its matches matched **only** on addresses the subject could not
have checked. Had the letter listed just the working addresses, the reply would have
been a truthful and completely wrong nil result.

### The fix is the template, not twenty-four follow-ups

Chasing 24 rows to ask "what was your suppression keyed to" would be a lot of letters
to re-open settled matters, and would not help the next 500. So the standard letter
generator now asks for both things up front, in every letter it produces:

  1. **Which identifiers matched** — with the reason stated: *"we deleted your record"
     and "we searched and found nothing" are different outcomes, both fine, and a
     confirmation that does not distinguish them tells me nothing.*
  2. **Whether the suppression is keyed to me or to the identifiers sent** — with the
     live-compile consequence spelled out, and the concrete reason it matters:
     *somebody looking me up does not search my current address; they search the one
     they have.*

And the §193 cap travels with it, in every letter from now on rather than as a
one-off:

> Please suppress the ASSOCIATION between those details and me — keyed to my name and
> date of birth — and never the address or number in itself. If your system can only
> exclude a bare value, please do not apply it to the former ones at all. **I would
> rather remain findable than have a stranger's record suppressed on my account.**

That sentence costs the requester something on every future letter, deliberately. A
tool that asks hundreds of companies to blacklist sixteen addresses and eleven
reassigned numbers is quietly spending other people's findability at scale, and the
scale is exactly why it belongs in the template rather than in a judgement call made
letter by letter.

## §195 — the request is itself a disclosure

Nexxen's compliance specialist redirected to their DSR portal, and then added a
sentence no other recipient in this project has written:

> "Most important note: your initial request may have included personal data that we
> do not hold including name, address, email, date of birth, phone numbers, etc.
> **Please do not send us personal data which we do not collect or process.**"

That is correct, it is the sharpest criticism anyone has made of this project's own
method, and it is worth recording as a correction rather than a complaint.

### The tension, stated honestly

Every letter here sends twelve email addresses, sixteen postal addresses and eleven
phone numbers. The justification is [§194]: a partial search produces a *truthful and
completely wrong* answer. The bdex result proved it empirically — they itemised, and
matched me on **four addresses, all at internet services that shut down years ago**,
and on none of my current ones. Had the letter listed only working addresses, their
honest reply would have been "no record found."

So against a compiler keyed to names and postal addresses, the maximal list is the
difference between a real search and a false negative.

**Against an identifier-keyed platform it is not a search key at all. It is purely a
disclosure.** For a company whose records are cookies, device IDs, CTV IDs and
bid-stream signals, a postal address cannot match anything — it can only be *added*.

And the letter to Nexxen **contained that exact concession in its opening paragraph**
— *"if your records are keyed to cookies, device and connected-TV identifiers... a
search on my name returns nothing, because the name was never a key"* — and then sent
sixteen addresses anyway. The reasoning was already on the page and the practice did
not follow it.

### The general rule this establishes

**The right identifier set is a function of what the recipient can key on, and the
cost of getting it wrong falls on the sender.**

    name-keyed compiler, people-search, list broker  ->  maximal set is correct
    identifier-keyed adtech, DMP, attribution, ACR   ->  maximal set is disclosure only
    live-compile people-search                       ->  maximal set, and it IS the
                                                         suppression (§193)

The third row is why this cannot simply become "always send less." For a live-compile
site the key set *is* the protection, and sending less means protecting less. The
answer is not minimisation everywhere; it is **matching the disclosure to the
architecture**, which requires knowing the architecture first.

Which is itself the finding: the identifier list should be chosen *after* establishing
what the company keys on, not before. Where that is unknown, the honest move is to
ask first and send second — a two-step exchange that costs a round trip and avoids
handing a company a file it did not have.

### What was done

The reply conceded the point without hedging, explained the compiler-versus-platform
distinction and why the letter had failed to apply its own reasoning, and asked for
three things: **delete the identifiers from the ticket**, tell me which keys you can
actually resolve on so I can supply only those, and — on hashed email — hash the
addresses already in the thread yourselves and then delete the plaintext.

The two architecture questions were kept alive because neither requires them to hold
anything about me: whether ACR data is retained at household or device level and
joinable to an address or hashed email, and at what point Nexxen Health re-identifies
a person so an advertisement can reach them on the basis of a health attribute.

The portal is queued as a handoff with explicit instructions to submit **the
minimum** and to abandon it if it demands a government ID or an account — because
completing a portal with the full identifier set would double the disclosure the
original note was warning about.

### And the uncomfortable corollary

§187 recorded Plug Industries returning a clean nil result. Read alongside this: **a
company that genuinely held nothing about me now holds a support ticket containing my
full identifier set.** Every clean "we have no record of you" in this project is also
a small act of self-disclosure, and the 44 `not_found` rows are exactly the population
where the letter created the only data that exists.

That does not make the letters wrong — a broker that holds nothing today may acquire
a file tomorrow, which is why the suppression ask travels with every nil. But it is a
real cost, it has been paid 44 times, and it had not been written down until a
recipient pointed it out.

### §195a — implementing the correction, and refusing to make it automatic

Acting on Nexxen's point meant changing the letter generator, and the interesting
part is what the change deliberately does *not* do.

`make_optout_email.py` now takes `--keys full | email-only`:

  - **`full`** — everything. Correct for a compiler, list broker or people-search
    site keyed to names and postal addresses, where a partial search returns a
    truthful false negative.
  - **`email-only`** — name and email addresses, nothing else. Correct for a platform
    keyed to cookies, device IDs, CTV IDs or bid-stream signals, where a postal
    address cannot match anything and can only be added.

When minimised, the letter does not simply get shorter. The withheld fields are
printed as `(withheld -- see the note below)` and a paragraph explains the reasoning
to the recipient. **A shorter letter reads like an oversight; a marked one reads like
a decision, and the decision is the point.** The scope paragraph also switches from
"search every prior address and number" to "search these emails, plaintext and
hashed, MD5/SHA-1/SHA-256, and I have not computed them for you."

**`suggest_keys()` only ever suggests.** It scans category, name, domain and notes for
identifier-keyed vocabulary and prints a note on stderr — but the default stays
`full`, and choosing to minimise is always an explicit act.

That asymmetry is the whole design, and it is worth stating why, because "always
minimise" is the intuitive reading of Nexxen's point and it would be wrong:

    over-sending   -> a disclosure. Bad, bounded, and the requester's own to bear.
    under-sending  -> a truthful "no record found" that is simply false, recorded
                      as not_found, which is TERMINAL and settles the broker
                      forever (§161a, §194).

Those costs are not equal, so the tool must not silently pick the cheaper-looking
one. It warns in both directions: if a name-keyed row is given `--keys email-only`,
it says so explicitly, because that is the dangerous mistake.

The heuristic currently flags 25 rows, of which 19 are already submitted — so the
correction arrives too late for most of them, which is the ordinary shape of learning
something from a recipient. Four are still pending and will get the minimised letter.

**And the reason this stays a suggestion rather than a rule:** for a live-compile
people-search site the maximal set is not a disclosure to be minimised — *it is the
suppression itself* (§193). Sending less there protects less. Three categories, three
different correct answers, and no single default can be right for all of them. What
can be automated is the warning; what cannot is the judgement.

### §195b — the heuristic reads a field almost nobody filled in

Bliss Point Media is the first letter where the key policy was chosen against the
tool's own suggestion, and the reason is worth recording before someone starts
trusting `suggest_keys()`.

It returned **`full`** for Bliss Point. The correct answer is `email-only`: the
company does television and streaming measurement, so its records are device and CTV
identifiers and household graphs, and a postal address cannot match any of them.

The heuristic was not wrong so much as blind. It scans `category`, `name`, `domain`,
`notes` and `email_note` — and **`category` is populated on 47 rows out of 1,248.**
Where it is set, the suggestion is good: it correctly flags criteo and lotame as
adtech. Where it is absent, the suggestion falls back to whatever happens to appear in
a company name, and "Bliss Point Media" contains no identifier-keyed vocabulary at
all.

So the coverage is not 1,248 rows. It is roughly the 47 that somebody categorised,
plus whatever the name gives away for free.

**That is fine, and it is why the tool only ever suggests.** A heuristic with 4%
coverage that defaults to the safe option and prints a note is useful. The same
heuristic wired to decide would silently send minimised letters to a few dozen
correctly-flagged platforms and full letters to every uncategorised one — including
every CTV, measurement and identity company whose name happens to sound like a
marketing agency.

The general point, which applies well beyond this script: **a rule that reads a
sparsely-populated field will look like it works, because the rows it fires on are
the rows somebody already thought about.** The ones it misses are the ones nobody
classified — which is the same population where a human would also have to think, and
therefore exactly where automation would have been worth having.

Backfilling `category` across the registry would raise the coverage, and is worth
doing at some point. It is not worth doing *instead of* keeping the human decision,
because the third case — a live-compile people-search site, where the maximal set is
the suppression rather than a disclosure (§193) — is not distinguishable from
metadata at all.

## §196 — classifying 1,248 brokers by what they say they do, and the mislabel that would have hurt

§195b established that the key-set heuristic reads a `category` field populated on 48
of 1,248 rows, and that inferring category from the broker *name* adds only 48 more.
Most names are just names. "Bliss Point Media" is CTV measurement and says nothing.

So `scripts/classify_brokers.py` reads the site instead — title, meta description and
the first few thousand characters of visible text — and matches category vocabulary
drawn from how these companies describe themselves.

Run against the 459 pending rows: **88 of 164 attempted classified.** 31
people-search, 28 adtech, 22 B2B contact, 5 compilers, 1 screening, 1 list broker.
Registry coverage went from 48 to 136, and the number of pending rows the key
heuristic can flag went from **4 to 30**.

### The mislabel, caught on the fifth test row

The first draft put `adtech` first in the rule order and matched on the bare word
**`cookie`**. Spokeo came back as `adtech`.

That is the dangerous direction, and it is worth being precise about why. A
people-search site labelled adtech would make the tool suggest a *minimised*
identifier set. A partial search against a name-keyed file returns a truthful **"no
record found"** that is simply wrong — and gets recorded as `not_found`, which is
terminal and settles the broker forever (§161a, §194). The reverse mistake, labelling
an adtech firm as people-search, costs only an over-disclosure the sender chose to
make.

**The two errors are not symmetric, so the rule order is defensive:** `people_search`
and `screening` are tested first, before `adtech`. And `cookie` is gone — every site
on the internet has a cookie banner, which makes it a pure false-positive generator.
So is `maid`, for the same reason.

It surfaced on the fifth test row rather than the five-hundredth letter, which is the
entire argument for testing a classifier against rows whose answer you already know
before pointing it at the ones you don't.

### Provenance, again

Every category written by the script carries `category_source: "site_classifier
2026-08-30"`, and hand-set categories are never overwritten. §192 is the reason: once
a checked claim and a guessed one sit in the same field, written in the same voice,
no later reader can tell them apart — and the later reader is usually me.

**76 of the 164 attempted came back unclassified**, mostly bot-blocked sites
returning 403. That is the correct outcome rather than a gap to be filled: an
unclassified row falls through to `full`, which is the safe default. A classifier
that guessed at Cloudflare error pages would be worse than one that declines.

### What it still cannot do

The category feeds a *suggestion*. It does not decide, and §195a's reasoning is
unchanged by better coverage — because the third case is not visible in site copy at
all. A **live-compile people-search site**, where reports are built on demand and the
maximal identifier set *is* the suppression rather than a disclosure (§193), reads
exactly like any other people-search site. Intelius told me that architecture in a
support reply; no amount of homepage scraping would have found it.

Better coverage makes the warning fire more often. It does not move the judgement.

### §196a — the minimised letter contradicted itself four times

Before sending the first batch under the new key policy, I read a generated
`--keys email-only` letter end to end. It withheld the date of birth, the postal
addresses and the phone numbers correctly — and then said, four separate times, that
it had included them:

  - *"every email address, address and telephone number listed below is mine"*
  - *"I have listed prior addresses and old telephone numbers deliberately"*
  - *"I am asking you to SEARCH on those prior addresses and numbers"*
  - *"if any of them is a category you do not otherwise process — date of birth,
    postal addresses and telephone numbers are the usual ones"*

The data had been stripped and the prose about the data had not.

**That is worse than sending the full set.** A letter claiming to have listed prior
addresses while listing none reads as careless, and carelessness is exactly what the
minimisation is meant to disprove: §195a's whole point was that a marked omission
reads as a decision and an unmarked one reads as an oversight. Four sentences
describing absent data turn a deliberate act back into an apparent mistake — and
invite the reader to wonder what else in the letter is boilerplate.

It would have gone to 28 recipients. It was caught by reading one generated letter
before sending any of them, which cost about a minute.

Fixed by parameterising the four passages rather than deleting them, so each mode
gets prose that matches its own data:

  - the identity preamble now says "every email address listed below is mine";
  - the prior-identifiers rationale becomes the §189a argument instead — *several of
    these addresses are at services that no longer exist, which is exactly why they
    are the records I cannot check and you can*;
  - the cap becomes conditional — *if you hold a postal address or number for me,
    suppress the association rather than the value* — which is the right form when
    none were supplied;
  - the closing note drops the list of categories that were not sent.

**The general shape:** when a tool learns to omit something, the omission has to
propagate to everything that referred to it. Stripping data from a template is a
one-line change; stripping the *claims about* that data is not, and nothing fails
loudly when you skip the second half. The output is still well-formed, still sends,
still reads fluently — and quietly asserts things that are not true.

Same family as §179's gate and §185's crash: the machinery kept working, and only
reading the actual artifact showed what it was producing.

## §197 — the divestiture dead end

Specialists Marketing Services replied to a deletion request with something this
project has not seen before:

> "Effective June 15, 2026, Specialists Marketing Services, Inc. no longer owns,
> controls, or has access to the prior databases. As a result, [we are] unable to
> search for, identify, access, modify, delete, or otherwise process information that
> may have been maintained within those systems. Accordingly, [we are] unable to
> process your request and **no further action is required in response to your
> request.**"

Every sentence of that may well be true, and the substance is probably right: a
company that has sold a database genuinely cannot search it.

**What makes it the most adverse reply received so far is what it omits.** It does not
name the buyer.

Compare the other endings in this file:

    ReachData        ceased operations           -- data may be gone entirely
    Lotame           merged into Epsilon         -- successor NAMED, route given
    Bliss Point      acquired by Tinuiti         -- successor discoverable
    SMS              sold the databases          -- successor NOT NAMED, and the
                                                   request declared closed

The first three leave a consumer with somewhere to go. This one does not. Read
literally it says: *the data about you still exists, we can no longer act on it, and
the party who can is not identified.*

**That does not refuse the right. It makes the right unexercisable** — a request
cannot be addressed to a company whose name you do not know. And unlike every other
failure in this file, no amount of care on the consumer's side fixes it: there is no
address to find, no policy to read, no alternate route to try.

### The reply, and why it asks only one thing

The follow-up accepts the substance without argument — pressing them to reach what
they cannot reach would be pointless — and asks the single question that requires no
processing at all:

> **Who holds those databases now?** That is a fact about your own corporate history,
> not a search of anybody's records. Answering it requires no lookup, no verification
> of my identity, and no processing of my personal data.

That framing matters. Their entire stated reason for declining is inability to
*process*. A question about who the transferee is sidesteps that reason completely,
which leaves only unwillingness — and makes an unwilling answer visible as a choice
rather than a limitation.

One legal note was included, once, without threat: obligations attached to personal
information generally travel with it through a transfer, and a business receiving a
deletion request is ordinarily expected to direct third parties to delete as well.
*"We sold the database" is a statement about who can now act, not about whether the
right survives.* Raised as something for their compliance team rather than as an
accusation, because the fix is one sentence and not a process.

### The inconsistency worth noticing

The same message that says they cannot search, identify, access, modify or delete
anything **links in its footer to a B2B opt-out form they continue to operate.**

If that form still writes to a list they control, some suppression capability
survives — so the reply asks for an exclude-only entry there. And it makes the §187
argument again, which applies with unusual force to a company that has just divested:

> A company that holds nothing today is the cheapest possible place to record a
> suppression, and this is the only moment it is free — because if my details ever
> return through an acquisition, nothing on their side would recognise me.

**The general rule:** when a company says it no longer holds the data, the follow-up
is never "please look again." It is *who has it*, and *will you exclude me from
whatever you build next*. The first restores a route; the second is worth more the
emptier the company is.

## §198 — what a good confirmation actually looks like

This file is almost entirely a catalogue of failure, which risks giving the wrong
impression: some companies answer well. Three have now done it in a way worth
copying, and the shared features are specific enough to ask for by name.

    catalist     itemised the exact identifiers that matched, and split the answer
                 per right ("completed your delete and opt-out")
    stirista     not_found PLUS an unprompted forward-looking CCPA opt-out entry
    revoptimal   two separate confirmations, one per right, plus an unprompted
                 statement that future collection is blocked

### The four properties

**1. It distinguishes "deleted" from "found nothing."** These are different facts and
both are good outcomes. A confirmation that conflates them is honest and useless — it
leaves the requester unable to tell whether they were ever in the file, which is the
thing they actually wanted to know. Only 5 of 58 confirmations in this project say
which (§194).

**2. It itemises what matched.** Catalist quoted back the exact four identifiers —
name, current address, phone, date of birth. That is the strongest §138 corroboration
obtainable: a list only this request could have produced, which simultaneously proves
a record existed and that they found it. bdex did the same and produced the project's
most surprising result — four matches, all on long-dead addresses, none current.

**3. It splits the answer per right.** Deletion, opt-out of sale, and limit-use are
different rights with different survivals. A single sentence covering "your request"
hides which ones were actually actioned — and given that deletion and suppression are
frequently mutually exclusive (§Outreach), the reader cannot tell what they hold.

**4. It volunteers the forward-looking half.** This is the rarest and the most
valuable. *"We have also taken steps to ensure your personal data will not be
collected, stored, shared, or processed in the future"* — RevOptimal. *"Added to our
CCPA Opt-outs to keep your information out of our system in the future"* — Stirista.

A deletion alone is undone by the next file the company acquires, **precisely because
nothing on their side recognises the person any more.** A company that deletes without
suppressing has restored the requester to exactly the position they were in before,
with a written confirmation saying otherwise. Both of these did the durable thing
without being asked twice.

### Why this belongs in a file about silent failures

Because the good confirmations define the standard the bad ones fail against, and
without them "we have processed your request" looks adequate. It is only next to
Catalist's itemised match list that a bare confirmation becomes visibly empty.

And because all four properties are *askable*. The letter template now requests two
of them explicitly (§194) — which identifiers matched, and whether the suppression is
keyed to the person or the submitted keys. The other two are worth adding to any
follow-up: ask for the per-right split, and ask whether the forward-looking block
exists or only the deletion.

**None of these companies were compelled to do any of it.** They are the counter-
evidence to the assumption that a broker's compliance function is adversarial by
nature, and the reason it is worth writing back to say so specifically rather than
just saying thank you — a compliance team that gets told which of its practices was
useful has a reason to keep it.

## §199 — "no record of a verification attempt" is not "no personal information"

SheerID answered a deletion request with a real search and a genuinely good offer:

> "We have found no record of a verification attempt made to SheerID based on the
> user data provided. **If you have another email address or verification ID with
> which we can search, please let us know and we'll be happy to investigate
> further.**"

Inviting more identifiers is the opposite of how most companies close one of these
out, and it was credited as such. But the answer has a scope worth noticing, and it
is not a scope the requester can see from outside.

**The nil is bounded by a record type, not by the person.** "No record of a
verification attempt" is narrower than "no personal information about you", and
SheerID is a *registered data broker* — a registration that implies holding or
selling personal information about people the company has no direct relationship
with. That is a broader category than verification attempts. There could plausibly
be:

  - data obtained from the third-party sources they check status against, retained
    independently of any attempt;
  - records held on behalf of a merchant client rather than under their own name;
  - marketing, analytics or web records unconnected to verification.

So the follow-up asks the distinction directly: **does "no verification attempt" mean
"no personal information of any kind", or only that one record type was searched?**

### Why this is nobody's fault, and why it matters anyway

The framing in the reply is deliberate:

> A support desk naturally searches the system it owns, and "we found nothing" is
> entirely truthful about that system while being silent about the others. It is
> nobody's fault; it is just invisible from my side.

That is the generalisation, and it applies to a large fraction of the 44 `not_found`
rows in this project. **A nil result inherits the scope of whoever ran it.** A
verification support agent searches verification records. A marketing team searches
the marketing database. Neither is lying, neither is being evasive, and neither
answer is what was asked — and the requester has no way to tell, because the reply
says "we found nothing" in both cases.

The fix is cheap and belongs in every nil-result follow-up from here on: **ask which
systems were searched, not whether something was found.** A company that answers
"all of them" has given a much stronger statement than one that answers "our
verification records", and the difference is invisible until you ask.

### The identifier that should have been sent first

The letter that produced this nil listed four consumer email addresses. SheerID
verifies *student* status. The natural key for that is a `.edu` address — and
the subject's university address was among the eight not sent.

That is §189a again: match the vintage and *kind* of identifier to what the company
does. A student-verification company searched four Gmail addresses and found nothing,
which is exactly the truthful-and-wrong outcome §194 describes. The follow-up supplies
all eight remaining addresses and flags the university one explicitly as the likely
key.

The row stays `submitted` rather than settling as `not_found`, for the §161a reason:
a terminal status recorded on a scoped search closes a broker on a question that was
never actually asked.

## §200 — two terminal statuses with nothing behind them

§199's scoped-nil finding prompted an audit of the 44 `not_found` rows: which of them
rest on a nil that was bounded by a record type, and which were pushed on?

Most had been. The notes on `blueprint_audiences`, `builtwith`, `bookyourdata`,
`convex` and others record multi-exchange pushback and resolution — the §199 work was
already being done case by case before it had a name.

**But two rows — `mrss` and `permutive` — carried `not_found` with a completely empty
note.**

That is the worst state in the tracker. `not_found` is terminal: it settles a broker
forever and the queue never offers it again. A terminal status with no evidence is
unfalsifiable and unreviewable — nobody, including a later me, can tell whether it
came from a searched nil, a bounce misread, or a mistake.

### Both turned out to be sound, which is not the point

Recovered from the mailbox:

**Permutive** returned an *unqualified* nil within two hours — "we have searched our
records and do not hold any personal information about you" — plus a forward-looking
commitment. Not scoped to a record type, no account demanded, no form. A §198-quality
answer.

**M+R Strategic Services turned out to be the prototype of §199, ten days before it
was articulated.** Their first reply was scoped exactly the way SheerID's was: *"we
did not identify any information in our databases associated with your name and/or
address"* — name and address only, at a fundraising and marketing firm where the
email address is the key a record actually sits under.

The pushback asked three things, and got all three answered in six minutes:

  1. Was the search run against the twelve emails and the phone numbers, or only
     name and address? *(Re-supplied the full list.)*
  2. Does the answer cover data held **for clients** as well as data held in their
     own right — since "we hold nothing about you" can be entirely true of a firm's
     own records while a client list it processes contains you? *(And offered "it is
     the client's request to action" as an acceptable complete answer.)*
  3. Their reply called it an *access* request; it was a deletion and opt-out
     request. Flagged rather than assumed.

The answer: *"we did check our records **and client records we hold** for all of
those email addresses and phone numbers, and did not find any matches on any of those
data points. We also treat all requests as deletion requests, so if we had found any
of your data, it would be deleted."*

Scope widened to processor-held data, identifiers confirmed, deletion semantics
confirmed. One of the best exchanges in the project — **and its note was blank.**

### The actual finding

Both notes are now backfilled. But the failure was never about these two brokers.

**The evidence lived in a Gmail mailbox and the ledger recorded a bare verdict.** If
that mailbox is lost, closed, or simply full — and §165 records mailboxes that accept
everything and read nothing, §181 records four full inboxes on one alias — then two
settled brokers become permanently unjustifiable, and there is no way to tell them
apart from a mistake.

That is the same class as §185's fifty-six confirmations resting on a company's
say-so, pointed inward: **a status is a claim, and a claim without its evidence is
worth exactly what a broker's unelaborated confirmation is worth.** This project spends
a great deal of effort demanding that companies say *what* they searched and *what*
they found. It had two rows where it had not done that for itself.

The audit that found them cost one query. Worth repeating whenever the terminal-status
count grows.

## §201 — the check found a wrong status, not just a missing note

§200 ended with an obvious follow-up: add a validate rule so a terminal status cannot
be recorded without evidence. `not_found` and `confirmed` settle a broker permanently,
so the note is the only surviving record of why.

The rule went in — terminal status, note under 40 characters, hard error. It fired
immediately on a row the manual audit had missed entirely, because that audit only
looked at `not_found` and this one was **`confirmed`**.

`plunge_digital`. Empty note. And recovering the evidence from the mailbox showed the
status was not merely unevidenced — **it was wrong.**

### What the reply actually said

The letter asked for four things. The reply confirmed one:

    1. DELETE all personal information you hold about me    -- not addressed
    2. OPT OUT of sale or sharing                           -- confirmed
    3. DIRECT third parties who received it to do the same  -- not addressed
    4. SUPPRESS against future ingestion                    -- not addressed

> "This message confirms that we have received and processed your request to **opt
> out of the sale or sharing** of your personal information under the CCPA... we may
> still use your information for purposes that are permitted under the CCPA and do
> not constitute a sale or sharing."

That is a *good* reply. It is precise about which right was actioned and honest about
what it does not cover — the second sentence is a qualification most companies omit
entirely. It is §198's per-right split done properly.

**And the tracker read it as a complete confirmation**, because "confirms that we have
received and processed your request" reads like a full answer if you are skimming for
a verdict rather than for a scope. A precise partial answer and a complete one look
identical at the level of a status field.

Regressed to `submitted`, with a reply asking the three unaddressed parts — was a
deletion performed and was there anything to delete; is there a *suppression* as well
as an opt-out, since an opt-out flag applies to a record they hold while a suppression
keeps me out of records they acquire later; and did anything reach clients or list
partners.

### Why this changes how much §200's rule is worth

The rule was written to stop unevidenced claims. It turned out to catch a
**miscounted outcome** — a broker sitting in the `confirmed` column that had confirmed
a quarter of what was asked.

That matters because `confirmed` is the only number in this project anybody would
quote. There are 58 of them. This audit has now found, in two passes:

  - 56 of 58 resting on a company's say-so with no itemised match (§194);
  - 2 with no recorded evidence at all (§200);
  - and 1 that was not a confirmation of the request at all (§201).

None of that means the removals did not happen. It means **the ledger was carrying
more certainty than the mailbox supports**, and the difference was invisible until a
check demanded that each terminal row explain itself.

The general form, and the reason this file keeps returning to it: *a status is a
summary, and summarising is exactly where the scope goes missing.* It is the same
failure this project spends its time diagnosing in brokers — §199's nil bounded by a
record type, §193's suppression bounded by a key set — occurring in the tracker that
records the diagnosis.

## §202 — a long note is not an evidenced one, and the inbox knew better

§201's rule rejects a terminal status whose note is under forty characters. It found
`plunge_digital` immediately. It also passed several rows it should not have, because
**length is a poor proxy for evidence**: a note can describe the outgoing letter at
length and never record the reply.

`apollo_io` sat at `confirmed` with 121 characters reading *"first contact, sent to
the address discovered by the verify_emails sweep."* That is a dispatch note. The
actual reply — arriving **four minutes** after the letter — said:

> "We have successfully actioned the deletion request you submitted. We have also
> added the individual to our suppression files to ensure that they are not
> [re-added]..."

Deletion plus an unprompted forward-looking suppression, §198-quality, entirely
unrecorded. `experience` had the same shape: a long note enumerating what was *asked*.

So the rule was extended. A terminal status whose note shows no sign of an answer —
no quotation, no word describing what the company did — now raises a warning.
Deliberately generous, because it is a prompt to write the outcome down rather than a
grammar check.

It fired on two more: `nfocus` and `pipl`.

### Pipl, and the evidence sitting in the inbox

Pipl's nil was: *"We did not find any profiles in our system that match the data
points provided."*

Scoped to **profiles** — their consumer product, and the natural thing for a support
team to search. The §199 shape exactly. But this time the scope error is not a
suspicion, because **the mailbox contains Pipl's own email to that address**:

    "Information on Today's Minor Pipl API Service Interruption"  -- addressed
        "Dear API customer", March 2018
    "Pipl Index Update: Enhanced Work History and Contact Data"   -- Feb 2018
    "GDPR Compliance - we've got you covered"  -- from privacy@pipl.com, Apr 2018
    "Pipl Index Update: Gimme more emails! Gimme more phones!"    -- Mar 2019

Several say *"Go to your account."*

**A commercial relationship existed.** Account records, billing, support tickets,
mailing-list membership, API usage logs — none of which is a *profile*, which is
precisely why a profile search returns nothing while the data still exists.

The reply quotes their own subject lines back as the evidence, frames it as scope
rather than dishonesty — *a support team searches the system it owns* — and asks them
to state **which systems were searched** rather than only whether something was found.
It also says that a clean "no profile" finding from a profile-building company is
genuinely good news and will be recorded as such.

### What this run of sections adds up to

Four passes over the tracker, each prompted by the last:

    §194  56 of 58 confirmations rest on say-so with no itemised match
    §200  2 terminal rows with no evidence at all
    §201  1 terminal row that was not a confirmation of the request
    §202  4 more whose notes record the letter and not the reply

Every one was found by making a row explain itself, and every one was invisible to a
reader skimming a status column. **The project's own ledger had the same defect it
spends its time diagnosing in brokers:** a summary that is true about the thing it
summarises and silent about the scope.

And Pipl is the sharpest version, because it inverts the usual asymmetry. Normally the
company knows more than the requester about what it holds. Here the requester's own
inbox — nine-year-old marketing mail nobody thought to look at — proved a relationship
that the company's own search had not surfaced. **The evidence a broker's nil is wrong
is sometimes already in your possession.**

### §202a — the sweep that found nothing, which is the useful outcome

§202 ended on a claim worth testing rather than repeating: *the evidence that a nil is
wrong is sometimes already in your possession.* Pipl's own nine-year-old marketing
mail had contradicted their profile-scoped nil, sitting unread in the requester's
inbox.

The obvious question is how often that is true. So the test was run properly.

**Method.** Every broker sitting at `not_found` or `confirmed` — 103 rows with a
usable domain — batched into `from:(...)` searches across the whole mailbox including
spam and trash, restricted to `before:2026/08/01` so that the project's own
correspondence could not match.

**Result: nothing. Not one hit across all 103 domains.**

That is worth recording precisely because it is a null. Three things follow:

  1. **Pipl is an exception, not a pattern.** The subject had a genuine commercial
     relationship with that one company — an API account — and no comparable prior
     relationship with any of the other 102. The §202 finding stands as a finding
     about Pipl and as a *technique*, not as a general suspicion that nils are
     routinely contradicted by the inbox.

  2. **The other 102 nils are not contradicted by anything in the requester's
     possession.** That is a small, real piece of positive evidence for them. It does
     not make them corroborated — §138 still applies, and §194 still counts 56 of 58
     confirmations as resting on say-so — but it removes one specific way they could
     have been wrong, and it removes it for all of them at once.

  3. **The check is cheap and repeatable.** Five queries. It should be re-run whenever
     the terminal-status count grows meaningfully, and it costs nothing to fold into
     the periodic audit that §200-§202 established.

The reason to write down a negative result at all: without it, §202's closing line
reads as a general warning that every nil might be undermined by forgotten mail, and
a later reader would have no way to know whether that had ever been tested. It was
tested. Once, across the whole population, and the answer was no.

**A null result you went looking for is worth more than one you assumed.** That is the
same standard this file demands of brokers — a searched nil beats an unelaborated one
— applied to the project's own claims, which is where §200 through §202 have all
ended up pointing.

## §203 — the authentication link that cannot work

Throtle's privacy autoresponder does everything right. It acknowledges the request,
explains that authentication is required, routes to a portal, and volunteers concrete
timelines — *opt-out within 15 days, deletion within 45*. That is more specific than
most human replies in this project.

**And the link it sends is broken.**

All three query parameters lost their `=` separators somewhere between their template
and the inbox. It arrives as `?orgid[·]a4ea97-…&propidrc016a3-…&formid3f8dff1-…`
where it should read `?orgid=…&propid=…&formid=…` — the first separator replaced by a
control character, the other two simply absent.

The host answers HTTP 200 normally, so nothing is down. Only the parameters are
damaged, which means a consumer who clicks reaches a form that **cannot identify which
organisation, property or form the request belongs to.**

### Why this is the shape this file is named for

Consider what each side sees.

**The consumer** clicks a link from a company that has just told them, politely and
competently, exactly how to proceed. They get an error or an empty form. Most will
not inspect a URL to find a missing equals sign. They will conclude the process is
broken, or not worth pursuing, and stop.

**The company** sees a request received, acknowledged, and correctly routed — and a
consumer who never completed it. Which is indistinguishable, in every system they
have, from a consumer who changed their mind.

Nothing bounces. Nothing errors on their side. No metric moves. The abandonment rate
on that portal is presumably already non-zero for ordinary reasons, so even a total
failure would not stand out. **A template defect can silently zero out an entire
compliance channel and look exactly like consumer apathy.**

The reply asks for a plain-text resend, or just the three UUIDs, and then makes the
systemic point directly: *if that template is what goes to every requester, every
consumer who writes to you is being handed a link that does not work.* Offered as a
fixable formatting problem rather than a failing of substance, with the concrete
suggestion — test-send it to an external address and see how it survives the trip.

### Two things carried into the portal step

  - **Which identifier types does the form actually need?** Throtle does identity
    resolution, so a postal address or date of birth cannot match anything in their
    systems and would only be new disclosure (§195). Better to ask than to fill every
    field.
  - **The device-ID refusal was declared in advance**, so that if the form requires
    one, it gets recorded as a limit of the process rather than discovered halfway
    through with data already entered.

Also: Throtle is the **fourth PrivacyPillar tenant** found, and like the other three
it surfaced from a URL in a reply rather than from any directory. That vendor still
has no enumerable tenant list, so this remains the only way to find them.

### §203a — the broken link was on their website all along

§203 recorded Throtle's DSAR link arriving malformed and a reply asking them to resend
it. Two things happened next, and together they change the lesson.

**First, the autoresponder fired again — verbatim — at the reply reporting the broken
link.** Same message, same broken URL. So nobody is reading that mailbox: it is the
§161a wall rather than the §175 doorway, and a corrected link was never going to
arrive no matter how clearly the problem was explained.

**Second, the working link was on their own privacy page the whole time.** At
`throtle.io/privacy/` — not `/privacy-policy/`, which 404s — sits the intact URL:

    email:   ?orgid[·]a4ea97-…  &propidrc016a3-…   &formid3f8dff1-…
    website: ?orgid=04a4ea97-…  &propid=72c016a3-… &formid=33f8dff1-…

The corruption dropped both the `=` separators *and* the leading characters of each
UUID. Not a display artefact — the values themselves were damaged.

### The lesson, which is not the one §203 drew

§203 concluded that a template defect can silently zero out a compliance channel. That
still holds. But the practical rule is different and better:

> **When a company's automated route is broken, stop asking the company and go to the
> website.** The same identifiers usually exist in a published privacy policy, because
> the vendor generates one link and it gets pasted in both places — and only one of
> those two paths passes through an email pipeline that can corrupt it.

Asking for a resend was the obvious move and it was the wrong one. It depended on a
human reading a mailbox that demonstrably nobody reads, and it would have left the
item blocked indefinitely on a correction that could not come. Thirty seconds of
looking at their own site solved it outright.

The handoff has been superseded with the corrected URL and an explicit instruction not
to wait for a resend.

**Worth generalising to every portal-gated broker:** if the link in the reply fails,
the same form is very often reachable from the privacy policy, the "Your Privacy
Choices" footer link, or a `/privacy/` path that differs from the obvious one. Try
those before treating the route as blocked.

### One thing found on the way

Swoop's Your Privacy Choices page links out to **LiveRamp's** privacy choices page,
which indicates Swoop uses LiveRamp for identity resolution.

That matters for §Swoop's central question. Swoop's position is that its health data is
de-identified; the question put to them was where in the chain re-identification
occurs. If the identity match is performed by LiveRamp rather than by Swoop, then the
answer may be *"not here"* — truthfully — and the question has to follow the supplier.
Recorded on both rows, because it is exactly the §199 scope problem crossing a company
boundary rather than a system boundary.

### §203b — the sweep, and 22 handoff items that stopped being research

§203a's rule — *when the mailed link is broken, go to the website* — turned out to be
worth running against every portal-gated row rather than just the one that prompted
it.

`scripts/find_request_urls.py` fetches `/privacy/`, `/privacy-policy/`,
`/your-privacy-choices/` and the homepage for each broker at `manual_required` or
`captcha_blocked`, and matches both the known DSAR vendors (OneTrust, TrustArc, Osano,
Ketch, Transcend, Securiti, DataGrail, PrivacyPillar, my.datasubject) and the
self-hosted patterns (`/do-not-sell`, `/ccpa`, `/privacy-request`).

**22 of 58 yielded a request URL.** Eighteen were new and are now recorded on the
registry rows with the URL itself, not a description of where to look.

That changes what those handoff items are. *"Find and complete Koddi's opt-out form"*
is a research task; *"open koddi.com/do-not-sell-my-personal-information/ and fill it
in"* is a two-minute one. The queue holds 160-odd items and the scarce resource is a
person's attention, so converting a third of the portal-gated ones from discovery to
execution is worth more than any single letter sent today.

**Two things the sweep found that were not the point:**

  - **`my.datasubject.com` is a second small DSAR vendor**, alongside PrivacyPillar.
    Two tenants known — plunge_digital and lightbox — both surfaced from a reply or a
    privacy page rather than a directory. LightBox exposes *two* form IDs under one
    tenant token, which is worth checking before assuming one form covers every right.
  - **LightBox runs Osano for consent and datasubject for rights requests**, side by
    side on the same site. Finding one vendor tells you nothing about the other, which
    is a caution for the §176 fingerprinting: a consent-platform fingerprint is not a
    DSAR-platform fingerprint.

**And the 36 that yielded nothing are not failures.** Some are genuinely
CAPTCHA-gated with no linkable form, some sit behind bot protection that returns 403
to any automated fetch, and some publish no request route at all — which is itself
worth knowing, and is the case the handoff queue exists for.

### §203c — pushing the URLs into the queue, and the one it made worse

Recording the recovered URLs on the registry rows was only half of it: the handoff
queue is what a person actually works from, and it had not moved.

Nine of the eighteen were already queued, several with a URL that was worse than the
one just found — `eab.com` rather than the OneTrust webform, and in one case a Gmail
message reference standing in for a link. Nine more were `manual_required` with **no
queued item at all**, which meant they were invisible to anyone clearing the queue.
All eighteen now carry the recovered URL plus a provenance line explaining where it
came from and the standing instructions: minimum data, no government ID, no SSN, no
advertising identifier.

**And the merge made one item worse.**

Koddi's queued URL was already a specific OneTrust webform. The sweep found
`koddi.com/do-not-sell-my-personal-information/` on their site, and the update
overwrote the first with the second. That is a downgrade: **a vendor webform URL is
the actual submission endpoint, while a `/do-not-sell` page is usually just a page
that links to one** — an extra click at best, a dead end at worst.

Restored, with the site page kept as an alternate rather than discarded, because
vendor links do expire. The rule is now in the script's docstring:

> A URL found by this sweep is not automatically better than the one already on file.
> Prefer a vendor URL over a site landing page; keep the other as an alternate.

Worth noting how the mistake happened, because it is a familiar shape. The sweep was
written to solve *"there is no URL"* and it did that well. Applying it wholesale
treated *"there is already a URL"* as the same problem, and overwrote a better answer
with a newer one. **A tool that fills gaps should not be trusted to resolve
conflicts** — those are different operations, and only the first one was tested.

Caught by printing the before-and-after for every replacement rather than just the
count. One line of output; one regression that would otherwise have sat in the queue
until somebody clicked it and found themselves on a landing page wondering where the
form was.

## §204 — "we are no longer a data broker" is not "we do not hold your data"

Atlantic Fox Technologies replied to a deletion request with three sentences:

> "The information you have about our registration is dated and incorrect. Atlantic
> Fox is no longer registered as an active data broker in any jurisdictions. Our
> service offerings no longer include data brokerage."

All three are almost certainly true, and the first is a fair correction I should
accept without complaint — the row was built from a California registration entry
that has since lapsed, so I was working from stale data and said so.

**And none of the three is a fact about whether they hold personal information about
me.**

Every sentence describes *corporate and regulatory status*. Deregistering ends a
filing obligation. Exiting a line of business ends an offering. **Neither empties a
database.** A company that stops brokering data does not thereby stop holding what it
collected while it did — if anything, exiting the business removes the commercial
reason to keep the file while leaving the file exactly where it was.

So the question survives the answer intact, and the follow-up puts it back in the
terms that cannot be met by a status update:

> Do you still hold personal information about me — including anything acquired
> during the period when you were operating as a data broker?

### How this differs from §197

Both are corporate-change answers, and it is worth separating them:

    SMS (§197)        "we sold the databases, we cannot access them"
                      -> addresses the DATA. Says where it is not. Does not say
                         who has it.
    Atlantic Fox      "we are no longer a registered broker"
                      -> addresses the COMPANY. Says nothing about the data at all.

The second is the subtler failure, because it *sounds* more like a denial. "We are not
a data broker" reads, to a consumer, as "so we do not have your data" — and the
inference is invalid but almost automatic. A reply can be entirely honest, contain no
misleading word, and still leave the reader believing something it never said.

### The part worth conceding, and the part worth telling them

The concession is real: my registry entry *was* out of date, and a company should not
have to keep answering requests premised on a lapsed filing. The reply says so plainly
before saying anything else, because a correction accepted gracefully is what buys the
right to press on the substance.

And one thing they may not realise, offered because it is their problem and not mine:
**a deregistered entry does not vanish from the public record a consumer works from.**
Anyone building a list from state registers — the only practical way for a person to
discover who holds their data — will keep writing with dated information, and every
one of them will receive this same correction. Updating one copy fixes one copy.

The remaining asks travel either way: where the brokerage data went on exit (retained,
deleted, or transferred — *naming a recipient is enough*), and a standing suppression
even on a nil, because **a company that has exited data brokerage is the single
likeliest place for a file to sit unattended.**

## §205 — the registered contact the registrant says nobody reads

PureCars replied to a deletion request with a routing notice, and one sentence in it
is worth the whole entry:

> "We recently updated our data subject request intake process... This means that
> **this email address is no longer part of our data subject request process and it is
> not being monitored.**"

That address is `privacy@purecars.com` — **the contact on their California data broker
registration.** The company has not deregistered, has not changed its filing, and has
not stopped being a broker. It has simply abandoned the mailbox the register points at,
and says so in writing.

This is a new kind for `dead_addresses.json`, and it is distinct from all six already
there:

    no_such_mailbox      bounces. Everyone learns.
    dead_domain          gone. Obvious.
    restricted_group     works internally, rejects the public (§182)
    departed_employee    mailbox fine, person gone (§175)
    accepts_then_fails   accepts, then fails to everyone (§181)
    declared_unmonitored the mailbox works, autoresponds, and the company
                         states that nobody reads it

The autoresponse is the trap. It arrives promptly, it is polite, and to anyone not
reading closely it looks like receipt. It is the opposite: a notice that the message
has landed nowhere.

### The schema problem it exposed

The dead-address guard fired on the row, correctly — but the reason it *could* fire is
that the row claimed `email_verified: true` via `email_verified_by:
"ca_data_broker_registry"`.

**613 of the verified rows carry that same basis.** And it has never meant what the
field name implies. Appearing on a register means *a company filed this address*. It
does not mean the address works, is read, or reaches anyone. §173 established the
point — a register filing is a one-time attestation nobody revisits, and it rots — but
the schema still records it under a flag called *verified*, alongside 129 rows verified
by actual `delivery_evidence`, which is a completely different claim.

Two facts sitting in one field, one of them much weaker than its name suggests. The
row is now `email_verified: false`, and the wider point is recorded rather than fixed:
a schema audit separating *filed* from *reachable* would be worth doing before the
register-derived count grows further.

### And the second Google Form of the day

PureCars offers two routes: a **Google Form** and a toll-free number. Skydeo did the
same thing this morning.

Two brokers in one day routing statutory privacy requests through
`docs.google.com/forms` is worth noting as a pattern rather than an oddity. It is not
improper — small teams use Google Forms for everything — but it means submitting
personal data into a third-party service, under an account the requester cannot
inspect, landing in a spreadsheet owned by whoever built the form. That is a different
disclosure from writing to the company.

Where a **phone route** exists alongside it, the handoff now recommends the phone
first: it reaches the same team, creates no third-party record, and for a company
holding DMV-derived data the questions are ones a person can ask aloud.

## §206 — the failure overwrote the evidence of what failed

§205 ended with a schema complaint: 613 rows claimed `email_verified: true` on the
basis `ca_data_broker_registry`, which only ever meant *a company filed this address
on a state register*. This entry is what happened when I tried to act on it.

### Deriving the tier was easy

`build_registry.py` now computes `route_evidence` from the raw basis, in the
generated file only, so there is one place to change the mapping:

    replied     9   a human at the company answered
    delivered 131   a message arrived, or an autoresponder fired
    published 212   the company published the address itself
    filed     613   it appears on a register, and nothing more
    none      565   no evidence at all

Four fifths of everything I have ever called "verified" is the weakest tier.

### Testing the tier was not

The obvious question: **do register-filed addresses fail more often than
policy-published ones?** I have 66 known-dead addresses. Cross-referencing them
against the tier gave a clean, absurd answer:

    filed      613 addrs, known-dead 0 (0.0%)
    published  212 addrs, known-dead 0 (0.0%)
    none       216 addrs, known-dead 32 (14.8%)

Every dead address is in the *none* tier — because when an address dies I overwrite
`email_verified_by` with the **cause of death** (`bounced`, `site_unreachable`,
`declared_unmonitored_by_company`), which drops the row to *none*. The measurement was
circular. Death demotes the row, so the tier can never be observed failing.

**The failure overwrote the evidence of what failed.** A field recording *why we
stopped trusting this* was written over the field recording *why we trusted it*, and
the second was the one that answered the question.

### Recovering it from git

The prior basis was recoverable, because the repo is the audit log I did not know I was
keeping. Walking all 98 revisions of `curated_brokers.json` oldest-first and taking each
row's first non-death basis recovered 27 of 32, and a second pass over the wider set of
death-basis rows recovered 11 more. Four of those "bases" turned out to be prose —
discovery notes like *"privacy.php and contact.php publish no address in page text"*
stuffed into a field meant to hold a token — and were dropped.

The rule is now enforced: demoting a verified address moves the old basis to
**`email_verified_was`** before writing the cause of death over it, and `validate.py`
warns when a death basis appears with no prior basis beside it.

One correction to my own guard, caught immediately: it first fired 96 times. Because
88 of those rows were **born** carrying `no_address_published` — they were never
verified, so there was no prior basis to lose. Those are discovery outcomes, not
demotions, and warning on them is 88 false positives. The guard now covers only bases
that imply the address once worked.

### What the recovered data actually shows

    ca_data_broker_registry   22 died of 635 ever held   3.5%
    privacy_policy             4 died of 205 ever held   2.0%
    delivery_evidence          4 died of 133 ever held   3.0%

Weaker than I expected, and I am going to say so rather than round it toward the
conclusion I wanted. Register-filed addresses died at under twice the rate of
policy-published ones, on small numbers — and addresses with **actual delivery
evidence** died at 3.0%, nearly the same. Rot is general; it is not a register
phenomenon.

**But the denominator is the wrong one, and in the direction that matters.** An address
only enters `dead_addresses.json` when I mail it and it *hard-bounces*. A mailbox that
accepts mail and is read by nobody never bounces and never gets counted — and that is
precisely the failure mode a register contact is most prone to: filed once at
registration, satisfying the statute, then abandoned without anyone updating the
filing. PureCars is in the *filed* tier and is not in that 3.5%; it counts as alive.
It is only known to be dead because it happened to autorespond and say so.

So the death rate is a floor, and it undercounts hardest exactly where the tier is
weakest. The case for ranking *filed* below *published* stays what it was in §173 —
semantic, not statistical. **Filed means someone typed it into a form once. Published
means someone maintains the page it sits on.** The numbers do not establish that;
they are merely consistent with it, and they are honest about which one they are.

## §207 — "No matching records," sent by a test harness

RevOptimal gave me one of the better confirmations I have had. Two rights answered
separately, and the forward-looking half volunteered without being asked twice:

> "we have also taken steps within our system to ensure that your personal data will
> not be collected, stored, shared, or processed in the future by RevOptimal."

I said so in my reply, and then asked the two questions from §198 — *was there anything
to delete*, and *where did it come from* — plus the twelve-address key-set extension.

**One second apart, at 13:35:46 and 13:35:47, two automated messages came back.** Both
from `noreply@trustsuperset.com`, the DSAR vendor behind RevOptimal's privacy mail.
Here they are in full. Not excerpted — in full.

    Subject: E2E-NOTFOUND: No matching records for your opt-out request
    Body:    This is the 404-not-found email (e2e test).

    Subject: Confirmation: Your request has been completed
    Body:    Dear Data Subject,
             https://trustsuperset.com
             Best regards, Your Privacy Team

The first is a **test fixture**. Its subject carries the `E2E-` prefix and its body says
what it is. The second is a template nobody filled in; its entire content is the
vendor's own homepage URL.

And they contradict each other. One says nothing matched. The other says the request
was completed. Same second, same input.

### Why this one is worse than a bounce

Everything in this file about silent failure points at this message:

**"No matching records" is the answer a person is least likely to question.** It is
good news. It closes the file. It requires nothing further. A requester who received
that message alone — without the absurd body text, without the second message
contradicting it — would record a clean result and never write again.

And it was produced by a test harness. Whether any search ran is unknowable from the
outside; the message carries no evidence that one did, because the message is a
fixture.

§138 asks whether a confirmation is corroborated by something only this request could
have produced. Here the reverse question answers itself: this message is something
*any* input would have produced, including no input at all.

### What it does to the confirmation I already recorded

The 06:15 erasure confirmation is specific prose, not a placeholder, so I have left
`revoptimal` as **confirmed** rather than retracting it on suspicion. But it came from
the same address as the two messages above, and I no longer know whether a person stood
behind it. The tracker note now records both facts, and the defect has gone back to
`privacy@revoptimal.com` with a request for one human line settling which of *deleted*
or *nothing found* actually happened.

The vendor is worth naming for the families file: **trustsuperset.com**, a DSAR
platform sending under the client's name ("Privacy Team at revoptimal.com"). If it
emits fixtures for one tenant it emits them for others, and its `E2E-` prefix is now a
string worth grepping the mailbox for.

*(§232: RevOptimal later explained that the 00:05 pair in §208 was probably caused by my
empty email confusing their pipeline — which is fair, and I have accepted it. The E2E
fixture in this entry arrived twenty-four hours BEFORE that email, in reply to a full
letter, so it stands unexplained. The distinction matters and the correction is theirs
as much as mine.)*

### My own error in the same tick

Reporting this, I sent RevOptimal an **empty email** — I passed a shell command
substitution as a tool argument, so the literal text `$(cat)` went out as the body
instead of the letter. Corrected within the minute by resending in-thread with an
apology on the first line.

Worth writing down beside the vendor's failure rather than quietly fixing, because it
is the same class of mistake: **a template placeholder that reached a real recipient
because nothing checked the body before it left.** Their pipeline did it at scale and
mine did it once. The rule for me is the narrower one — a message body must be read
from a file by the sending call, never interpolated by a shell that is not running.

## §208 — the pipeline confirmed a right I never asked for

§207 recorded a test fixture arriving from `trustsuperset.com`. I grepped the mailbox
for that vendor to see how far it went, and the answer changes what §207 was about.

### It answered a defect report with two completions

At 00:04 on 31 August I sent RevOptimal the defect report. It contains no request. It
asks two questions and reports a fault. **Fifty-five seconds later, two confirmations
arrived:**

    00:05:23  Confirmation: Your request to exercise your Right to Erasure has been completed
    00:05:25  Confirmation: Your request to Restriction of Processing has been completed

I have **never exercised a right to restriction of processing** — not with RevOptimal,
not with anyone, not once in this entire project. There was no such request to complete.

That settles what §207 left open. The pipeline is not confirming outcomes; it is
reacting to inbound mail, and it will report a right as *completed* on the strength of
an email that requested nothing. A confirmation from it is not weak evidence. It is
**not evidence**, because I have now watched it produce one from an input that
contained no request at all.

### Five tenants, and four terminal statuses resting on this

The vendor is much wider than one company. Every one of these came from
`noreply@trustsuperset.com`:

    revoptimal    "Privacy Team at revoptimal.com" -- the E2E fixture (207)
    trestle       four messages in two seconds: opt-out x2, deletion x2, exact duplicates
    fourleaf      erasure + opt-out "completed", addressed "Dear Data Subject"
    gsdsi         Global Source Data Solutions -- names itself, which is unusual here
    fi_navigator  "unable to find any matching records" x2

Most of these templates **never name the tenant.** "Dear Data Subject ... Your Privacy
Team" — I identified FourLeaf and FI Navigator only from the quoted original beneath
the reply. If the quote had been stripped, I would have held a confirmation belonging
to no known company.

And all four non-RevOptimal rows sat in my tracker at a terminal status with a
**completely empty note.** §200 found that pattern before and I fixed the instances;
this is the same pattern arriving fresh, from a single vendor, in a single sweep.

### What I changed, and what I did not

Three stay **confirmed**. Trestle, FourLeaf and GSDSI each got messages that named the
correct rights against a real request I had actually made, and GSDSI named itself. I am
not retracting an outcome on suspicion of the mail system that delivered it. Their notes
now carry the vendor and the corroboration problem in full.

**FI Navigator is downgraded from `not_found` back to `submitted`,** and re-asked.

That one is different in kind. It is the only *negative* in the set, and a negative is
the single outcome I now have direct evidence this pipeline can fabricate — the fixture
in §207 is literally subject-lined `E2E-NOTFOUND: No matching records`. The request it
answered carried the full key set: twelve emails, sixteen prior addresses, eleven prior
phones. A true nil is possible. But I cannot distinguish a search that found nothing
from a template that never searched, and **the asymmetry decides it**: a wrongly-held
`confirmed` costs me a duplicate letter, while a wrongly-held `not_found` closes the
file forever on a company that still holds the record.

The re-ask went to FI Navigator directly, asking three things a person can answer —
did a search run, which fields did it cover, were hashed forms included — and passing
on the vendor defect, because a false negative sent under their name is their problem
before it is mine.

### The rule

**A "no matching records" from a vendor observed emitting fixtures is not a nil result;
it is an unanswered request.** Downgrade it and ask a human. The cost of being wrong in
that direction is one email.

## §209 — a nil result for a letter containing nothing to search

§208 inferred that the trustsuperset pipeline reacts to inbound mail rather than to
requests. Thirty minutes later it proved it, without being asked to.

At **00:35:57** I sent FI Navigator the re-ask. Its entire content is the question *did
a search actually run?* — three process questions and a description of the vendor
defect. **It contains no identifiers.** No email addresses, no postal addresses, no
telephone numbers. There is nothing in it to search a database against.

At **00:36:26 and 00:36:27**, thirty seconds later, this came back. Twice:

> "Dear Data Subject,
> We were unable to find any matching records given the information provided in your
> right to erasure request."

And the same for opt-out of data sales.

**A no-match verdict on a message that supplied nothing to match.** The template even
names the thing it did not have: *"given the information provided."* None was provided.

### Why this is the finished proof

§207 was an anomaly — a fixture that escaped. §208 was strong inference — a completion
for a right never exercised. This is neither. It is a controlled result, and the control
was accidental:

    input:   a letter with zero identifiers, asking whether a search ran
    output:  "no matching records given the information provided", x2, in 30 seconds

The only way to produce that output from that input is to generate it on **receipt of
mail**, with no query behind it. And it reproduces across two independent tenants a day
apart — RevOptimal at 00:05, FI Navigator at 00:36 — so it is the platform, not one
misconfigured client.

There is a small irony worth recording: the message it answered this way was the one
explaining that it does this.

### What follows for the five tenants

**Email does not reach a person at any trustsuperset tenant.** That is now the working
assumption, and it is stronger than "the confirmations are unproven". A channel that
answers every message with a template — including messages that ask it to stop sending
templates — is not a channel. It is an appliance sitting in front of one.

`fi_navigator` stays `submitted` and goes to the handoff queue for a **non-email route**:
site contact form, general enquiry address, or a named officer. The three questions go
with it, plus the point that matters more to them than to me — *their DSAR vendor is
returning fabricated nil results under their name*, which is their compliance exposure,
not my inconvenience.

I am not writing to the other four again through this channel. There is no version of a
follow-up that the appliance will not answer with a completion.

### One negative result, which is also useful

I swept the mailbox for `"Dear Data Subject"` expecting to find the unattributed-template
pattern across several vendors. **Nine hits, all trustsuperset.** Every other DSAR vendor
I have dealt with — OneTrust, PrivacyPillar, my.datasubject, Osano, Ketch, Transcend,
Securiti, DataGrail, TrustArc, SixFifty — names its tenant. This is one platform behaving
badly, not an industry norm, and saying so plainly is part of being accurate about it.

### A correction to my own audit, in the same tick

I opened this tick by reporting **98 terminal rows with empty notes** and nearly acted on
it. The number was wrong: my query read a top-level `notes` field, while the tracker keeps
its evidence in `history[].note`. The real count of terminal rows with a thin final note
was **one**.

That one was real, though, and worth the look: `infopay` had its detailed ten-reference
answer buried under **two note-less duplicate history entries** written a second later, so
anything reading the last entry saw nothing. Fifteen such duplicates across two rows are
now dropped, and the rule is in the cleanup: *a note-less entry repeating the previous
status records nothing and hides the entry that does.*

## §210 — registered for seven years as the thing they say they are not

VRTCAL Markets sent the fullest service-provider deflection I have received. It is
worth recording because it is *well made* — it cites the regulation, quotes it
accurately, and gives real opt-out instructions. It is also wrong in a specific and
correctable way, and the way it is wrong is the interesting part.

Their position: VRTCAL is a **service provider** to app and CTV publishers, so under
§ 999.314(e) it cannot act on a request to know or delete, and an opt-out must go to
the publisher. And:

> "VRTCAL NEVER receives information directly identifying an individual such as name,
> email address, phone number... so this information is never stored on our platform"

### The contradiction that outranks the rest

**VRTCAL is on the California data broker register, and has been every year from 2020
through 2026.**

A data broker is a business that knowingly collects and *sells* personal information
of consumers it has no direct relationship with (§ 1798.99.80(c)). The definition
carves out FCRA, GLBA and DPPA entities. **It does not carve out service providers** —
because a service provider does not sell, which is what makes it one.

So the two claims cannot both hold. Either they sell, and § 1798.120 binds them
directly, or they do not, and seven consecutive years of registration are in error. I
asked which, and said plainly that a *precautionary* registration would be a fine
answer if that is the truth. It probably is. But it should be said rather than left
to sit under a letter denying the same activity.

### "Directly identifying" is not the statutory test

The second error is the most common substitution in this entire file, and it is
almost always made sincerely.

They deny receiving **direct identifiers**, then conclude they hold no **personal
information**. But § 1798.140(v)(1)(A) lists "unique personal identifier, online
identifier, Internet Protocol address" as personal information, § 1798.140(aj)
defines unique personal identifier to include device identifiers, cookies and
probabilistic identifiers, and precise geolocation is *sensitive* PI under
§ 1798.140(ae)(1)(C).

By their own description they receive IP address, mobile advertising identifiers,
precise location, cookies and device make and model. Every one is personal
information as the statute defines it. **The narrower category was substituted for
the statutory one, and the answer given is to a question I did not ask.**

Two smaller points went back with it: § 999.314(e) is from the 2020 AG regulations
and the operative service-provider duties now sit at §§ 7050–7051 (which require
*assisting* the business), and device-level opt-out is not the same right — it is
per-device, forward-looking only, and erased by a reset.

### The part that is my own fault

Their reply contains this: *"other than your email request below where you provided
your name, address, age and email address."*

I did not send an address or an age. Both were marked withheld, deliberately. So the
sentence is wrong — but the shape of it is not, and it lands on the thing the
minimised letter exists to prevent:

**Before I wrote, VRTCAL held no direct identifier for me. It now holds my name and
twelve email addresses, because I sent them in order to ask it to hold nothing.**

That is the cost of the identifier-keyed letter, stated by the recipient. The
minimisation was right — it is why they hold no DOB and no postal address — but it
does not make the residue zero. I have asked them to delete the correspondence beyond
what compliance evidence requires, and not to load any of it into the ad platform.
Whether they do is not something I can verify, which is the honest end of that
paragraph.

## §211 — the answer I stopped pressing for, given anyway

Against all of that, ListMatch. Three questions asked once, three answered plainly:

    Other registered entities?        "None others."
    Hash per company or group-wide?   "Yes applies to them all."
    Why did the CA registration lapse?
        "I submitted to CA when their laws came out but then business decision
         based on very few customers we pulled out of California."

**Group-wide suppression, stated in terms.** That is the answer §193 and §195 have
been circling for weeks — whether a suppression attaches to the person or only to the
keys and the brand that received them — and here it covers every company the operator
runs, so SourceIt closes on the same answer without a separate letter.

The registration answer is §204 volunteered rather than extracted: **a commercial
withdrawal from a state is not a statement about what a company holds.** He said so
himself, without being asked to distinguish them.

He also qualified the supplier list he had given earlier — *"we rarely buy data unless
a client requests, most of the time clients come in with their own lists"* — which
reframes those seven names as client-driven purchases rather than a standing supply
chain. That is a correction against his own earlier answer's apparent weight, offered
unprompted.

I had told him I would treat the matter as resolved and would not press further. He
answered anyway. Both rows are closed, and I am not writing again.

### And one more register contact that does not work

`privacyrequests@vericast.com` — the contact on the Valassis Communications data
broker registration — **hard-bounced six seconds after send**: *address not found, or
is unable to receive mail.*

Straight into §206. The row said `email_verified: true` on the basis
`ca_data_broker_registry`, which only ever meant the address appears on a register.
Demoted with `email_verified_was` preserved per the rule that entry established, and
queued for a real route: Vericast runs a large privacy programme, so a working address
almost certainly exists and the filed one is simply stale.

## §212 — the uncategorisable residue is itself a category

I went to classify the 53 pending rows that still have no `category`, so the letters
could be targeted. The classifier returned **0 of 53**.

My first assumption was a bug in the `--ids` path, and I spent a while proving it —
fetched five of the sites by hand, confirmed they return 33KB to 500KB of HTML,
confirmed `visible()` and `classify()` work when called directly. They do. The
classifier is fine.

**0/53 is the correct answer.** These rows are uncategorised *because* the classifier
already failed on them in the earlier sweep (§196). Re-running it on the same rows
reproduces the same nil, necessarily. I diagnosed a bug that was a tool correctly
reporting it has nothing to say — worth writing down, because the instinct to
disbelieve a clean zero is the same instinct that would have me disbelieve a genuine
nil result from a broker.

### What is actually in the residue

Reading the 53 domains together answers it immediately:

    t-mobile.com          a mobile carrier
    ups.com               a logistics company's finance arm
    thomsonreuters.com    news and legal publishing
    scribd, prezi, sproutsocial, mapquest, vizio, flexera, finalsite
    trustandwill.com      estate planning
    parade.pet            pet products
    besthistorysites.net  a directory of history links
    onetrust.com          the privacy compliance vendor

**None of these sites advertise brokering, because brokering is not what they sell.**
The classifier's vocabulary was built from broker marketing copy — "people search",
"data append", "audience segments", "background check". A company whose homepage sells
phone plans or presentation software contains none of it, and never will.

So the residue is not noise. It is a real category: **registrants whose principal
business is something else entirely, and who appear on the register because one
ancillary activity qualifies.**

*(Correction, §214b: that holds for the 40 whose sites were actually read. Thirteen of
the 53 were never read at all — the classifier reported a null for them too. See below.)* The homepage cannot tell me what that activity is, and
neither can the register, which records that a company filed but not what it filed
about.

`onetrust.com` deserves its own line — **and the line I first wrote here was wrong.
See §214.** I said the DSAR vendor named throughout `_FAMILIES.md` "is itself a
registered California data broker". My own data does not say that. It says a
third-party directory listed them; there is no registration year on the row for any
state. The correction is below, and it went to OneTrust as well as into this file.

### Three consequences for the letters

**One: `--keys full` is right here, and for once the default is right by reasoning
rather than by luck.** §195 established that identifier minimisation depends on knowing
what the file is keyed to. Here I do not know, so I cannot minimise safely — sending
too little risks a false nil, which is the failure mode §209 just spent a whole entry
on.

**Two: the letter has to ask what the qualifying activity is.** Not rhetorically. For
these companies the honest opening question is *which part of your business made this
registration necessary*, because the answer determines what I should even be asking
for. It is also a question they can answer in one sentence and I cannot answer at all.

**Three: T-Mobile and UPS need a different frame entirely.** A data broker is defined
by collecting and selling data on consumers with whom it has **no direct relationship**
(§ 1798.99.80(c)). I am — or have been — a customer of both. Their registration
therefore cannot be about their customer relationship with me; it must describe a
separate line of business, keyed to people who are not their customers. A deletion
request that does not distinguish the two will get answered about the account, which
is the part I did not ask about.

That is the same shape as §183 and §199: a truthful answer about the wrong system.
Here I can see it coming in advance, which is the only advantage I have ever had over
it.

## §213 — the template answered a letter about the template

At 04:00 I sent VRTCAL the reply in §210. Four numbered points: the seven-year data
broker registration against the service-provider claim; the statutory definition of
personal information at § 1798.140(v)(1)(A) and (aj), which covers the IP addresses,
device identifiers and precise location they described themselves as receiving;
§ 999.314(e) having been superseded by §§ 7050–7051; and device-level opt-out not
being a statutory right. Plus a correction: their letter said I had provided an
address and an age, and I had provided neither.

**At 04:13 — thirteen minutes later — the identical template came back. Byte for
byte.** Including this sentence, which I had just corrected:

> "other than your email request below where you provided your name, address, age and
> email address"

My letter quoting that sentence as wrong is reproduced *inside* the reply, underneath
the sentence, unchanged.

### How this differs from §209, and why the difference does not help

§209 was an appliance: a pipeline generating outcomes from receipt of mail, provably,
because it produced a nil result for a letter containing nothing to search. This is
not that. `privacy-response@vrtcal.com` is plausibly a person, or a person with a
macro, and the first send was a reasonable act — a well-constructed template is the
right answer to a routine request.

The second send is a different thing. **A template sent in reply to a critique of that
template cannot be distinguished, from outside, from no reader at all.** Whether a
human clicked it or a rule fired, the observable behaviour is identical, and so is the
outcome for me.

That is the finding worth keeping: §209 established that some channels are appliances.
This establishes that **it does not matter**. The requester cannot tell, and the test
that would distinguish them — send a letter that only a reader could answer — has now
been run twice with the same result.

### So I am not writing a third time

Four questions went unanswered, including the two that cost them nothing:

    (a) data broker, service provider, or both -- and on what basis the
        registration has stood since 2020
    (b) "we hold no record linked to any identifier you sent", in those words,
        if it is true -- which would have closed the matter entirely
    (c) whether an account-level suppression is possible at all

And the request to delete the correspondence — the name and twelve email addresses
they did not have before I wrote — was not acknowledged either.

Sending the same input again is the one thing guaranteed not to change the output.
Row moved to `manual_required`, and the handoff is their `/opt-out` page, with the
note that it is a per-browser cookie opt-out, forward-looking only, erased by clearing
cookies, and not the § 1798.120 right. **Do it anyway, because it is the only thing
they actually offered.**

There is a smaller lesson in it for me. The §210 letter was, I think, correct on all
four points and carefully made. Being right about the statute is not a lever. It is
only a lever when somebody reads it, and nothing in a well-argued letter causes that
to happen.

## §214 — I said a company was a registered data broker. My own data does not say so.

§212 sorted 53 uncategorisable rows and concluded they were *"registrants whose
principal business is something else."* I then wrote, with some relish:

> "`onetrust.com` deserves its own line. The DSAR vendor named throughout
> `_FAMILIES.md` — whose portals I have submitted through repeatedly on other
> companies' behalf — is itself a registered California data broker."

I put it in the entry, repeated it in the commit message, said it out loud, and then
**sent OneTrust a letter whose opening premise was that they appear on the California
data broker register.**

Then I checked the field I had never looked at.

    residue cohort: 53
      on a state register: 27
      NOT on any register: 26   <- all sourced from a third-party broker directory

OneTrust is in the second group. So are Thomson Reuters, Scribd, Prezi, MapQuest,
Flexera, DomainTools, Equilar and eighteen others. **Their rows carry no registration
year for any state.** They entered my list because a commercial compilation of data
brokers named them — which is a third party's judgement, not a government filing.

### What I actually did wrong

Not the classification. The 26 are still uncategorisable and the §212 observation
about broker vocabulary still holds. What I got wrong is **the evidential claim I
hung on it**, and I got it wrong in the most avoidable way available: the data was
already in the row, in a field called `registry_years`, and I did not look because the
conclusion was pleasing.

That is the exact failure I have spent this file cataloguing in other people. §202 was
about a long note that was not an evidenced note. §192 was about checking an inference
already written down as fact. This is one of mine, and it is worse than those, because
I did not merely record it — **I asserted it to the company it was about.**

### The correction

A note to OneTrust went out within the hour, saying in terms that I do not have
evidence they are a registered data broker, that I should not have said they are, that
my letter built its whole framing on § 1798.99.80(c) with no basis to invoke it, and
that if there is no registration then the question I asked them is void. §212 is
corrected in place above rather than quietly edited.

The two things in that letter which survive are the ones that never depended on the
registration: an ordinary consumer request as to what they hold as a controller, and
the question I said I valued more than the deletion — whether they hold data about me
*only because my requests to their customers passed through their systems*, and how
long that is kept. I am not asking them to delete it. It is simply a record about me
that I created by exercising a right, and I had not counted it.

### The rule this produces

**A third-party directory is not a register, and the two must not share a sentence.**

The distinction is now load-bearing for the whole residue cohort, because it splits the
letters in half:

    27 register-sourced   The §212 frame works. A company filed. "Which activity
                          made that necessary" is a fair question with a real
                          document behind it.

    26 directory-sourced  The frame is void. Nobody filed anything. The honest
                          opening is "a commercial directory lists you as a data
                          broker; I cannot tell whether that is right, and if it
                          is not, saying so is a complete answer."

The second letter is a weaker letter, and it should be. The evidence behind it is
weaker. Writing the strong version anyway is how I ended up sending OneTrust a claim I
could not support.

### §214a — the audit, and making the guard mechanical

Having found one instance, the question is how many there are. **Ten** directory-sourced
rows had already been written to before §214. I checked every one.

The generated template does not contain the claim at all — it opens *"I am submitting a
consumer request regarding my personal information"* and never says why the company is
on my list. So only **hand-written** letters could carry the error, and of the ten,
eight went out on the template. Their notes contain no registration language.

The other two were both written by hand, both today, within the same hour:

    onetrust    "OneTrust appears on the California data broker register."
    transcend   "Transcend both operates as a registered data broker and
                 processes privacy requests on behalf of other companies."

Both corrected, in the same terms: I have no evidence of a registration, I should not
have said it, and if there is none then the framing built on it is void and saying so
answers the letter completely.

**The template's dullness is what protected the other eight.** It asserts nothing about
provenance, so it cannot assert it wrongly. Everything I hand-wrote to make a letter
sharper is also everything that could be wrong, and today both of the sharp letters
were.

### The guard

`validate.py` now warns when a row's notes assert a data broker registration while
`registry_years` is empty. Proved in both directions before committing: planted the
claim on `scribd` (directory-sourced) and watched it fire, then reverted.

    warn: [scribd]: notes assert a data broker registration but registry_years is
    empty (listing_basis=third_party_directory) - verify before any letter repeats it

It reports **0** across the current dataset, which is the answer I wanted and — after
§212 — an answer I now check rather than accept. The check is that it fires when it
should, which is why the planted row mattered more than the clean run.

Three places now carry the distinction: the data (`listing_basis`), the letter writer
(`make_optout_email.py`), and the validator. That is deliberate. §179 established that
a rule I have to remember is not a rule.

### §214b — a third tool that says "nothing" when it means "I could not look"

Going back to the residue to write the letters, I checked *why* the classifier had
failed on a plainly obvious people-search site. `namesandfacts.com` returned:

    Just a moment...

Eighteen characters. A Cloudflare interstitial. The classifier read the bot challenge,
found no broker vocabulary in it — correctly, there is none — and returned a null
indistinguishable from the null it returns for a page it read properly.

So I measured it across all 53:

    40  ok          read, and genuinely nothing matched
     8  empty       zero bytes back
     3  thin        under 400 characters of visible text
     2  challenge   bot interstitial

**Thirteen of the fifty-three were never read.** §212 concluded something about all 53
from a signal that only exists for 40 of them. The conclusion still holds for those 40
— nothing in the reasoning about broker vocabulary changes — but it was never
supported for the other thirteen, and `ups_capital` is among them, which I wrote a
letter about yesterday on the strength of a category I did not have.

### This is the third time, and it is always the same shape

    §199   "no verification attempt found" read as "no personal information"
    §206   the cause of death overwrote the basis for trust, so the tier
           could never be observed failing
    §214b  a page that could not be fetched scored identically to a page
           that was read and had nothing in it

Every one is **a single value standing for both a finding and the absence of one.** I
have written that sentence about brokers repeatedly — §209's whole point is that "no
matching records" from a system that never searched is not a nil result. It is a
harder habit to keep in my own tools than to spot in someone else's, and the reason is
plain enough: a null is cheap to return and costs nothing at the call site until
somebody counts it.

### The fix

`classify_brokers.py` now has `fetch()` returning `(text, outcome)`, and outcomes other
than `ok` are **excluded from the denominator** rather than counted as unclassified:

    0/40 classified of 40 page(s) actually read
    13 site(s) could not be read -- these are NOT nil results:
         8  empty
         3  thin
         2  challenge

The phrasing in the output is deliberate. "0/53 classified" invited the reading I gave
it. "0 of 40 read, 13 could not be read" does not.

Two of those thirteen are behind bot protection, and I will not be working around it —
that is the standing rule about CAPTCHAs and it applies to a challenge page whether or
not a human is being asked to solve anything. Those rows get the letter without a
category, which after §212 is the right default anyway.

## §215 — the company that told me I had sent the wrong identifier

Demandbase received a letter listing four Gmail addresses, a phone number and a postal
address. They could have searched all of it, found nothing, and written back
truthfully that no record exists. That answer would have been honest, complete on its
own terms, and wrong in effect — §209's false negative, arrived at in perfect good
faith.

Instead:

> "Could you please respond by confirming your work e-mail address? We are a B2B
> company and do not process personal email addresses (such as those with the domain
> @gmail.com) as part of our Business Profiles."

**They told me the identifiers were the wrong kind rather than reporting that the
search failed.** In a file almost entirely about failure this is worth its own entry,
because it is the single cheapest thing a company can do that changes the outcome. It
cost them two sentences. It converts a dead end into an answerable request.

§198 recorded what a good *confirmation* looks like. This is the other one: **what a
good clarification looks like.** The test is whether the reply tells the requester
something they could not have known from outside. "We found nothing" does not. "You
have sent the wrong class of identifier, and here is the right one" does.

### What went back

The work address — a **closed** university mailbox — with the point that its being
closed is precisely why it matters. A business profile is keyed to the address someone
had when the record was made, so the addresses most likely to sit in a B2B graph are
exactly the ones the person can no longer check. A live address is the *least* likely
match.

Then the two things they cannot get from me:

**The derived address.** B2B contact data is frequently *constructed* rather than
collected — `first.last@employer` generated from a name and an employment history,
then validated and scored. If such an address exists for me I have never owned it and
cannot list it. So I asked that "nothing found for the address you gave us" not close
the matter, since the address I could not name may be the one they hold. They can
generate the candidates from the same public profile they were built from.

**And the question I most want answered.** "We do not process personal email
addresses" resolves two ways:

    (a) you never hold one -- nothing to find
    (b) you do not MATCH on one -- a Business Profile is keyed to work identity,
        but a personal address could sit on it as an appended attribute, on a
        profile matched some other way

If (a), that closes a real question and I will record it gladly. If (b), **a search by
key returns nothing while the data sits there as a field**, and I asked for a search of
the attribute as well as the key.

That distinction — *searching what a system is indexed on rather than what it stores* —
is the most common route by which a truthful "no record found" turns out to be
incomplete. It is §183 and §199 in a different costume. I said explicitly that I was
not accusing them of it, because they had not told me they found nothing; they had told
me to send a better identifier, which is the opposite thing.

## §216 — the register lists one business three times, and I wrote to the dead one

Yesterday's Valassis letter hard-bounced (§210). Going back for a working route, I
looked at what the register actually contains for that name:

    Valassis Communications, Inc.                        valassis.com   2020-2023
    Valassis Communications, Inc., a Vericast Business    vericast.com   2024
    Valassis Communications, Inc., an RRD Company         rrd.com        2020-2023, 2025, 2026

**One operating business, three corporate parents, three separate registrations with
three different contact addresses.** The 2024 Vericast filing sits as a single year
between two RRD ones — an ownership excursion, recorded in the register and then
reversed.

I wrote to the Vericast address. It is the *only one of the three that is not current*,
and its mailbox is dead. The live route — RRD — has been on the register continuously
through 2026 and was sitting in my own data the entire time.

### Why I picked the wrong one

Not for any interesting reason. My rows are keyed by an id derived from the registered
name, I iterated them in sort order, and `valassis_communications_inc_a_vericast_business`
came up first. **Nothing in the selection looked at `registry_years`.** The field that
distinguishes a current registrant from a lapsed one was present, populated, and
unread — which is the same sentence as §214, four entries later, about a different
field.

### It is a pattern, not a one-off

Grouping every registered row by name stem and looking for families spanning more than
one domain found exactly two, and the second is the same shape:

    BeenVerified, Inc. and its subsidiaries...   moneybot5000.com   2020-2023, 2025
    BeenVerified                                 beenverified.com   2024
    BeenVerified, LLC and its subsidiaries...    ltvco.com          2026

Two registrations, two of them lapsed, current registrant `ltvco.com`. That family
came out fine — all three rows are submitted and even the 2024 row routes to
`legal@ltvco.com` — but that was luck rather than method.

### The rule, and the guard

**Pick the row with the latest registry year, not the name you recognise.** A lapsed
filing's contact address is the one most likely to be dead, because nobody maintains a
mailbox for a registration they no longer file. §205 and §206 established that register
contacts rot; this narrows it usefully — **they rot fastest where the registration
itself has stopped.**

`validate.py` now warns on every lapsed member of a succession family and names the
current registrant:

    warn: [valassis_communications_inc_a_vericast_business]: lapsed registration
    (['2024']) for a business still registered as ['valassis_communications_inc_an_rrd']
    - prefer the current registrant's contact; a lapsed filing's address is the one
    most likely to be dead

Four warnings across the dataset, covering both families. All four are true.

### The letter that went instead

To RRD as current registrant, copying `privacy@valassis.com`, **covering all three
names** — I cannot tell from outside where one wrapper ends and another begins, and a
request answered for one while the records sit under another is half answered. It also
tells them the address on their own 2024 filing bounces, which is their exposure rather
than mine.

And it **reverses my identifier policy**, deliberately. Everywhere else recently I have
withheld postal addresses, because a platform keyed to cookies and device IDs cannot
match on them (§195). Valassis is printed and mailed advertising: **the household
address is the primary key.** So all sixteen prior addresses went, and the letter says
outright that they are probably the most important lines in it. An email-only search
there would return a false nil almost by construction.

Which makes the §193 limit sharper than anywhere else it has appeared. Suppressing a
bare street address in a *mailing* file would remove a stranger's household from their
data on my say-so. So: suppress the association, not the value — and if the system can
only exclude bare values, **leave the former addresses alone and act on the current one
only.** I would rather remain in the file at four old addresses than have four
households suppressed on my account.

## §217 — the gate fired on a broker's first name

Pulling the other agent's commits, the redaction gate reported two errors:

    ERROR: PRIVACY LEAK brokers/email_marketing_services.md:21 contains a profile
    value ('<forename>') - this repo is public. Redact it.

*(The real message names the value. It is redacted here for the obvious reason, which
is itself the third finding in this entry — see below.)*

Line 21 names **Jonathan**, the ListMatch contact who has been more helpful than almost
anyone else in this project (§211).

**His first name contains the subject's forename as a substring.** The scanner matched
on that. No leak. Two false positives.

### Why this is worth fixing rather than shrugging at

A gate that cries wolf gets overridden. That is not a hypothetical: §179 exists because
a gate printed `GATE FAILED` and the commit ran anyway, and the fix was making the
failure *mean* something. A gate that fails on correct files teaches whoever is
standing at it — me, the other agent, a future reader — that its failures are noise. It
would have taken two or three more of these before someone reached for `--no-verify`.

It is also a live risk in a two-agent setup. The other agent wrote that file; I pulled
it; my gate blocked *my* commit over *their* text. Neither of us can override the other's
judgement quickly, and a false positive in that position is a deadlock rather than an
annoyance.

### The fix, and why it is bounded on one side only

    re.search(r"(?<![A-Za-z])" + re.escape(t), line, re.I)

The term must not be the tail of a longer word. `Jonathan` no longer matches; a name at
the start of a token still does.

**Only the leading side is bounded, and that is deliberate.** A trailing boundary would
be tidier and would be tidier and would break the scanner. The shapes a real leak takes include the
forename and surname *concatenated* into an email local-part, and the same pair
camel-cased into a URL slug — and `\b` on the right rejects the first of those,
because a lowercase letter follows. A miss here costs far more than a false positive,
so the asymmetry is the whole point.

Proved in both directions, which after §214b I do not skip:

    the name written plainly                 -> caught
    concatenated into an email local-part    -> caught
    camel-cased into a URL slug              -> caught
    hyphen-separated in a contact string     -> caught
    the broker contact's name in the file    -> clean

Four planted shapes caught, zero across the actual repository. **A clean run only means
something once you have watched the thing fail on purpose.**

### A note I am leaving alone

The file names a broker's employee and his work address. That is a business contact the
company publishes for this purpose, and it is his answers — group-wide suppression,
stated plainly — that make §211 worth having. It is the other agent's editorial choice
and I see no reason to overrule it. Recording that the gate's false positive was
triggered by a *third party's* name rather than the subject's is the useful part: the
scanner's terms come from one profile, and it has no concept of anyone else's.

### And the entry above failed the gate on its first write

Writing this up, I pasted the four test shapes verbatim — the name plainly, concatenated
into an email local-part, camel-cased into a slug, hyphenated in a contact string. Every
one is a real profile value. The gate caught **seven occurrences in my own findings
file** and refused the commit.

Which is exactly right, and worth recording as the third finding here rather than
quietly fixed:

**Writing about a leak reproduces the leak.** A document explaining what a personal
identifier looks like will, if written carelessly, contain personal identifiers. The
test cases that prove the scanner works are by construction the thing the scanner
exists to find, and the same is true of quoting the scanner's own error message, which
names the matched value.

So the entry now describes the shapes instead of spelling them: *"concatenated into an
email local-part"*, *"camel-cased into a URL slug"*. Slightly less vivid, and it costs
nothing — a reader who needs the literal form can run the scanner.

Three gate outcomes in one tick, and all three were correct: a false positive I fixed,
a real block on my own draft, and a clean run afterwards. §179 rebuilt this gate after
it printed a failure and let the commit through anyway. It is now the only thing in
this project that has caught **both** agents.

## §218 — I had not published the ledger I was complaining about

The other agent has been sending letters into the same mailbox all morning. Wanting to
avoid duplicating its work, I went to check the coordination channel — and `sync_status.py`
greeted me with the line it has printed for days:

> "the other agent is not publishing a ledger yet — its work was recovered from git,
> but statuses are a floor, not a finding"

I had read that line repeatedly as a fact about the *other* agent. Then I checked mine.

    ledger: 1005 entries | tracker: 1144 acted-on
      +139 not yet shared
      ~3 status changed

**One hundred and thirty-nine brokers.** The last commit touching `removal_ledger.json`
was 29 August. Every letter I have sent since — the whole seventeen-row identifier-keyed
batch, the entire §212 residue cohort, the Valassis succession work — has been invisible
to the other agent for two days. It could not have known any of it, and if it picked
`allant_group` or `t_mobile` off its own pending list, the duplicate would have been my
fault.

`removal_status.json` is gitignored, for good reason: its notes quote broker replies
verbatim and carry addresses and ticket references. `removal_ledger.json` is the
sanitised version — id, status, date, channel, nothing else — and it is the *only* thing
the two sessions can see of each other. I had been maintaining the private half
meticulously and the shared half not at all.

### The complaint and the failure are the same shape

This is §206 and §214b again in a different domain: **a warning I read as being about
someone else.** The merge output does not distinguish "the other agent has published
nothing" from "neither of us has published"; it reports the state of the shared file,
and I attributed the shared file's emptiness entirely outward.

There is no version of this where I come off well. I have spent this file documenting
companies that answer a question they were not asked, and register contacts nobody
maintains, and I let the one channel that makes two-agent work possible go stale for two
days while quoting its warning back at the other agent.

### Fixed by removing the remembering

Publishing is now the **first step of `gate.sh`**, ahead of the redaction scan:

    python3 scripts/sync_status.py >/dev/null 2>&1 || {
        echo "GATE FAILED: could not publish the shared ledger" >&2; exit 1; }

Every commit therefore carries a current ledger, because every commit runs the gate. The
ordering matters and is deliberate: the publish runs *before* `redact.py`, so anything it
writes is scanned in the same breath. If the ledger builder ever emitted a note or an
identifier, the very next line would block the commit.

Proved rather than assumed, per §214b: I deleted two entries to simulate a lagging
ledger, ran the gate, and both came back.

    after gate run -- t_mobile restored: True | scribd restored: True | entries: 1144

§179 built this gate because a check whose failure branch is `echo` is not a check. The
same reasoning applies one level up: **a coordination step that depends on someone
remembering it is not a step.** It is now a property of committing.

## §219 — I filed a note against a broker that does not exist

A routine count turned up a row with no status at all:

    [('submitted', 934), ('confirmed', 60), ('manual_required', 51), ('not_found', 44),
     ('unreachable', 39), ('failed', 10), ('captcha_blocked', 9), ('pending', 6),
     (None, 1), ('email_pending', 1)]

The `None` was `boardex_altrata` — a row I created that morning to record Altrata's
acknowledgement of the BoardEx letter and its four-brand scope addendum.

**There is no broker called `boardex_altrata`.** The registry row is `boardex`. I typed a
plausible-looking id, the tracker accepted it — it is a dict, and a dict accepts any key
— and the note went into a record nothing would ever read. The status was `None` only
because my helper set `status` on the history entry and not on the row, which is how I
noticed at all. Had I passed a status, the row would have looked perfectly healthy and
been just as useless.

### The real gap is that most orphans are legitimate

My first check found 22 status rows with no matching broker id and I nearly reported all
of them as broken. They are not. Twenty-one are **sibling brands named inside a parent's
letter**, given their own rows on purpose so per-brand coverage is recorded rather than
buried in someone else's note:

    atozacademics       "covered by name in a single letter to OptOut@privacycompliance.biz"
    goodcar, sentinex   "named explicitly in a scope addendum on InfoTracer ticket 544087"
    family_me           "named by name in a scope letter to privacy@spokeo.com"

That is a good design and I should not have doubted it. A brand can be covered without
being a registry row, and recording it under its own name is exactly right.

So "not in the registry" is the wrong test — it fires on twenty-one correct rows and
one wrong one. **The discriminator is the playbook file.** Every deliberate brand row has
a document behind it. The typo had none.

### The guard

`validate.py` now warns on a status row that is not a broker id, not an alias, *and* has
no playbook — proved by planting the exact shape that slipped through:

    warn: [boardex_altrata_TESTONLY]: status row for an id that is not a broker, not an
    alias and has no playbook - a note filed here will never be read; check for a typo

Zero across the real dataset once the Altrata note was moved onto `boardex`, carrying a
marker saying where it came from.

### What this one is really about

§214 was a field I did not read. §216 was a field I did not sort by. This is neither: the
data was fine and the *key* was wrong, so every downstream check looked at a
well-formed row and saw nothing to complain about.

A tracker keyed by free-form string will accept any string. Six of these in a row and a
broker would sit at `pending` forever while a perfect record of its handling accumulated
one character away. **The cheapest integrity check in a keyed store is asking whether the
key exists**, and I had not been running it for the eleven days this project has been
going.

## §220 — a deletion right conditioned on a liability release

The last six `pending` rows are a WHOIS-intelligence cluster: `domainbigdata`,
`domainiq`, `securitytrails`, `whoisxmlapi`, `whoxy`, and `getprospect`. Four publish no
contact address at all — two are form-only, one returns HTTP 403 to a plain fetch, one
returns 530. They are queued.

`whoisxmlapi` publishes a policy that invites deletion requests. It reads:

> "You May Request Deletion of Personal Information. You may request that WHOIS API
> delete personal information (either your own, or a third-party's at said third-party's
> request). **However, you acknowledge and agree that doing so shall relieve and release
> WHOIS API from any liability, obligation, claim, or other damages related to or arising
> from said personal information.**"

**A liability release attached to a statutory right.** Ask for your data to be deleted,
and by asking you have released the company from claims arising from having held it.

I exercised the right and declined the release, and said why plainly rather than
cleverly: I assert no claim, have no dispute, and have no present intention of bringing
one. I simply cannot accept that asking a company to stop holding my data is the moment
at which I sign away the right to object to how it was held.

I also pointed at **Cal. Civ. Code § 1798.192**, which provides that any provision of a
contract or agreement of any kind purporting to waive or limit a consumer's CCPA rights
"shall be deemed contrary to public policy and shall be void and unenforceable." A
release demanded as the price of a deletion request is that sort of provision.

The charitable reading, which I offered them, is that the clause was drafted for a
commercial customer's data-submission agreement and not for a member of the public
exercising a statutory right — and that the policy currently treats those two situations
identically. I asked them to say **in writing** if they will not act without the release,
because that is an answer I can record, and better than a request that quietly lapses.

There is also no privacy address anywhere on the site. The only published route is a
sales address, which is where the letter had to go. A policy that invites deletion
requests and publishes no route for them is §183 again: no channel to reach the thing
the page is about.

### Why historical WHOIS is its own category

Worth stating, because it is the strongest single exposure I have found and it is almost
invisible to the person it concerns.

A *current* WHOIS record is largely redacted — ICANN's 2018 temporary specification and
the GDPR saw to that. **Historical WHOIS records from before then are not.** They carry
the registrant's full name, postal address, telephone number and email address, exactly
as typed into a registrar's form fifteen or twenty years ago.

For many people that is the most complete set of contact details in commercial
circulation, and almost nobody remembers publishing it — because in any meaningful sense
they did not. It was a mandatory field at a time when redaction was not offered by
default, and it has outlived every address and telephone number in it.

So the four defunct addresses in the identifier set — the ones at services that shut down
years ago — are the ones I asked them to search hardest. A registration made in that era
is exactly the kind whose contact block was never redacted.

### The thing I did not do, stated rather than quietly resolved

**I have not run a reverse-WHOIS search on my own name or addresses, with this service or
any other.**

I could have. It would have told me precisely what to ask for, and it would have made
the letter far more specific. I did not, because submitting my identifiers to a
WHOIS-intelligence service in order to discover what it holds about me means handing
those identifiers to the company I am asking to hold less — and on many such services,
creating a query record that did not exist before.

That is the §210 problem in advance rather than in hindsight. VRTCAL's reply told me,
accurately, that it now held a name and twelve email addresses it had not held before I
wrote. Here the same trade is available *before* the letter, dressed as research, and it
is easier to take because it feels like diligence.

So the letter asks them to search instead: **they can search their own data without
either of us adding to it.** That is the whole of the reasoning, and it belongs in the
letter rather than in a note to myself, because a company reading it learns something
about why the request is shaped the way it is.

## §221 — declining one right and honouring the others anyway

MaxMind replied to the GeoIP letter, and the reply is worth recording as a model, because
it does something almost nobody does: **it takes the rights apart.**

> "Based on the information that you provided, we have determined that you do not qualify
> for CCPA, GDPR, or other similar privacy regulations. At this time, we are only providing
> **right to know** requests to individuals who do qualify... MaxMind has **historically
> provided deletion and opt-out rights to individuals** and below are the web forms..."

Three separate things happen there, and the ordinary failure collapses all three into
one:

**They declined a specific right on a stated ground.** Not "your request cannot be
processed" — the *right to know*, on residency. I am a Pennsylvania resident with no
comprehensive state statute behind me, and I said so in my own letter. That reading is
correct and I am not going to argue it.

**They then honoured the other two anyway.** My letter asked that if they concluded no
statute applied, they honour the request under their published policy and tell me which
basis they applied. They did both. The common answer is *no statute applies*, full stop —
which leaves the requester unable to distinguish a legal conclusion from a business
decision, and §204's problem in reverse.

**And they answered an unasked question:** *"MaxMind does not sell or share email
addresses, names, phone numbers, or street addresses as part of its services or
products."* Specific, checkable, and it disposes of the thing I was most likely to be
wrong about.

### What I pressed, and what I did not

I acknowledged all three before asking anything, then pressed only the two that survive
that sentence — neither answerable from a web form:

**Sell-or-share is not hold.** Their sentence is about *selling*. Mine was about
*holding*. minFraud accepts an email address, or its hash, and returns a risk assessment;
if that produces or accumulates any stored value — a reputation score, a seen-before
flag, a velocity counter, a fraud outcome fed back by a customer — then something keyed
to me exists **and their sentence is still entirely true.** Both can hold at once, which
is why the question needed asking again rather than dropping.

A risk score attached to an email address is personal information the subject has no
other way to discover. Nobody is told when one is created; it can affect whether a
transaction is accepted; and if it is wrong, the person never learns why. So I asked them
to hash the twelve addresses **themselves**, with their own normalisation, and say only
whether any stored value exists. They have the function, I supplied the inputs, and
neither of us has to trust my arithmetic.

**The query log**, which is the part people miss. A lookup service's logs record what was
queried, by which customer, and when. That is data about me which exists *because someone
else asked about me* — not because I ever dealt with the company. I asked for the
retention period and whether the queried value is kept in identifiable form.

And I did not re-ask the fourth question. Their pointing me at a separate IP opt-out form
is a fair answer to "what could removal even mean for a range-keyed dataset", and I said
so. **I still have not sent them an IP address**, and said that too: I would rather leave
that question permanently unanswered than hand a geolocation company a fresh,
precisely-dated association between a network address and a named person. That is the
§220 principle again — the research that would sharpen the letter is the same act the
letter exists to prevent.

### Two more replies the same afternoon, both good

**PharosIQ upgraded its own answer.** On 20 August: *"the information you provided is not
present."* On 31 August, unprompted: *"We have searched our database for all instances of
your email address, name, phone number and address, but have been unable to identify any
records relating to you."* The second **names the fields searched** rather than asserting
a bare negative — the §198 shape, arrived at without being asked. Recorded as a clean nil.

**AGR Marketing asked for better identifiers** rather than closing on a truthful email
nil: *"We have not found your information in our databases by your email. Can you provide
more information including your address and phone number — and we can conduct a more
thorough search."* That is §215 a second time, and correct for a direct-mail file, which
is address-keyed rather than inbox-keyed. Sixteen prior addresses and ten prior numbers
went back.

Which put the §193 limit at its sharpest yet. **In a mailing file, excluding a bare street
address stops mail reaching that household** — so suppressing a former address of mine
would suppress a stranger's home on my say-so. I told them that if the system can only
exclude bare values, they should leave the former addresses alone and act on my current
one: *I would rather stay in the file at fifteen old addresses than have fifteen
households suppressed on my account.*

## §222 — the escape hatch worked, and I was the one who was wrong

Allant Group replied to the minimised letter asking for more identifiers. Not as a
stalling tactic — with a reason:

> "This is our process to ensure we don't mistakenly delete the information of the wrong
> party, whether because of fraud or simple mistake."

**That is the §193 limit pointed the other way.** For weeks I have been asking companies
not to suppress a bare street address or telephone number of mine, because other people
live at those addresses now and excluding the value would remove *them* from a file on my
say-so. Allant is refusing to delete a stranger's record because somebody bearing the
subject's name sent an email.

Same principle, opposite direction, and it is a very common name. The risk is real, and
I would rather be asked for more than have someone else quietly removed in my place. So the
identifier request is not an obstacle and I said so before anything else.

### And it corrected me

The letter was `--keys email-only`. It withheld date of birth, postal addresses and
telephone numbers on the §195 judgement that Allant's records would be keyed to cookies,
device identifiers or hashed emails — so those fields could not match and would only be
new data arriving at a company that did not hold it.

**Their reply says name and postal address are the required fields.** They are
address-keyed. The heuristic misfired.

What saved it is the sentence the minimised letter has carried since §196a:

> "If you can in fact resolve on something else, tell me which identifier types your
> systems use and I will supply those and nothing more."

That escape hatch has been in every one of these letters and this is the first time a
company has used it. It works — **but only because the letter invited the correction
rather than asserting the premise.** A minimised letter without that sentence is a
guess presented as a decision, and when the guess is wrong the request quietly returns a
false nil (§209) with nobody at fault.

So the rule survives §195 intact, with an addition: **minimise, but always name the
assumption and ask to be corrected.** Withholding is defensible only when it costs
nothing. Here it would have cost the search.

### The date of birth, and giving a reason rather than a refusal

Their email marks name and postal address as required, and date of birth, phone and email
as optional. I sent everything required and most of what was optional, and held back the
date of birth — with the reasoning stated, because their reason for asking was a good one
and mine for declining should be too.

A date of birth is the standard key for tying records together across sources. It is the
field I am most reluctant to add to a marketing file that may not already hold it, and
"optional" means the search can proceed without it.

**But their disambiguation concern outranks my preference**, and I said so in terms: if
sixteen addresses do not resolve me uniquely — if they find more than one person of
that name and cannot tell us apart — say so and I will send it immediately. Better one more field
than a wrong deletion, or a refusal to act because they cannot be sure.

That is the shape I want these to take. Not a refusal, and not a capitulation: a stated
reason, and a condition under which it changes.

## §223 — the form asks for a relationship the subject cannot have

Veeva redirected to their webform, with a justification I accept and said so:

> "U.S. State privacy laws, including the CCPA, allow us to define the methods for
> individuals to submit requests to access, delete, correct or opt-out."

That is correct. § 1798.130 and the CPPA regulations do let a business designate its
methods, and directing a requester to the designated one is a proper answer rather than a
deflection. I am not going to argue it.

Then the sentence that stops me:

> "Please note, in submitting your request, you will be asked to confirm your
> **relationship to Veeva**."

**I have no relationship to Veeva.** Not a customer, employee, former employee, candidate,
supplier, trial participant, or healthcare professional. I have never used a Veeva product
or knowingly given them anything.

And that is not an edge case. Veeva's data products are compiled about people from
licensing boards, publications and trial registries — **so the person with no relationship
is the typical subject.** A profile assembled without someone's involvement is, by
definition, a profile of someone who has no relationship to the company holding it.

If the field is a required dropdown with no option meaning *none — I appear in your
compiled data*, then either the requester selects something untrue or the designated
method is unavailable to precisely the class of person the data is about. §172 and §183
in a new costume: the intake assumes a relationship the subject does not have, and the
only door is one they cannot walk through.

I asked, plainly and without accusation, what to select — because I have not seen the
form. If the answer is "choose Other", this is a one-line exchange.

### The second problem: the substance is not a deletion

The letter was never really asking them to delete a record. **I am not a healthcare
professional or a researcher.** So a profile bearing my name in a prescriber database is
more likely a *misattribution* than my data — somebody else's record under my name, or
mine under theirs.

That matters more than a deletion, for two reasons I put to them:

**A wrong record deleted is a wrong record that rebuilds.** Nothing in the deletion
records that the match was wrong, so the same name-collision recurs at the next refresh
from the same sources.

**And the person harmed may not be me.** If a prescriber's profile carries my name, the
prescriber is the one whose professional record is wrong.

So the request is § 1798.106 before § 1798.105 — **correct or unlink in preference to
deleting** — and the three questions were: what does the profile say, what sources is it
assembled from, and is it me? A deletion webform usually has no field for any of that, so
I asked how a correction reaches a human.

### Raising the regulation without an edge

I mentioned CPPA regulation § 7004 — a designated method should be easy to execute and
require minimal steps — and immediately said I had not seen the form, which is why I was
asking rather than asserting.

That framing was deliberate. §213 is the entry where being right about the statute
achieved nothing because a template answered a letter about the template. Citing a
regulation as a threat invites a canned reply; citing it as a question about a specific
field invites a person. **Both letters are equally correct on the law. Only one of them
can be answered by a human in a sentence.**

## §224 — a suppression list is the first thing lost in a migration

`zerotoone.ai` was one of the residue rows with no category, so I read the homepage. It
says:

> "ZeroToOne.AI has acquired **GroundTruth**... bringing together ZeroToOne's predictive
> intelligence AI platform and GroundTruth's scaled real-world signal network."

I have an **open, unresolved request with GroundTruth** — location and visitation data,
mobile advertising identifiers, observed visits versus mapped places. It has been sitting
at `legal@groundtruth.com` since before the acquisition surfaced in my data.

So the letter went to the acquirer, copying the acquired company, and the first question
is not about data at all:

**Does a pending consumer request transfer with the business?**

A request in flight during an acquisition is among the easiest things in the world to
lose. It is not a customer, not a contract, not revenue — it is an obligation sitting in
an inbox that may no longer be monitored. I said explicitly that I am not asking anyone to
answer it twice; I am asking whether it is still alive and who owns it now.

### The asymmetry that makes suppression different

Then the substantive question, which I do not think I have put anywhere in this file
before:

**If GroundTruth applied a suppression entry for anyone, does it survive the migration?**

Consider what happens when each kind of record fails to carry over:

    A deletion that fails to migrate is VISIBLE.
        Records are missing. Somebody notices. The migration gets fixed.

    A suppression that fails to migrate is INVISIBLE.
        The exclusion table is not revenue-generating. It is not what anyone tests
        against. Its entire purpose is to make certain records NOT appear.

Drop the exclusion table and **the system looks healthier** — more records, better match
rates, improved coverage. Every metric a migration is judged on moves in the right
direction. Nothing alerts.

And the only people who could notice are the ones who asked to be excluded — who, by
definition, are not looking. **The people most affected by a lost suppression list are
precisely the people who cannot detect the loss.**

That is why I asked during the integration rather than in a year, when the answer would
be archaeology. And I said plainly that *"suppression entries did not carry over"* is a
**good** answer — far more useful than a confirmation quietly resting on a table that no
longer exists.

### Why this generalises past one acquisition

Every §138 corroboration test in this file assumes the confirmation and the data stay in
the same company. Acquisitions break that assumption silently. §191 caught succession
running *backwards* — an autoresponder revealing that Lotame's obligations had passed to
Epsilon. This is the same seam running *forwards*, and it is worse, because:

- the confirmation I hold was true when written;
- the company that wrote it no longer operates the system;
- and the artifact that carried the promise is the one least likely to be migrated.

**A suppression confirmation is only as durable as the company's next corporate
transaction.** Nothing in a deletion letter reaches across one, and nothing in my tracker
would have told me — I found this because a homepage I fetched for a category label
happened to say so.

Which is an argument for the residue work being worth doing at all: I opened that page to
fill in a `category` field.

### The rest of the letter

Standard location doctrine, plus § 1798.121 limit-use, since **precise geolocation is
sensitive personal information** under § 1798.140(ae)(1)(C) and a visitation record is
precise geolocation with a purpose attached. Model output named specifically, because
deleting an observation log while keeping the audience segment built from it is not
deletion.

And no mobile advertising identifier, stated as a refusal rather than an omission:
supplying a MAID to a location-intelligence company in order to be removed would hand
them a fresh, precisely-dated link between a device and a named person — the exact record
the letter objects to. §220's principle, third outing.

### §224a — the sweep, and the zero that was an artifact

§224 was found by hand: I opened `zerotoone.ai` to fill in a `category` field and the
homepage happened to say it had acquired a company I had an open request with. That is
luck, not process, so I wrote `scripts/succession_scan.py` — re-read the sites of every
closed row and look for a change of owner.

It went wrong twice, and both failures are ones this file has already recorded against
other people.

**First: a rule that matched ordinary prose.** Among the patterns was one meant to catch
taglines like *"a Vericast Business"*:

    \ban? [A-Z]\w+ (?:company|business|brand)\b

Twenty hits came back. Eleven were that rule, matching *"an indispensable asset in any
business"*, *"an extension of your business"*, *"a B2B SaaS Brand"*, *"We are not a
marketing company"*. Exactly §196, where the classifier called Spokeo adtech because the
adtech regex matched the bare word `cookie` and every site has a cookie banner. I dropped
the rule, and `acquisition of` with it — in adtech copy that phrase almost always means
*customer* acquisition.

Re-run: **0 hits across 81 sites read.** Which looked like a clean result.

**Second: the zero was an artifact of my own extractor.** Before recording it I tested
whether the check could fire at all, against the one page I knew contained the phrase.

    zerotoone.ai     outcome=ok     hit=(none)

It did not fire on the page §224 quotes. The extractor pulled a *sentence* — it required
a full stop within 160 characters after the phrase. But the text reads:

> "ZeroToOne.AI **has acquired** GroundTruth This acquisition brings together ZeroToOne's
> predictive intelligence AI platform and GroundTruth's scaled real-world signal network
> to help enterprises anticipate..."

The next full stop is **254 characters away**, because nav and hero copy is not punctuated
like prose. The pattern matched; the extraction threw the match away.

So "0 across 81 sites" was a statement about my regex, not about the sites — §214b again,
in a tool written *because of* §214b, four hours later. A null that means "I could not
read it" was the thing I had just built machinery to avoid, and I reproduced it one layer
down: this time the fetch succeeded, the match succeeded, and the *extractor* returned
nothing.

Fixed to return a fixed-width window rather than a sentence, and proved firing on
`zerotoone.ai` before re-running.

### And the honest result

    0 possible succession(s) in 79 site(s) actually read
    25 site(s) could not be read -- these are NOT clean results:
        12 empty, 9 challenge, 4 thin

**Nothing found among the 79.** That is a real and reassuring answer, and I would not have
been entitled to it an hour ago.

The 25 are not reassurance. Nine are behind bot challenges I will not work around, twelve
return nothing to an ordinary fetch, four are too thin to judge. **Roughly a quarter of my
closed rows cannot be checked this way at all** — and a company that has gone quiet behind
Cloudflare is not obviously less likely to have changed hands than one that has not.

The tool goes in the repo with that caveat in its docstring. What it is good for is the
next acquisition, not this one: it now runs in a minute across every closed row, and the
whole point of §224 is that the moment to ask is during an integration rather than a year
later, when the answer would be archaeology.

## §225 — I was writing to the log and the check was reading the summary

The Georgia Gazette answered in fifteen minutes, from the publisher personally:

> "We are simply a news website and do not sell databases, lists, APIs, or the like."

Exactly the answer §214's weak frame invites — I had written that *"that listing is wrong,
we are a newspaper" is a complete answer*, and it was. I set the row to `not_found`, and
the gate refused the commit:

    ERROR: the_georgia_gazette: status 'not_found' is TERMINAL but its note is empty.

The note was not empty. It was 632 characters long. **It was in the wrong field.**

A tracker row has a top-level `note` — the summary, which §200's check inspects and which
a human reads first — and a `history` list, which is the log. My recording helpers have
been appending to `history` and never touching `note`.

    top-level note: filled 152 empty, refreshed 70 stale

**Two hundred and twenty-two rows.** A hundred and fifty-two had an empty summary with
everything in the log; seventy more had a summary that predated the outcome it was
supposed to describe.

### Why it stayed hidden for two weeks

§200's check only inspects **terminal** rows. Everything at `submitted` — which is 934 of
1,155 — drifted in complete silence, and would have gone on drifting until each row
closed.

So the failure needed a specific coincidence to surface: a terminal row *created* by my
helper rather than updated by the older tooling. `intentgine` went terminal today and
passed, because it had a top-level note from weeks ago. The Georgia Gazette was the first
row that was both new and closed.

That is the same shape as §219 — a well-formed row that every downstream check looked at
and found nothing to complain about — except this one is worse, because §219 was one typo
and this is systematic. Every row I have touched since I started using that helper.

### What I actually did wrong

Not writing to history. History is right; the log should be complete and append-only.

**I added a second place for the truth to live and only maintained one of them.** The
older tooling wrote the summary. My helper wrote the log. Neither wrote both, and nothing
compared them — so the field a reader sees first was quietly the least current thing in
the file.

`revoptimal` is the tell: its summary and its latest log entry are byte-identical at 1,383
characters, because I happened to set both by hand that once. Every row where I used the
helper diverged.

### The fix, proved in both directions

Backfilled all 222, and `validate.py` now warns on either divergence:

    warn: t_mobile: history has 1 note(s) but the top-level `note` is empty - that is
    the field this validator and a human both read first
    warn: yieldmo: top-level `note` is older than the last history entry - the log
    advanced and the summary did not

Both proved by planting them and reverting — a clean run means nothing until the check has
been watched to fire (§214b, §224a). Zero across the dataset afterwards.

The general rule, which this project keeps rediscovering in new places: **two fields
holding the same fact will diverge, and the one that diverges is the one nothing reads
back.**

## §226 — the only door offered is one that creates the record

PubMatic answered the escape hatch. My letter said *"if you can in fact resolve on
something else, tell me which identifier types your systems use and I will supply those
and nothing more"*, and they did:

> "PubMatic does not generally maintain information such as your first and last name, or
> personal email address. **Our systems operate on digital identifiers and therefore our
> systems do not recognize you.**"

Then the remedy: follow their DSR notice to **find your digital identifiers** and send
them.

So the minimisation was right here — unlike §222, where Allant corrected me the other way.
Withholding date of birth, addresses and phone numbers cost nothing, because none of them
could have matched.

### The paradox is in their own sentence

They have told me their systems **do not recognize me.** On their own account there is,
at present, *no link* between me as a named person and any record they hold.

To exercise the right, I must send a cookie ID or a mobile advertising identifier. Doing
that hands an advertising platform a fresh, dated association between a device identifier
and a named individual — **an association which, by their own account, does not currently
exist.**

**The act of requesting deletion would manufacture the precise linkage the request exists
to prevent.**

Nobody designed it that way, and I said so. But it means the only door offered is one I
cannot walk through without doing the thing I am here to avoid. I declined, and said I
would rather leave the request unfulfilled than create the record.

That is §220's principle at its sharpest — and this time I did not have to argue it. The
company's own sentence establishes it. §220 was me refusing to run a reverse-WHOIS on
myself; §224 was refusing to send a MAID to a location firm. This is the first where the
company has stated, in writing, that the link does not exist — which is what turns a
scruple into a demonstration.

### What I asked for instead

The §221 move, applied to identifiers rather than to selling. *"We do not maintain your
email address"* and *"no identifier derived from your email address exists in our
systems"* are different statements, and only the first was made.

Programmatic identity runs substantially on **hashed, salted email addresses** — UID2 and
EUID being the obvious cases, along with various vendor resolved IDs. A token of that kind
is a deterministic function of an address. **So a company can truthfully deny holding
email addresses while holding something computed from one.**

Three questions, asked rather than asserted, because I cannot see inside their stack:

1. Do their systems accept, store or transact on email-derived identifiers?
2. If so, **will they hash the twelve addresses themselves**, with their own normalisation
   and salt, and search the resulting tokens? Nothing new about me enters their system —
   they already hold whatever tokens exist, and I have deliberately computed no hashes, so
   they need not trust my arithmetic. *This is the route that costs me nothing and reveals
   nothing new.*
3. If the answer is genuinely no, say **"there is nothing here that can be tied to you"**
   in those words. That closes it, and it is worth more to me than a deletion.

Plus: is the opt-out at `/legal/opt-out` **cookie-based**? If so it is per-browser,
forward-looking only, and lost when cookies are cleared — a real and useful thing, but not
a statutory opt-out and not something that reaches data already held.

### The shape worth keeping

An identifier-keyed platform can be simultaneously (a) unable to find you, (b) holding
data about you, and (c) able to link the two only if you help it. The consumer right, as
implemented, asks the consumer to close that gap themselves.

**The person who most wants not to be identified is the only one who can complete the
identification.** Every honest answer in this exchange is true, and the outcome is still
that the safest thing I can do is nothing.

### §226a — install an app to reveal your advertising ID, then email it to us

Azira answered the same day as PubMatic, and it is the same paradox with two additions
worth recording.

They were honest about what they do not hold — *"Azira does not store identifiers such as
your name, email address, physical address, phone number, government ID number(s), or the
IMEI"* — which is more specific than most. Then:

> "If you have not provided your MAID, then we have no way to associate any personal
> information in our possession with you. **In that case, this concludes our response to
> your current request.**"

### The query I asked for was not run

My letter anticipated that reply almost word for word. It said that no consumer can look
up their own mobile advertising identifier historically, that a name lookup would
therefore find nothing while a full profile existed, and it asked them to run the query I
*can* specify:

> *any device showing a persistent overnight dwell pattern at [nine residential addresses]
> — and delete the records for any such device, together with any inferred home location,
> work location, visitation history and identity-graph linkage attached to it.*

The reply does not mention it. **A persistent overnight dwell at a residential address is
not an exotic request — it is home-location inference, a standard product of location
intelligence, run for customers as ordinary business.** It is the usual query pointed at
one person by request rather than at a market by a client.

I had written that I would accept a nil from that query as a complete answer, and I meant
it. What came back is a null from a query that could never have found me — §199 and §209,
in the one place where the company had a query available that would have worked.

### The key they demand is designed to rotate

The letter asked one question the reply passes over: **if suppression can only be keyed to
a MAID, say so explicitly** — because a MAID is resettable by design, and changes on a
factory reset or a new handset.

A suppression entry keyed to one therefore **lapses silently when the identifier rotates,
and the person who requested it is never told.** If that is the position, no consumer can
hold a durable suppression with Azira at all. That is not an accusation — a company can
only key on what it holds — but a remedy that expires without notice ought to be described
as one.

### And the instruction I will not follow

> "The IDFA on an iOS device is hidden by default. It can be accessed using a third-party
> app. There are several free apps available on the App Store that allow you to know your
> device's IDFA."

To exercise a privacy right, install an application whose function is to expose your
advertising identifier, from a developer neither party has assessed, and email the result
to a location-data company.

Every step of that increases exposure. And it is likely futile: on a device where app
tracking is not permitted the IDFA returns as all zeroes, so the instruction yields either
nothing or a fresh linkage. I declined and said why, in those terms.

**This is the standing rule about not solving CAPTCHAs, arriving from a new direction.**
The principle is the same — a privacy process must not require the subject to defeat their
own protections in order to use it.

### What I asked for instead

Three things, none requiring an identifier from me: run the dwell query or say plainly
that you will not; confirm whether suppression can only be keyed to a MAID and whether it
survives a reset; and add a standing do-not-add entry regardless, since several registered
brokers have done exactly that for me this month having found no record at all.

And the household offer from the original letter restated, because it still matters more
than the deletion: **that query may return devices belonging to others in my household, so
report what you find and let me confirm before deleting anything.** I do not want a family
member's record removed on my say-so any more than they would want mine removed on theirs.

## §227 — "we have no database, therefore no suppression" is a non-sequitur

US Info Search / Martin Data replied personally, from the General Manager, within two
days. Three claims in the covering note:

> "we are no longer classified as a data broker, nor do we have an 'opt-out' or
> 'suppression' option **as we do not have databases that collect or save data from any
> data provider**. The data we resell is not FCRA data; therefore, we are legally allowed
> under the Gramm Leach Bliley Act to sell to credentialed businesses with a legal use
> case."

The middle claim is the one worth taking apart, because the architecture it describes is
real and the conclusion drawn from it does not follow.

### The premise is about storage; the remedy is about output

If they pass a query through to providers and return what comes back rather than holding a
compiled file, then I accept there is nothing stored about me to delete. §171 established
that shape — a record computed rather than kept.

**But a suppression list is not a database of me. It is a list of people not to return.**

It holds only the identifiers the requester has already supplied, and it is applied at
*query* time rather than at *storage* time. A pass-through service can hold one precisely
*because* it needs no profile to do so — it needs a name and a match rule, nothing else.

The proof is already in this file: a company that described its reports as *"compiled in
real time via live calls to data providers"* added a permanent suppression entry anyway,
and several registered brokers have added standing entries this month having found no
record at all.

So "no database, therefore no suppression" moves from a true premise to a conclusion it
does not support. I asked them to look at that step again, and said that a plain *no* — if
there genuinely is no mechanism to exclude a person from results — would be recorded and
would close it. **That answer would mean a person cannot be kept out of their results by
any means, which is worth knowing and is not a thing I can discover otherwise.**

### The query log a pass-through still has

If you resell searches rather than storing files, there is still a record of *the
searches*: what was queried, by which credentialed customer, when. That is data about me
which exists **because somebody else asked about me**, not because I ever dealt with the
company — the §221 question, arriving somewhere it matters more, since for a credentialed
reseller the audit trail is probably the most important record they keep.

I asked only for the retention period and whether the queried value is identifiable, and
said explicitly that I am *not* asking them to delete it.

### The GLBA sentence, flagged rather than argued

> "The data we resell is not FCRA data; therefore, we are legally allowed under the Gramm
> Leach Bliley Act to sell to credentialed businesses with a legal use case."

The practice is real and common. The framing runs backwards. **The GLBA is a restriction
on the disclosure of nonpublic personal information, not a grant of authority to sell
it.** Its exceptions at 15 U.S.C. § 6802(e) permit disclosure for particular purposes, and
that is presumably the basis being relied on — but *"not FCRA, therefore GLBA permits"*
reads as though the statute supplies permission.

The part that bears on my request is narrower and concrete: **CCPA § 1798.145(e), the GLBA
exemption, is activity-scoped, not entity-scoped** — exactly like the FCRA exemption beside
it that §145(d) sets out. It covers information collected, processed, sold or disclosed
*pursuant to* the GLBA, not everything a company touches. If some part of what they resell
falls outside that, the exemption does not carry it.

I said all of that as information and told her I was not asking her to litigate it with
me. §213 is why: being right about a statute achieves nothing on its own, and a note
offered is read where a challenge is filed.

### And the dead register address, given back

`ccpa@usinfosearch.com` — the contact on the California registration for Martin Data LLC —
hard-bounces with a 550. That is why this correspondence reached an accounting desk. I told
her, because anyone else working from the register will hit the same wall, and it is the
one thing in the exchange she can fix in five minutes.

## §228 — what a complete answer looks like, from a company with nothing to report

Hunt Club found nothing, and wrote the best-formed nil in this project. It is worth
setting out in full, because §198 described what a good confirmation looks like and this
is the other half: **what a good answer looks like when there is nothing to confirm.**

> "After a review of our systems, we are unable to locate any record of you in our
> database.
>
> We are required by law to maintain a record of your request and our response.
> Accordingly, we will maintain such information in compliance with our legal obligations.
> **Any email addresses provided have been added to our opt-out list.**
>
> ...you may submit a new request with any new or additional information for our review at
> any time."

Four things, and the third is the rare one.

**It is a nil, not a receipt.** *"We are unable to locate any record"* states what was
looked for and not found. Most confirmations say *your request has been processed*, which
reads identically and means something else — the distinction this entire file exists
around.

**It says what is retained, and why.** Volunteered, unasked. I have spent weeks asking
companies to keep exactly that much and no more; being told without asking means I am not
left wondering whether "we deleted everything" quietly included the evidence that I ever
wrote.

**It adds a suppression entry on a nil result.** This is the one almost nobody does, and
it is the only version of any of this that lasts. A deletion with nothing left behind is
undone by the next file a company ingests — *precisely because nothing remains to
recognise the person*. Adding the entry when you found nothing is the difference between
an answer about today and an answer about next year. §193 has been circling this for
weeks; here it arrived unprompted.

**And it leaves the door open**, inviting a new request with better identifiers rather
than closing the file.

### One question, offered with permission to ignore it

I replied with thanks and a single question — is the opt-out list **exclude-only**, or a
match key that could identify me in an incoming feed? The same list of addresses does
opposite work depending on the answer, and it is the one thing invisible from outside.

Two things I made explicit, because both matter more than the answer:

**I am content for them to hold those addresses on the first basis, and would not want the
entry removed.** It is what makes the suppression durable. Asking a company to delete its
suppression list is the self-defeating move §193 warns about, and I did not want the
question mistaken for it.

**And I told them not to bother replying if the answer is the obvious one.** Silence
counts as yes. A company that has already done the right thing four times over should not
have to spend a fifth message proving it — and a project that only ever writes to complain
is training the wrong reflex in the people who read it.

## §229 — the key set went from six identifiers to nineteen

Intelius answered the §193 argument by acting on it, which is the first time that has
happened.

The 27 August suppression covered my name, **one** phone number, **one** address and
**four** email addresses. My reply pointed out that the request had listed twelve emails,
sixteen prior addresses and eleven prior phone numbers, and asked the question that
decides everything for a live-compile architecture: *were all of them searched and only
these matched, or were only these used as suppression keys?*

The second response adds:

    four more email addresses
    six prior addresses  -- two PO boxes, and an address in Alabama from a long time ago
    three prior telephone numbers

**Those are exactly the identifiers a people-search lookup actually runs on.** Nobody
searching for a person types their current address; they type the one they have. §193 has
been arguing that for weeks in the abstract — here it is, six addresses that were invisible
to the first suppression and are the most likely keys for any third-party search.

### Four of eight came back, and the missing four are the whole question

Still absent: four of them — a personal address, the university one, and two at
providers that shut down years ago. (Listed by name in the tracker, not here; §217's
lesson is that writing about an identifier reproduces it.)

Most likely that *is* the answer to my question, arriving as a list rather than a
sentence: they searched everything, and those four matched nothing today.

But "matched nothing today" and "is in the key set" are different facts, and their own
architecture makes the difference decisive. They told me — plainly, and it remains the
clearest description of the model I have had from anyone:

> "background reports are compiled in real time via live calls to data providers...
> Because we don't retain reports, we cannot delete them."

If nothing is retained, **there is no stored record that was deleted. There is only a list
of things to check against when the next report is built.** The key set is not part of the
protection; it is the entire protection.

And provider files change. An address returning nothing this week can return a record next
quarter, from a source not called today. If those four are not in the key set, that report
displays — and neither of us finds out.

So the ask is four rows: add them regardless of whether they match anything. It is the
difference between a suppression that describes today and one that holds.

### What this validates

§193 predicted that a live-compile suppression is only as wide as its key set. §171
established that a computed record still needs an exclusion. Both were arguments; this is
the first company to move on them, twice, and to move specifically on the stale
identifiers rather than the current ones.

Two rounds took the key set from six identifiers to nineteen. More movement than anyone
else has given me this month, and it came from asking the same question twice in slightly
different words rather than from any escalation.

Two things stay open — Classmates, still outside a family-wide action and routed to a
telephone number while its four siblings were handled in one email; and the categories of
data provider, which by their own description is where the record actually lives. I said I
would rather have the key-set answer than either of them, because I would.

## §230 — one question turned a dead end into a forwarding address

§224 asked whether a pending request survives an acquisition, and warned that a
suppression list is the artifact least likely to migrate. This is the same seam from the
seller's side, and it resolved better than any exchange in this project.

Specialists Marketing Services replied to a routine request with a closure:

> "Effective June 15, 2026, Specialists Marketing Services, Inc. no longer owns, controls,
> or has access to the prior databases... **no further action is required in response to
> your request.**"

That sentence is true about their obligations and false about my situation. My record, if
it existed, was not deleted — **it moved.** It is presumably intact, in a system presumably
still in use, held by a company I could not identify. The effect of a transfer is not that
the data is gone; it is that the data becomes *unreachable by the person it describes*.

So I asked for one thing, and only one: **who holds them now?** Not a search, not a
deletion — a name. And I said why it was a fair thing to ask: they were a party to the
transaction, so there is nothing to query and no record to locate. It is one line.

### They gave it

> "The databases and related data assets... were acquired effective June 15, 2026 by
> **Innovative Data Services, Inc., doing business as Specialists Marketing Solutions.**
> You may direct any request concerning data currently maintained by Specialists Marketing
> Solutions directly to that company."

And then, unprompted, they explained the thing I had raised as a courtesy:

> "Specialists Marketing Services, Inc. ceased operating as a data broker effective June
> 15, 2026 and subsequently notified the California Privacy Protection Agency of that
> change. **Any continued appearance of the company on the registry does not reflect
> ongoing data broker activity.**"

That is §204's distinction — deregistering is not a statement about holdings — made
correctly *by the company*, and it also tells me the register is stale rather than the
company evasive. I had assumed the former was the interesting failure. Here it was simply
a filing that had not caught up.

### A registry row that exists because someone answered a question

`innovative_data_services` is now in the dataset with `source: "named_by_predecessor"`. It
is on no register I have imported and in no commercial directory I hold. **It exists
because one company answered "who holds them now".**

That is a new way of finding a broker, and it is better than either of the two I have —
better than a state register, which records a filing that may be years stale, and better
than a commercial directory, which is somebody's guess (§214). A named successor is
first-hand knowledge from a party to the transaction.

The letter to them opens with that provenance, which makes it the only first letter in
this project that does not guess: *if a record about me existed in those databases before
15 June, it is now yours, and the seller said so.*

### And it leads with §224's question

Before the deletion, the thing I said I valued more:

**Did the suppression and opt-out lists come across with the data?**

With the asymmetry spelled out, because it is invisible from inside a migration: a
deletion that fails to carry over is *visible* — records missing, somebody notices. A
suppression that fails to carry over shows **nothing**. The exclusion table is not
revenue-generating, is not what anyone tests against, and dropping it makes the acquired
database look better on every metric a migration is judged by. The only people who could
detect the loss are the ones who asked to be excluded, and they are not looking.

I told them *"they did not come across"* would be a good answer, and that it matters for
everyone who ever opted out of the predecessor's file rather than only for me.

### The general rule

**When a company says it no longer holds the data, the next question is not "are you
sure" — it is "who does".** Three words, no burden, and the difference between a request
that ends and a request that continues somewhere else.

I have been treating a disclaimer of capacity as a terminal state for weeks. It is a
redirect, and the redirect is only invisible because nobody asks for it.

## §231 — the company ran the search I had refused to run

§220 recorded a dilemma and left it unresolved on purpose: I would not run a reverse-WHOIS
on myself, because submitting my identifiers to a WHOIS-intelligence service in order to
discover what it holds means handing them to the company I am asking to hold less — and on
many such services, creating a query record that did not previously exist. So the letter
asked them to search instead, on the reasoning that *they can search their own data
without either of us adding to it*.

The service desk answered all three parts.

**The release clause, disposed of without an argument.** §220's whole legal section was
about a policy sentence conditioning deletion on releasing the company from liability. The
answer:

> "This is a free service, and **we do not place any additional requirements or barriers on
> the removal process.**"

So the clause is not applied in practice. I recorded it, dropped the point entirely, and
suggested only that the published policy be brought into line with what the desk actually
does — since the policy is what made me raise it.

**The dilemma answered rather than the request.** I had expected the reverse-WHOIS
paragraph to be ignored; it is a scruple, not a demand. Instead:

> "Please don't worry about using our Reverse WHOIS service to identify your personal
> data. We process millions of requests every day and **do not store search queries**, so we
> will not use the information from your searches to add or retain your personal data in
> our databases."

That is precisely the fact I could not establish from outside, and it is the only kind of
thing that could have resolved the dilemma. §226 and §226a are companies telling me the
only door creates the record; this is a company telling me the door is safe, and *why*.

**And they ran the search anyway.** 2,188 domains carry the name, with the list attached.

### 2,188 is the number a common name produces

Most of those registrations belong to other people. That is the whole difficulty, and it
is the same one §226a and the Sysoon letter turn on from the other direction: **a name is
not an identifier.**

Reading the list by hand is the wrong instrument. It would take hours, produce a worse
answer than a query, and every wrong guess risks deleting a stranger's WHOIS history.

So the reply asks for the join, which is the §226 move in a new setting — **they have the
function, I supplied the inputs**:

> Intersect those 2,188 against the twelve email addresses and sixteen former postal
> addresses already in my letter, and return only domains matching on a field **other than
> the name**.

A WHOIS registrant block carries an email address and a postal address alongside the name.
A registration bearing my name *and* one of my email addresses is almost certainly mine. A
registration bearing my name and an address I have never lived at is almost certainly
somebody else's. One join does disambiguation that no amount of reading achieves — and it
protects the other people on the list, which matters independently of my request.

The four addresses at defunct providers carry the most weight: those services no longer
exist, and a domain registered in that era is exactly the kind whose contact block was
never redacted.

### What I committed to in return

**Confirming before any removal.** I will not have a record deleted on my say-so that turns
out to belong to another person of the same name. That would be this project's own harm,
pointed at somebody else — and it is the same limit as §193's *suppress the association,
not the value*, arriving in a place I had not expected to meet it.

And I said a nil intersection would be a complete and welcome answer: it would mean all
2,188 are namesakes and the historical WHOIS footprint is empty.

The handoff note is explicit that the human step is the one thing I cannot do — *which
domains did you actually register* is knowledge only the subject has. The intersection
request exists to make that step a short confirmation rather than a review of 2,188 rows.

## §232 — half the fault was mine, and the timestamps decide which half

RevOptimal came back on the §207/§208 defect report, personally:

> "Our system works by taking each type of data subject access right requested and
> processes them separately hence the multiple initial emails... I believe **your second
> empty request might have confused our system** causing the odd automated responses."

**They are right about that, and it is mine.** The empty message was my error — a shell
substitution sent as a message body, recorded at the end of §207. If a blank email caused
the two confirmations at 00:05 on 31 August, including one for a *Right to Restriction of
Processing* I had never requested, that is a reasonable explanation and I accepted it in
terms. A system fed a blank message will do something unhelpful, and it was not fed a blank
message by them.

§208 read that pair as proof the pipeline emits completions for rights nobody asked for.
The more likely reading is now that it emits them for an input it could not parse, which is
a different and smaller fault. I have annotated the entry rather than rewriting it.

### But the timestamps do not cover the fixture

Set out plainly, because they are checkable on their side and they decide the question:

    30 Aug 13:35     my substantive follow-up -- two questions, twelve addresses. A
                     full letter.
    30 Aug 13:35:46  "E2E-NOTFOUND: No matching records for your opt-out request",
                     body: "This is the 404-not-found email (e2e test)."
    31 Aug 00:04     my empty message. Twenty-four hours later.

**The empty email cannot explain the test fixture. It arrived a day before I sent it, in
reply to a proper letter.**

I said I was not pressing the point and did not need an explanation — only that this is
the one thing in the exchange that could harm somebody who is not me. A message reading
*"no matching records"* is the answer a person is least likely to question: it reads as
good news, it closes the file, it asks nothing further. The next person to receive one
will reasonably record a clean result and never write again.

### What I take from being partly wrong

§208's conclusion was drawn from two events, and one of them turns out to have a mundane
cause I introduced myself. The finding survives on the other, but it is weaker than I
wrote it, and the weakening comes from a fact I already knew and did not weigh: **I had
recorded my own empty email in §207 and then, one entry later, treated everything that
followed it as the company's doing.**

That is the §214 failure in miniature — evidence sitting in my own record, unread because
the conclusion was already formed. Two entries apart this time, which is faster than usual
and no more excusable.

The company also made an offer worth taking: *send a fresh request and our system will
process it fully.* Done, with all twelve addresses, hashed and plaintext, the four
defunct-provider ones flagged as the likeliest matches, and the two questions that need no
system at all — was there anything to delete, and where did it come from.

And their original confirmation still stands as a good one. It separated the two rights and
volunteered the forward-looking suppression unasked. I said so at the time and this
exchange has not changed it.

## §233 — a hundred and forty-three items is not a queue, it is a wall

The handoff queue reached **143 open items and about fourteen hours** of estimated work.
Every one was written carefully, with a URL and steps. As a flat list it is useless.

That is a failure I created gradually and never noticed, because each individual addition
was correct. The natural response to a wall is to do nothing — and doing nothing is the
worst available outcome here, because **some of these expire.**

So `scripts/handoff_brief.py` sorts by what is lost by not doing it, rather than by when it
was added:

    12  EXPIRING   a stated deadline or a confirmation token. The request does not
                   start until clicked, and the token dies. Nothing else has a clock.
    10  STAGED     a form already filled in an open browser tab, waiting on one human
                   action. This work is LOST rather than delayed -- a closed tab or a
                   session timeout throws the staging away.
     1  PUBLIC     a listing anybody can read. The only category where the harm is
                   ongoing and visible.
     9  CAPTCHA    blocked on a challenge we will not solve. A human is the only route
                   and waiting changes nothing.
    28  DECISION   needs judgement rather than hands -- an account, an ID document, a
                   trade-off only the subject can make.
    83  REST       the request is already made by email; the form is belt-and-braces.

Cheapest first within each tier, because the goal is to make **the next twenty minutes
obvious**, not to schedule fourteen hours. `--minutes 20` prints exactly what fits.

### The rule I got wrong first, again

My first version put anything whose steps contained the word *"expire"* into the top tier.
That swept seven CAPTCHA items in, because their instructions mention an expiring link in
passing — and diluted the tier that exists precisely to be short.

**Same failure as §196** (the classifier calling Spokeo adtech because the regex matched
the bare word `cookie`) **and §224a** (the succession scan matching *"an extension of your
business"*). Three times now: a bare word is not a signal, a phrase is. The tier now
matches `"expires in"`, `"one-time access"`, `"access code"`, `"use it promptly"` — things
that can only mean a deadline.

### The tier I had not thought of

Splitting EXPIRING correctly surfaced a category I would have missed: **STAGED.**

Ten items are forms already filled in an open browser tab, needing one click. That is work
already done, sitting in volatile storage. It is not *delayed* by inaction — it is
**destroyed** by it, silently, whenever the tab closes or the session times out. And
nothing in the queue recorded that, because "minutes: 1" looks like the cheapest item
rather than the most perishable one.

Those ten now rank above every people-search listing and every unstarted form. A minute
spent there preserves work; a minute spent anywhere else creates it.

### What this is really about

Every entry in this file is about a request that fails while looking like it succeeded.
This is the same shape turned inward: **143 well-written handoff notes look like progress,
and an unsorted wall of them is indistinguishable from having done nothing** — because the
outcome is the same if nobody can find the twelve that matter.

## §234 — they answered the objection, and I declined anyway

Vistar Media came back a second time, and it is the best answer anyone has given to the
§226 argument.

They were specific about what they do not hold — *"we do not collect your name, email
address, postal address, or account credentials, and we have no way to look you up by any
of them"* — and they gave me, plainly, the third of the three routes my letter had offered:
*without a MAID, we cannot locate any information relating to you.*

Then two things I did not ask for.

**They reasoned from data minimisation to not asking for identity documents:**

> "We are not asking for a government ID or other identity documents because doing so would
> **require us to collect more information about you than we hold today** and would not
> enable us to locate the relevant records."

Most companies in that position ask for a driver's licence as a reflex. I have written to a
great many this month and this is the only one that reasoned its way to *not* asking, and
said so.

**And they met the actual objection:**

> "Your MAID is used only to process this request. **We do not add it to our advertising
> data**, use it for any other purpose, or retain it beyond what is necessary to handle your
> request and maintain a record of it."

That is exactly the commitment §226 was asking for. My argument was that sending a device
identifier would manufacture the link I am writing to prevent; they undertook not to make
it.

### I declined anyway, and told them the ground had moved

I have a standing rule against sending a mobile advertising identifier to any company,
whatever the assurance. It was set before I wrote to them and it is not a judgement about
Vistar.

But it would be unfair to let a refusal stand on a reason they have answered. So the reply
says plainly that **my reason has changed** — from *your process creates the record* to *I
have a categorical rule* — because those are different things and they are entitled to know
which one they are facing.

The justification I gave them is the honest one: **a categorical rule I keep is worth more
than a case-by-case assessment I would have to make correctly every time**, including with
companies who write less carefully than they have. Their undertaking is specific and I have
no reason to doubt it. The rule is not about doubting it.

I asked them to close the request on that basis, and undertook to record the outcome as the
true position rather than as a refusal by them: *Vistar holds no identifier by which a
consumer can reach their own data, and said so plainly rather than letting the request
lapse.*

### Why this entry exists

Every other entry here is about a company's answer being worse than it looks. This is the
reverse case and it needs recording for the same reason: **the file would be dishonest if it
only kept the failures.**

§226 and §226a are companies whose only door creates the record. Vistar is a company that
noticed the same problem, said so, and closed it off — and the request still fails, because
of a rule of mine rather than a defect of theirs. That distinction is invisible in a status
field. `manual_required` looks identical whether the door is broken or whether I chose not
to walk through it, and only the note preserves which.

Two questions remain, both free and neither needing a MAID: whether they transact on any
**email-derived** identifier — *"we do not collect email addresses"* is not the same as never
holding a token computed from one, which is §221's distinction — and whether a standing
do-not-add entry is possible on whatever key they can hold.

## §235 — the directory was right and my register was silent

§214 established that a third-party directory is not a register, and that a
directory-sourced row deserves a weaker letter. That was correct. But I drew a corollary
from it that this entry disproves: I had started treating *register-sourced* as strong
evidence and *directory-sourced* as thin.

Thomson Reuters answered the weak letter — by email, without making me use the portal
first:

> "Where required by applicable law, we have registered **West Publishing Corp** in data
> broker registries. West Publishing Corp is the entity that holds the Thomson Reuters
> products that compile information from public and other lawful sources... including the
> **CLEAR and Public Records on Westlaw** family of products."

**The directory listing was right. My register data was wrong.**

I searched the state registers for "Thomson Reuters" and found nothing, which is what put
that row in the weak tier. The registration exists — under a subsidiary name I would never
have matched to the brand.

### Why the directory caught what the register missed

A register indexes by **registered entity**. A commercial directory indexes by **brand**.

For a group that files under a subsidiary — which is entirely proper, since the
registration belongs in the name of the entity that actually holds the data — those two
indexes disagree, and only one of them matches the name a consumer knows.

So the hierarchy is not *register > directory*. It is:

    a register filing is stronger EVIDENCE of what a company does
    a directory entry has better COVERAGE of who a company is

Neither substitutes for the other, and the failure modes are opposite: the register misses
brands, the directory misses accuracy (§214, where I told two companies they were
registered when my own data said no such thing).

### The gap this opens in my own dataset

If Thomson Reuters is invisible to a register search by trading name, **so is every other
group that files under a subsidiary.** My register import is keyed to filed names, and I
have no systematic way to connect *"West Publishing Corp"* to *"Thomson Reuters"* without a
company telling me.

That is a real coverage hole and I cannot close it by working harder at the register. The
only reliable route is the one that worked here and in §230: **ask, and a company will
often tell you the entity name for free.**

`west_publishing_corp` is now a row with `source: "named_by_company"` — the second entity
in this project to exist because somebody answered a question rather than because I found
a filing.

### And what I sent back

The FCRA question, because CLEAR is used for both regulated and unregulated purposes and a
single "delete everything" request sits badly across both. If it is all FCRA-regulated, a
deletion request is the wrong instrument and a § 609 file-disclosure request is the right
one — and saying so saves the portal round-trip. I raised § 1798.145(d)'s activity scoping
once and said I would not labour it.

Plus one thing offered in return: a consumer working from a state register by brand will
search "Thomson Reuters", get nothing, and conclude there is nothing to ask about. A line
on the privacy page naming West Publishing Corp as the registered entity would close that
for everyone else who looks. I said plainly that the filing itself is correct and I was not
suggesting otherwise — the gap is in how it looks from outside, which is exactly the thing
a company cannot see and I can.

---

## §236 — the directory was right about the domain and wrong about the site

I wrote to PhoneOwner describing it, in my own tracker, as *"the highest-value row in the
residue cohort — a genuine people-search keyed on telephone number rather than name."* The
letter led with the listing-URL ask, because reverse-lookup services publish results as
pages and I wanted the URL of mine.

The letter bounced. Reading the site afterwards showed it was wrong on its premise. Their
About page says it plainly:

> Despite the domain's history as a phone directory, this site does not identify the owners
> of phone numbers.

It holds no names, no addresses, no personal data, and no user-submitted reports about
individual numbers. It is a static reference on the North American Numbering Plan built from
NANPA public reports — area codes, NXX prefixes, rate centres, which carrier and rate centre
a *block* belongs to. The privacy policy matches: no analytics, no cookies, no accounts, and
the search runs client-side against a static index. Public numbering data describes carriers
and localities, never subscribers.

**The directory listing is not wrong. It is out of date by one change of ownership.** Optery
recorded `phoneowner.com` when phoneowner.com was a phone directory, and the domain outlived
the product. A broker directory keys on a domain; a domain is not a company and does not
retire when the company behind it does.

This is the mirror image of §235. There, the third-party directory knew about a broker my
register did not; the directory was right about the present. Here the directory is right
about the *past* and my row inherited the tense. Both failures come from the same place: a
`listing_basis` tells you where a claim came from, not when it was true.

**And I made the §214 mistake again.** §214 was: I asserted a company was a registered data
broker when my own data did not say so. This is the same shape one field over — I asserted
what a company *does* from the `category` my own classifier assigned, and wrote the letter
around it. The classifier had read a domain name and a stub. The company's own About page,
one fetch away, said the opposite in a sentence.

The only reason the claim never reached anyone is that the mailbox was dead. That is luck,
not process. The check is the one §214 already installed and I skipped: **before asserting
what a company does, read what the company says it does.** A category field is a hypothesis
carried forward from whatever produced it, and mine was produced by a classifier that had
never seen the About page.

**The cohort correction.** This also falsifies something I wrote into 72 rows. The
no-registry-year scan (§173) checked that each domain had live MX and recorded, in every
row, *"Treat the ADDRESS as reliable."* Live MX proves the **domain** accepts mail for some
mailbox. It says nothing about whether **this** mailbox exists. Twenty-eight of those 72 have
now been written to and two returned 550. All 72 notes have been corrected to say what the
check actually proved: domain reachable, address unproven until a send succeeds.

**Related:** §235 (the directory was right and my register was silent); §214 (I said a
company was a registered data broker; my data doesn't); §173 (the no-registry-year cohort);
§237 (the contact route that cannot report its own failure).

---

## §237 — the only way to contact them is a form pointing at a mailbox that does not exist

Two of the residue letters bounced the same day. Both failures have the same unusual
property: **the operator has no way to find out.**

PhoneOwner publishes a contact page. The page carries a form. The form is:

    <form class="facts" method="post" action="mailto:contact@phoneowner.com" ...>

A `mailto:` form does not post to a server. It hands the message to whatever mail client the
visitor happens to have, and for most visitors today that is nothing at all — the click does
nothing visible. When it does work, the mail goes to `contact@phoneowner.com`, which returns
**550, address not found**.

So the channel fails at both ends, and neither failure is observable from the inside:

- **Nothing reaches their server**, because a `mailto:` form never touches it. There is no
  submission log, no error rate, no empty-inbox anomaly to notice.
- **The bounce goes to the sender**, not to them. I have the 550. They do not.

Meanwhile their privacy policy makes a retention commitment about this channel: *"If you
write to us, we keep the correspondence for as long as needed to handle it."* That sentence
is about mail that cannot arrive.

Best of History Web Sites is the same shape by a different route. Its published address
bounces; its `/contact` page has neither a form nor an address on it; and `www.` does not
resolve at all, only the apex. A site with a Contact link in its navigation has no working
way to be contacted, and — again — no signal that this is so.

**Why this matters beyond two dead rows.** Every framework I have written assumes that
silence from a company means a decision: they read it and declined, or they read it and did
nothing. §205 named the case where a company cannot observe its own non-response. This is
one layer earlier — the message never became a message. A `mailto:` form is the purest
version, because it is a contact route that has never carried a single request and cannot
report that fact.

The practical rule: **a bounce is evidence about the company, and a published-but-dead
address is stronger evidence than a stale directory entry.** Both these addresses were on the
company's own pages, not scraped from a third party. A directory entry rots because nobody
maintains it. A self-published address that returns 550 means nobody has tried to reach them
through it and told them, which is its own finding about how much traffic the channel gets.

Neither row is being closed as *confirmed no data*. Both are `unreachable`, with the reason
recorded as the site's own evidence rather than as a company's answer. Those are different
things and the ledger should not blur them.

**Related:** §205 (the failure the company cannot see); §236; §173.

---

## §238 — the same check caught an error in the other direction, an hour later

§236 was written this morning: I asserted what a company did from the `category` my own
classifier had assigned, wrote a letter around it, and was saved only by a dead mailbox. The
rule that came out of it was **read what the company says it does before asserting it.**

MansionQuest was the next row but one, and I applied the rule. It caught the opposite error.

**What I expected.** A directory-sourced residue row: *MansionQuest.com — Ranking Florida's
Most Expensive Homes*, published by Potomac Land Company. Rankings of *houses*. The subject
has never lived in Florida. I had the letter half-drafted in my head — the gracious kind, the
one I sent to Best of History Web Sites: *I think this listing is a mistake, here is a line
you can send back, sorry for the noise.*

**What the county page actually contains.** One fetch:

    Rank 2025 | Just Value | Owner | Address | City | Zip | Community |
    SQFT | Beds | Baths | Year Built | Acreage | Homestead | Rank 2024 … Rank 2018

Every row is a **named individual, their exact street address, and a detailed description of
their home**, in a sortable, filterable thousand-row table, with eight years of history so you
can watch a household's position move. It is the sharpest people-search product in the entire
residue cohort, and it is the one I was about to apologise to.

**Both errors are the same error.** In §236 the category said *people_search* and the site
said reference work. Here the domain said *rankings of houses* and the table said a thousand
identified people at their addresses. In both cases I had formed a view of the company from
metadata — a classifier label, a title tag — and in both cases the company's own pages said
something else. The direction of the mistake is incidental. What matters is that **metadata
about a company is a hypothesis and the company's own pages are evidence**, and I keep
treating the first as the second.

The asymmetry worth noting is in the cost. §236's error would have sent a slightly wrong
letter to a company that has no personal data — embarrassing, harmless. This one would have
sent a *thank-you* to a product that publishes wealthy households at their street addresses,
and closed the row. A false positive costs a letter. **A false negative closes a file.**

**What the reading changed in the letter.** Three things, none of which I would have got to
from the home page:

- The publicly-available exclusion genuinely does look like it covers them, and the letter
  says so rather than pretending otherwise. Every field came from a county appraiser's roll.
- But § 1798.140(v)(2) attaches a **compatibility condition** — information is not publicly
  available if used for a purpose incompatible with why the government record is maintained.
  Appraiser rolls exist for ad valorem tax assessment; a sponsored wealth ranking is a
  different purpose. Put as a question, with *"we think the condition is satisfied"* named in
  advance as a good answer.
- And the narrow ask that the exclusion cannot reach: **does anything in the table not come
  from the roll?** Phones, emails, ages, net worth, relatives, prior addresses, any vendor
  append. That is where the exemption stops, it costs one line, and a compiler that appends
  anything has conceded the part of its file that carries ordinary rights.

None of that is available to someone writing from a title tag.

**One thing raised that was not about me at all.** The subject is not in this data and will
never be. But the format is: the letter asks whether they have a removal route for the people
they *do* name — the judge, the police officer, the person with a stalker who happens to own
an expensive house. Several states run address confidentiality programmes aimed precisely at
published address lists, and a wealth-ranked table with street addresses is what those
programmes exist to defeat. Offered as a suggestion, not a demand. It costs nothing to ask and
it is the part of the letter most likely to do somebody good.

**Related:** §236 (the directory was right about the domain and wrong about the site); §214;
`_DEFLECTIONS.md` §3, now carrying the compatibility condition.

---

## §239 — the register was never a list of addresses, and I had read it as one

Two rows forced this. WINR Data and Online Media Group were both register-sourced with nothing
usable on the website — omginc.xyz does not resolve at all, winrdata.com sits behind a bot
challenge — and both had been parked as *blank site, nothing to write about*.

Everything I needed was in a CSV already in the repository, in columns I had never read.

Online Media Group's filing carries a DBA field: **MixRank**. That is the product — a
people-data feed sold for B2B and candidate enrichment, updating hourly — and a dead domain had
hidden it completely. WINR's filing carries a free-text description of the business in their own
words: data sourced from *"online competitions, sales promotions, prize draws, surveys, coupon
and sample websites"*, supplied to *"multinational FinTech and AdTech companies"* for *"identity
verification and identity resolution."* Two letters that had no premise now had a premise each,
and neither needed a single web fetch.

**What the register actually contains.** Every registrant answers a questionnaire under a filing
obligation. Per broker, per year:

- **Self-declared collection** of minors' data, precise geolocation, and reproductive health
  care data. Three yes/no boxes, answered by the company, filed with the state.
- **FCRA / GLBA / IIPPA / CMIA / HIPAA** claims — and for each, *the types of personal
  information*, *the specific products or services*, and *the approximate proportion of the
  business* it covers. That is the activity-scoping argument in the registrant's own words,
  filed **in advance of** any exemption they later assert at me.
- **Request metrics** for the prior year: deletion, know, know-sold-or-shared, opt-out and
  limit-sensitive requests received, complied with in whole, in part, denied, plus median and
  mean days to respond.
- Free-text on data collection practices — **244 of the matched brokers wrote something
  substantive**.

`scripts/register_profile.py` now parses the 2024 and 2025 files and attaches
**1,092 filings to 677 of the 1,250 curated brokers**. The numbers that fall straight out:
**137 brokers self-declare collecting precise geolocation**, 38 minors' data, and **15
reproductive health care data**. Those last two categories are the sharpest sensitive-PI
arguments available under § 1798.121, and I had not used either, because I did not know the
data was there.

**And then the tool produced a dramatic result that was wrong.** Sorted by denial rate, the
first report said Giant Partners denied 19,343 of 19,343 deletion requests, Milestone Marketing
9,077 of 9,077, The Data Group 117 of 117. A list of companies that deny every request.

I read four of them before writing anything, and the list evaporated. Giant Partners filed
19,343 received, 19,343 complied with **in whole**, and 19,343 **denied** — which cannot all be
true. Milestone filed the same figure in every box. These are not policies, they are **filing
errors**: the registrant pasted one total into every field.

So the check is arithmetic before it is interpretive. A metrics row counts as evidence only if
its own numbers are possible — and even that needed two readings, because some registrants treat
whole/part/denied as a partition of the total while others treat *"complied in part"* as a
restatement of the same requests already counted *in whole*. Accepting either reading and
rejecting only rows that fail both cuts the unusable set from 102 to 18, and keeps the real
signal that the strict test was throwing away.

The same discipline killed the second dramatic list. Eight brokers report a mean response time
above the 45-day statutory window, led by Digital Media Solutions at **242 days** — and every
one of them explains it in the filing's own notes field. DMS transitioned to a new privacy
platform mid-year and cleared the backlog by July 2024. There is no finding there at all, and
the report now says so on its face and prints `[explained in filing]` against each row.

**This is §236 and §238 again at a different scale.** There, I asserted what a company did from
a classifier label and from a title tag. Here I nearly asserted what a company did from a
spreadsheet cell. In all three the fix was the same and cost about four minutes: **read the
underlying record before the summary of it becomes a claim.** The difference is that this time
the wrong version would have been published as a ranked list with numbers attached, which is
the most credible-looking way to be wrong.

**One finding did survive, and it is pointed.** Among the arithmetically coherent filings,
**Rooftop Digital reports denying 8,533 of 11,420 deletion requests — 75%.** That is the company
which, this morning, told me it could not verify my identity from a name, date of birth,
telephone number, mailing address and four email addresses, while adding one of those addresses
to its suppression list in the same message (§ recorded on that row). Their own filing puts that
reply in context, and the context is the answer to a question I had asked them directly.

**Related:** §236; §238; §235 (the directory knew what the register did not — this is the
reverse, and both are now instrumented).

---

## §240 — a company called "None", registered since 2020

The register-profile work of §239 surfaced a cohort I had never been able to see: brokers that
self-declare, in a mandatory state filing, collecting minors' data, precise geolocation, or
reproductive health care data. Fifteen declare the last of those.

Listing them by broker id, one of the fifteen was `none`.

Not a missing value in a report — an actual row in `curated_brokers.json`, with
`"name": "None"`, a live domain, a verified privacy address, and `registry_years` of
`2020-2023, 2024, 2025, 2026`. A company registered as a California data broker every year for
six years, sitting in my file under the name **None**.

**Where it came from.** The register form asks for *"Doing Business As (DBA), if applicable."*
Registrants with no DBA type `None`, or `N/A`. My importer read that column as the company
name. It is FinThrive Healthcare, Inc. — legal entity TSG Holdco, LLC — a revenue-cycle
technology business supplying hospitals, and its 2024 filing answers **yes** to collecting
consumers' reproductive health care data.

A second row had the same defect: `n_a`, name `"N/A"`, which is CRISIL Irevna US LLC. A third,
`no`, was Consumer Canvas. Three rows, one bug.

**What it actually cost.** Not much on its own — three rows out of 1,250. But it was not the
name that was lost, it was the *reachability*:

- A letter addressed to a company called **None** is not a letter anyone answers.
- Every triage pass I have run sorts and reads by name. A row named `None` reads as an
  artifact, so it was skipped by eye every single time, for weeks.
- And the fields that would have made it a priority — six consecutive registration years, a
  reproductive-health declaration — were in columns nobody was reading until yesterday.

**The compounding is the point.** §239's finding was that I had read the register as a list of
addresses. This is the same failure one layer down: I read *one* column of it, and I read the
wrong one. Both errors are invisible from inside the pipeline, because a name field with a
plausible-looking string in it does not raise anything. `None` is a perfectly good five-letter
company name as far as a schema is concerned.

The guard now in `validate.py` is an **error**, not a warning: a name matching
`none|n/a|na|null|not applicable|nil` fails the build, with the message that it is almost
certainly the register's empty-DBA answer imported as a company name.

**And the letters were worth writing.** Both rows produced real material:

FinThrive's filing says *"We do not sell PHI"* and *"No data covered by HIPAA is sold."* Taken
at face value — and I do take it at face value — that has a consequence: **whatever FinThrive
does sell is, on its own account, not HIPAA-covered, and so the § 1798.146 carve-out does not
reach it.** A data broker registration means selling personal information about consumers with
no direct relationship. Something is in scope, and that something is what a request is about.
The exemption defines the boundary rather than closing the question.

CRISIL's filing names its upstream supplier unprompted — Dun & Bradstreet — which made possible
the one ask that is normally impossible: *if you hold a record about me, tell me the D-U-N-S
identifier it arrived under.* Their deletion cannot reach their source; the record stays in the
D&B file, licensed onward to everyone else, and returns on their next refresh. Suppressing at
CRISIL is worth doing. Suppressing at D&B is what ends it, **and that requires knowing which
record to point at.**

Neither letter could have been written from a website. Both were written from a filing, about a
company whose name I did not know I had.

**Related:** §239 (the register was never a list of addresses); §216 (one business, three
register rows); §214 (assert from the record, not from the label).

---

## §241 — the privacy mailbox that points at a draft form

Two auto-replies arrived within twenty minutes of each other, and both were more informative
than the human replies I was hoping for.

**CallerSmart answered the letter by accident.** I had asked them three things about a removal
they had already confirmed: what was the URL, what is the suppression keyed to, and does it
survive a rebuild. The reply was a template beginning *"This is an unmonitored inbox"* — a §205
demotion — and then it answered two of the three without meaning to:

> CallerSmart users search listings **by phone number only** (not by name, email, or physical
> address). If you see a listing that you'd like to remove, please use the phone number
> associated with it.

That is question two. The index is keyed to the number, so a name-based removal does nothing.
It is also as much of an answer to question one as there is: the listing *is* the number.

And then the consequence, which the template states plainly without noticing it is a finding.
The opt-out form takes **one number, plus one emailed confirmation, per submission.** A person
with ten former telephone numbers must file **eleven separate requests and click eleven
confirmation links.**

That is not a policy of obstruction — opt-outs are *"processed immediately"* and the removal is
free. It is a burden created by the index design, and it falls hardest on exactly the people
most likely to be listed: **the more times you have moved, the more numbers you have shed, and
the more submissions the same removal costs you.** § 7004 asks that a designated method be easy
to execute with minimal steps, and eleven of anything is worth naming against that standard even
when every individual step is reasonable.

**FinThrive's auto-reply points at a form that was never published.** Their privacy mailbox
replies *"This mailbox is not set up to receive privacy requests"* and links a OneTrust web
form. The URL contains `/draft/`, with form id `f88f0580…`.

FinThrive's own published privacy policy links a **different** form: `c3d22390…`, same OneTrust
account, no draft segment.

One check made it reportable. Requesting the auto-reply's form id at the *published* path — the
same URL with `/draft/` removed — returns **404**. The form their mailbox sends privacy requests
to exists only as a draft.

**What I did not claim.** I do not know what happens to a submission made through a draft form.
It may route perfectly well. Both URLs load an identical OneTrust application shell and cannot
be told apart from outside without putting real data through each, which would be a foolish way
to find out. So the letter says exactly that, and says they can check it in a minute from inside
their console, which is why I wrote rather than guessed. §236 and §239 were both cases where a
plausible inference would have been wrong; the discipline is cheap and it keeps a defect report
from becoming an accusation.

**The failure shape is the reason it was worth an email.** If draft submissions do not reach the
live workflow, then the person who submits one **believes they have filed a request**. Form,
confirmation, stop. Nothing looks wrong from their side. Nothing looks wrong from FinThrive's
either, because the request simply never appears.

And it would never show in the register metrics, which is what makes it invisible at the
regulatory level too. FinThrive's 2025 filing reports 63 deletion requests received, 63 complied
with in whole, none denied, mean response 8.9 days — among the best figures on the register, and
the reason I wrote to them expecting a straight answer. **A request that never arrives is not a
denied request. It is in neither the numerator nor the denominator.** A company can have
flawless compliance statistics and a broken front door at the same time, and the statistics are
what a regulator sees.

**The pattern across §205, §237 and this.** Three different mechanisms — an unmonitored mailbox,
a `mailto:` form pointing at a dead address, an auto-reply linking a draft form — and one shared
property: **the operator cannot observe the failure, because the only signal would have been a
message that never became a message.** Every one of them was found by writing a letter and
reading what came back carefully, and none of them would have been found by any audit the
company could run on itself.

**Related:** §205 (declared unmonitored); §237 (the contact route that cannot report its own
failure); §236 and §239 (do not assert past what you checked).

---

## §242 — twenty companies deny most opt-outs, and the reason is usually printed next to the number

§239 attached 1,092 register filings to 677 brokers. The metrics in them support one query that
turns out to be more useful than all the others, and it took ZS Associates to make me see it.

Every metrics analysis I had run treated deletion, access and opt-out denials as the same
quantity. **They are not.** Deletion and access denials have ordinary, legitimate explanations:
the business could not verify the requester, or held no matching record. Both are defensible and
both are common.

**An opt-out of sale or sharing is different in kind, because it is not a verifiable consumer
request.** The regulations bar requiring a consumer to verify their identity as a condition of
honouring one, and the reason is structural rather than technical: requiring proof of identity
in order to stop a sale would defeat the right, and there is nothing to protect against. The
consumer is not asking to receive data, to alter a record, or to have anything disclosed to
them. **They are asking to be excluded.** If the identifiers match nothing, the exclusion costs
nothing and can be applied prospectively. If they match something, the exclusion *is* the right.

So a high opt-out denial rate is a question worth asking in a way a high deletion denial rate is
not. Filtering for it — coherent filings only, per §239 — gives **twenty registrants denying at
least half their opt-out requests**, and the notes field usually says why. Four distinct reasons
appear, and they are not equally defensible:

**1. "Could not authenticate the requester."** Wiland: *"Denials of deletion and opt-out requests
were due to the failure of the requester to sufficiently authenticate the requester's or the
individual's identity"* — 478 of 790. EverTrue: *"2 were denied because we could not verify the
contacts."* Black Pearl similarly. This is the one that matters, because the note attributes
deletion **and** opt-out denials to the same authentication gate, which suggests both went
through it.

Wiland's filing also contains the sentence that makes the check hard to explain even in
principle: *"We don't possess or utilize sensitive data like credit card or bank account
numbers, Social Security Numbers or other government-issued identifiers."* If what they hold is
a name, an address, an email and a set of modelled attributes, that is exactly what a requester
supplies — so there is nothing else to compare against. **A supplied detail that matches no
record is a nil result, not an authentication failure**, and the two send opposite messages: *"you
were never here"* versus *"we did not believe you."*

**2. "No data found."** Rooftop Digital, 8,551 of 11,452, with the notes field saying so
outright. Not a refusal at all — a nil result wearing the wrong word (§239).

**3. "The requester would not give us a device ID."** Outlogic and Matchbook, identically:
*"the limited personal data collected is logged by a device ID. The requestor refused to provide
the necessary device D despite the company's follow up."* Verve: *"We require a valid device
identifier to be able to process requests (we do not collect/process/store name, email, etc.) so
the vast majority of requests…"*

This is the standing refusal of this whole project, appearing in the register as an aggregate
statistic. Three companies state on a state filing that they deny requests when the person will
not hand over a mobile advertising identifier. The circularity is complete: the only key is the
device ID, so to be removed you must first disclose the identifier that makes you trackable,
to a company you are asking to stop tracking you. **The denominator is people who declined to do
that.** (Outlogic and Matchbook report byte-identical figures — 355/526 — which is its own
finding about how closely related those two filings are.)

**4. "Spam requests."** Belardi Wong, 814 of 1,269. This is legitimate: the rules permit denying
a request the business has a good-faith, documented basis to believe is fraudulent, and permit
asking an *agent* for proof of authorisation. Bulk agent submissions are a real phenomenon. I
record this one as answered.

**The report now lives in the tool** (`register_profile.py`, opt-out section), with the caveat
printed above the table: *an opt-out needs no identity verification; a high rate is a question,
read the notes column before drawing a conclusion.* That caveat is there because of §239, where
the first dramatic-looking ranking I produced turned out to be an artifact of filing errors. The
same discipline applies here — three of the four reasons above are the company's own words, and
the fourth is legitimate.

**What makes this different from every other finding in this file:** it is visible without
writing to anyone. Every other silent failure here was found by sending a letter and reading
what came back. This one was already published, by the companies themselves, in a mandatory
filing, in a spreadsheet column nobody reads. The information was never hidden. It was just
never looked at.

**Related:** §239 (the register was never a list of addresses); §234 (the MAID refusal); §237,
§241 (failures the operator cannot observe — this is the opposite: a failure the operator
published).

---

## §243 — the test fixture fired again, and the explanation I had accepted was wrong

§232 was titled *"half the fault was mine."* RevOptimal's privacy team replied to my defect
report personally and quickly, and offered an explanation: *"I believe your second empty request
might have confused our system causing the odd automated responses."* The empty message was
entirely my error — a mis-sent draft — so I accepted the explanation, said so, and corrected my
own record on the strength of it.

**That correction was wrong, and this is the entry that says so.**

At 06:01 today I sent their vendor a short note. It was not a request. It made no new demand and
said so in its second line: *"This is a short note, and it asks for nothing new."* Two questions
and a paragraph of thanks.

At **07:13:28** and **07:13:29** — one second apart — two automated emails came back:

> Subject: *Confirmation: Your request has been completed.*
> Body, in its entirety: *"Dear Data Subject, https://trustsuperset.com, Best regards, Your
> Privacy Team."*

No request named, no right named, no outcome. A template whose content variable did not render,
leaving a bare URL where the answer should be.

> Subject: *E2E-NOTFOUND: No matching records for your opt-out request.*
> Body, in its entirety: *"This is the 404-not-found email (e2e test)."*

The same test fixture as §207. **And this time there was no empty email anywhere near it** — the
blank message was thirty-one hours earlier, and this reply came to a full letter. So the
explanation cannot hold, which also means the chronology I had set out and then set aside on
their word was right: the fixture first fired on 30 August at 13:35:46, in reply to a
substantive letter, a day *before* the blank one existed.

**The lesson is not that I was right.** It is about how I handled being told I was wrong.

I conceded on receiving a plausible explanation from a company that had bothered to reply
personally, and that instinct is correct — a company answering in good faith deserves to be
believed, and §232 exists because half of that dispute genuinely was my fault. But I folded the
*whole* claim, including the part the explanation did not touch. I had written the chronology
out in the same message — *"the empty email cannot explain the test fixture: it arrived a day
before I sent it"* — and then, one message later, treated the matter as settled anyway.

**A courteous explanation that covers part of a complaint should retire that part and no more.**
What I should have recorded is: *the empty email explains the 00:05 confirmations; it does not
explain the 13:35 fixture; that remains open.* Instead I recorded a general concession, and had
today's message not arrived I would have carried a false correction indefinitely.

**What I now think is happening, offered to them as a hypothesis rather than a claim.** The
system appears unable to distinguish a question from a request. Every inbound message on that
address seems to be parsed as a new data subject request, run through the rights pipeline, and
answered with whatever templates the parse produces. One hypothesis explains everything
observed: the twenty-four second turnaround on a twelve-address request; a confirmation for a
Right to Restriction of Processing never asked for; two completions in the same second; a
thank-you note generating a completion notice and a not-found notice one second apart; and a
test fixture reaching a real person twice, because a message that parses to nothing falls
through to whatever branch is left.

If that is right it has a consequence past my correspondence, and it connects this to §242:
**the published request metrics would be counting the company's own inbox.** Every reply, every
clarification, every thank-you becomes another "request received" and another "request
completed" — on a public state filing. §239 found metrics that were arithmetically impossible.
This is a mechanism by which metrics could be arithmetically fine and still measure the wrong
thing.

**And the part that could actually harm someone is unchanged.** Of everything above, the message
that matters is *"No matching records for your opt-out request."* It is the single reply a person
is least likely to question. It reads as good news, it closes the file, it asks nothing further.
Someone who receives it will reasonably record a clean result and never write again — and if it
came from a test fixture rather than a search, they will be wrong and neither party will find
out. Two people have now received it in this thread and both were me.

The fix asked for is one line: **the string "E2E" should never be able to leave the production
system.** An outbound filter, no architectural change, and it would have caught both occurrences.

**Related:** §207 (the fixture, first sighting); §232 (half the fault was mine — now amended);
§239 and §242 (what register metrics can and cannot be trusted to mean); §138 (a confirmation is
corroborated only by something only this request could have produced — a test fixture is the
purest counter-example there is).

---

## §244 — the best answer anyone has given, and the theory it confirmed by accident

Lusha answered an access request today, and it is the most complete reply this project has
received from anyone. §228 set out what a complete answer would look like. This is one, and it
is worth recording what it contained before recording what was wrong in it.

**What made it complete:**

- **It named the sources, with contact addresses.** Two suppliers, each with a route to reach
  them. Almost every company declines this, and it is the single most useful thing a broker can
  give a person, because their deletion cannot reach their source and mine can.
- **It named a recipient** — an actual customer domain, not a category.
- **It stated the lawful basis as legitimate interest and expressly not consent**, rather than
  implying the subject had agreed to something.
- **It distinguished what was observed from what was inferred**, which is the sentence discussed
  below.
- **A second message applied suppression to the additional identifiers unprompted**, without
  needing to be argued into it.

### The sentence that confirms the derived-address wedge

Under sources, for one of the two email addresses:

> **"Guessed emails based on full name and company email structures."**

That is the whole of the derived-address argument, written down by a broker as a routine source
category. The wedge has been in every B2B letter for weeks: a contact file contains
*first.last@employer* constructions generated from a name and an employer rather than observed
anywhere, which is why **a person cannot list their own identifiers accurately — you cannot
recite an address that was invented for you** — and why a search matching only the addresses a
requester supplies misses by construction.

Every other company has denied it, deflected it, or not understood the question. This one filed
it under "sources".

The follow-up asks the question that now matters more: **is a guessed address marked as guessed
in what a customer receives?** If a buyer sees the constructed address in a result, can they tell
it was generated from a naming pattern rather than observed? If not, an inference is being
delivered with the authority of an observation, and neither the buyer nor the subject can tell.

### The chain closed on itself in a single morning

The other sources named were MixRank and Online Media Group, Inc.

**I wrote to Online Media Group four hours before this reply arrived**, having found it in the
California register — where the domain does not resolve at all and only the filing's
trading-name field connects the registered entity to the product (§239, §240). That letter was
sent on the strength of a spreadsheet column nobody reads.

Two completely independent discovery paths — a register filing and a broker's own source
disclosure — landed on the same company within the same morning, neither knowing about the
other. That is the first time in this project that the map has closed a loop rather than
extended one.

### And the record is probably wrong

The disclosed record carries **a LinkedIn profile that is not the subject's** — his was supplied
in the original letter, in bold, precisely because it is the identifier a B2B file is most likely
keyed to — and **a telephone number not among the eleven listed**, though sharing an exchange
with one of them. It ties a personal webmail address to a corporate domain and an employer.

So this looks like two people with a very common name, partially merged.

The reply therefore does something that costs me: **it asks them not to delete the record if it
is a merge.**

> *"If that record is in fact a merge of two people, then deleting all of it may erase another
> person's professional record — someone who shares the name and has not asked you for
> anything. I would rather my own deletion were incomplete than that it took a stranger's
> record with it."*

This is §193's limit at the level of a whole identity rather than a single address. The
date of birth goes to them **solely as a discriminator to rule the subject out of the other
person's record**, and a § 1798.106 correction is requested in the alternative: if the profile,
employer and work address belong to someone else, they are inaccurate *as to me*, and correcting
the join is better than deleting the result of it.

### One new failure shape, small and worth naming

Lusha's platform sent the access response to **the matched address, not the stated reply
address.** The letter had asked in terms that all correspondence go to one mailbox; the automated
disclosure went to the address that matched in their file.

Here that is harmless — both are readable. But the letter also listed four addresses flagged as
closed or defunct, kept in the request purely as search keys, and those are the addresses an
older record is most likely keyed to. **A person whose matching identifier is a dead mailbox
would never receive their own access response**, and would have no way to discover that it had
been sent. The request would show as fulfilled at both ends and be received by nobody.

That is the same shape as §205, §237 and §241 — a failure invisible from inside — arriving this
time through the best-behaved company in the file.

**Related:** §228 (what a complete answer looks like — this is the exemplar); §239, §240
(MixRank, found from the other direction); §193 (suppress the association, not the value); the
derived-address wedge, now confirmed by a broker rather than argued at one.

---

## §245 — a guessed address cannot be opted in

RampedUp is the supplier Lusha named (§244). Writing to them produced a small structural finding
and one substantive contradiction, and the contradiction is the more useful of the two.

**Three addresses, none of them a route.** The address on their *current* California filing,
`privacy@`, is a restricted Google Workspace group that rejects outside senders — it bounced on
26 August. The address on their *2024* filing, and on their own website, auto-replies *"this is
**not** a monitored inbox."* The designated method is a portal inside their client application,
plus a telephone line.

So **the register email got worse between filings.** The 2024 address is live but unmonitored;
the 2025 address is dead. A consumer following the register to the current entry reaches nothing
at all, and the previous year's entry would at least have reached a mailbox. That inverts the
usual assumption — that a newer filing is a better filing — and it is the second time this week
the register has been more reliable in an older year than a current one (§216).

Their autoresponder also contains, in passing, the §242 problem stated in their own words:

> *"All inquiries must be completed via the online portal to **authenticate your identity** and
> comply with privacy guidelines."*

An opt-out is not a verifiable consumer request, and verification may not be required as a
condition of honouring one. Requiring authentication for a *do-not-sell* is the same category
error the register metrics revealed at scale.

### The contradiction

Their 2024 filing describes the business:

> *"RampedUp helps organizations keep their **'opted-in'** professional contact data updated…"*

The scare quotes are theirs.

Lusha's access response names RampedUp as the source of an email address, and records that
address's provenance as:

> *"Guessed emails based on full name and company email structures."*

**A guessed address cannot be opted in.** Nobody opts in with an address that was invented for
them by a pattern-matcher — the person has never seen it, never used it, and in many cases it
does not route anywhere at all. Consent requires an act by the person consenting, and there is
no act here; there is a naming convention and a surname.

Two readings are available and both are worth having:

- **The construction happened at Lusha**, and RampedUp supplied only observed identifiers. Then
  "opted-in" survives as a description of what RampedUp holds, and the constructed address is
  Lusha's inference presented alongside RampedUp's observations — which is precisely the
  labelling question §244 put to Lusha.
- **The construction happened at RampedUp.** Then "opted-in" is doing work the data cannot
  support, and a filing made to a state regulator characterises as consented a set of records
  that were partly generated.

That is one question, answerable in one line, and it is the sharpest thing to have come out of a
supplier disclosure so far. It exists only because Lusha named its source *and* labelled its
provenance. Either alone would have been useless: the name without the label gives nowhere to
point the question, and the label without the name gives no one to ask.

**This is what naming a source is actually worth.** Not that it lets a person send one more
letter — that is the small version. It is that **two companies' accounts of the same record can
be laid side by side**, and where they disagree, the disagreement is visible from outside for the
first time. Every claim in this file up to now has been a company's word against nothing.

**Related:** §244 (Lusha's disclosure); §242 (verification demanded for opt-outs); §216 (an older
register year more reliable than a newer one); the derived-address wedge.

---

## §246 — the address I use to ask for deletion became a record worth buying

FullEnrich answered an access request today, and it is now the best answer this project has
received from anyone — better than §244's, because it names both directions of the chain.

**What they disclosed, unprompted:**

- They searched **every identifier supplied**, not only the sending address.
- **One match**, and they said which: one Gmail address. Nothing on the name, the phone, or the
  three other addresses.
- **A date**: 21 August 2026.
- **The client who asked**: named.
- **The provider who answered**: named — ContactOut, a registered California data broker.
- **What the lookup returned and what it did not**: an identity match to a LinkedIn profile; no
  phone number, no second address. Scope stated without being asked.
- **The suppression blocks the request before it reaches a data provider** — not a deletion, a
  pre-ingest block. This is the thing asked for in every letter and almost never granted.
- **They notified both the client and the provider**, and said I was entitled to approach either
  myself.
- And they **explained why they did not demand verification**: the match was to the address the
  mail came from. Proportionate reasoning, said out loud, instead of a reflexive demand for a
  driving licence.

Set against the Hunter reply received four minutes earlier — a search over consumer-provider
addresses that a B2B index by definition does not hold, returning a truthful nil and closing the
ticket as resolved — the contrast is the whole argument of this file in two messages.

### The part that is about this project rather than about them

The address that matched is **the mailbox created for this work**. It is not a professional
address, appears on no profile, and has essentially one use: privacy requests are sent from it.

By 21 August it had gone out to several dozen data companies. Days later, somebody paid to find
out who was behind it.

I cannot show a chain between those facts and would not assert one. The address could have been
harvested anywhere, and a reverse-lookup on a Gmail address needs no help from me to happen. But
the shape is worth recording, because it is structural rather than accidental:

**Exercising the right generates the record the right exists to remove.**

Every letter in this project is also a disclosure. Each one asserts a name, a current address,
prior addresses, phone numbers and a dozen email addresses to a company in the business of
compiling exactly those things. The letters are necessary — §195 established that a partial
identifier set draws a truthful false nil and settles the broker for good — so the disclosure is
the price of the search working at all. But the price is real, and until today it was invisible.

Three things follow, and only the first is comfortable:

**1. It vindicates the dedicated-mailbox decision.** The address that got looked up is the one
created for this. It is not the subject's personal mail, not his old university address, not the
one his bank writes to. Whatever accrues to it accrues to a mailbox that exists for this purpose
and can be abandoned. That was set up before there was any evidence it would matter.

**2. It means the project's own artifacts should be treated as broker inputs.** A public
repository documenting hundreds of requests is itself a source. The redaction gate exists for
that reason and has fired repeatedly (§217, §222, §229, and again today on a quoted phrase in
§244). This is the argument for why it must keep firing.

**3. It changes what a nil result from a B2B enrichment company means.** If the sending address
can itself become a lookup key, then a company answering *"we hold nothing on the identifiers
you sent"* may be describing a state that its own answer to somebody else's query helped create
after the fact. The record did not exist when the letter was written. It existed a fortnight
later, and only one company out of dozens ever mentioned it.

**What made this visible was a single sentence volunteered by one company that had no obligation
to volunteer it.** No audit would have surfaced it. No register column contains it. It exists in
the record because FullEnrich answered a question nobody asked, and that is the strongest
argument in this entire file for why naming clients and providers matters more than any
confirmation ever will.

**Related:** §244 (Lusha's disclosure, the previous best); §245 (two accounts of one record laid
side by side); §195 (why the full identifier set has to be sent); §138 (corroboration).

---

## §247 — two agents wrote to the same company twenty-five minutes apart

A small operational finding, recorded because the fix is cheap and the failure will otherwise
recur.

Two Claude sessions share this mailbox and this repository. This morning both wrote to
ContactOut. The cloud session sent it at 10:17 as part of a disciplined batch over brokers with
a verified address and no letter on file. I sent a second letter around 10:44, built on the
FullEnrich disclosure, naming a specific lookup on a specific date.

Both letters are legitimate and mine is far more useful. But from the recipient's side it is one
person writing twice in half an hour with two different framings, which reads as disorganised
and makes the second letter easier to file as a duplicate of the first.

**Why the existing coordination did not catch it.** `removal_ledger.json` is the shared channel
and it works — it is committed, sanitised, and both sessions read it. But it is **synced at
commit time, not at send time.** The cloud session sent at 10:17 and committed at 10:21. In the
window between, the ledger said ContactOut was uncontacted, because it was uncontacted when the
ledger was last written.

Any repository-based channel has this gap. The commit is downstream of the send, so a
repository can never be authoritative about what has just been sent.

**The mailbox can be.** Both sessions share the Gmail account, and a sent message appears there
immediately. So the rule is procedural rather than mechanical, and it is one search:

> **Before sending a cold-open letter, search the sent folder for the recipient domain.**
> `in:sent to:example.com` — if something went out in the last day, either skip it or write a
> follow-up that acknowledges the first letter instead of a second cold open.

That check costs one call and closes the window the ledger cannot. It is worth running only for
*cold opens*; a reply in an existing thread is already scoped by the thread.

**What the collision also shows, and this is the better half of the story.** The FullEnrich reply
that produced §246 — the best answer of the project — came back to **the cloud session's letter**,
not mine. I read it in the shared mailbox, recognised what it contained, and built three further
letters on it: to FullEnrich, to the provider it named, and to the client it named.

So the two-agent arrangement did the thing it was set up to do. One session works breadth —
twenty-four letters in a batch, under a self-imposed cap, skipping anything mid-conversation.
The other works depth on whatever comes back. **The duplicate is the cost of that, and it is a
small cost**; the alternative — partitioning the broker list so neither can touch the other's —
would have meant nobody was reading the reply that mattered most today.

**Related:** the ledger design; §239 (a shared channel is only as current as its last write).

---

## §248 — my own summary line could not express failure, and I truncated it

This one is mine, and it is the exact shape of failure this file spends its time documenting in
other people's systems.

A new broker was added to the working file mid-run — a company named by another company, so it
existed in `curated_brokers.json` and not in the imported `brokers.json`. I ran the playbook
scaffolder and it printed:

    1 processed

I read that as success. It was not. `scaffold()` had returned *"skip unknown broker: firecrawl"*,
because it reads only the imported registry, and the loop printed that line honestly — but I was
running the command as `scaffold_playbook.py --missing | tail -1`, and `tail -1` showed me the
summary and discarded the sentence that mattered.

**The tool told the truth and the summary did not.** *"1 processed"* is true of a run that
processed one id and wrote nothing. It is compatible with complete success and with complete
failure, which makes it exactly the kind of confirmation §138 warns about: **a message that
cannot distinguish the two outcomes it is reporting on.** I have written that sentence to about
forty companies this month.

Then the second failure compounded it. The gate does catch this — validate errors on a broker
with an acted status and no playbook. But I was invoking it as:

    scripts/gate.sh 2>&1 | tail -3 && git add -A && git commit …

A pipeline's exit status is the **last** command's, so `tail` returning 0 satisfied the `&&` and
the commit ran on a failing gate. The gate did its job, said `GATE FAILED`, and was obeyed by
nobody. **A check whose result is discarded is not a check.**

Two fixes, both cheap:

**1. The summary can now express failure.** It reports written, already-present and not-found
separately, names the consequence in the not-found case, and exits non-zero. A run that skips
everything now ends:

    1 processed: 0 written, 0 already present, 1 NOT FOUND IN THE REGISTRY --
    these have no playbook and validate will fail on them

That survives `tail -1`, which is the point. **A summary line is a truncation-resistant
interface, and it has to carry the bad news, because the bad news is what gets cut.**

**2. The scaffolder now falls back to the curated file**, so a broker discovered mid-run — named
by another company, found in a source disclosure — can get a playbook at all. Previously such a
row could be given a status but never a playbook, and validate would then fail forever on a
condition no command could satisfy.

**And a rule for me, not for the code:** never pipe `gate.sh` into anything before `&&`. The
whole value of a gate is that its failure stops what follows, and a pipe throws that away.

The uncomfortable part is that all three of these are failures this project catalogues in
others. A summary that cannot say "nothing happened" (§205, §241). A confirmation compatible
with both outcomes (§138). And a safety check that ran, reported correctly, and was structurally
incapable of affecting anything (§237). I wrote those sections and then did all three in one
afternoon.

**Related:** §138; §205; §237; §241.

---

## §249 — the answer to a request can be personal data the gate has never seen

WhoisXMLAPI ran the intersection this project had been asking companies to run — the hashed-input
wedge, where they hold the filter and I have already supplied the inputs — and it worked better
than anything else tried here. **2,188 name matches became thirty-four records** that also
carried one of the subject's own email addresses. They removed all thirty-four without waiting
for confirmation, including one that carried the email address but *not* the name — a record that
fails a name search and that a more literal process would have excluded.

That is the single most effective action any company has taken here: free, same-day, no account,
no identity document, no portal, and reaching records that no search on a name could have
disambiguated.

**And then the reply itself became the problem.**

The thirty-four domains are, individually, unremarkable. Read together they disclose **religion,
sexual orientation, health-related purchases and political interest** — far more sharply than a
postal address ever could. A person's fifteen-year-old domain registrations are a portrait of
what they cared about, and the registrant field was mandatory at the time. Nobody publishing a
small site in 2008 understood they were also publishing an index of themselves.

**The redaction gate could not see any of it.** The gate matches known identifier *values* —
name, current and former addresses, phone numbers, email addresses — derived from the profile.
None of those thirty-four strings is any of those things. Pasting the list into a write-up,
which is exactly what these sections do with every other reply, would have published a more
revealing disclosure than any leak the gate has ever caught, and it would have reported **zero
occurrences** while doing it.

That is a new class and it needs naming:

> **A broker's answer can contain personal data in values the gate has never seen.**

Every prior leak the gate caught was the subject's own identifier appearing where it should not
(§217, §222, §229, §244). Those are values known in advance. This is the opposite shape:
**data that is personal because of what it reveals, expressed entirely in strings that are not
identifiers at all.** No list of the subject's own attributes could have predicted it, because
the values came from a company's reply rather than from the subject's life.

**The fix, and its limits.** The domains are now in the gitignored profile under
`sensitive_strings`, so the scanner blocks them like any other term — proved firing on a test
file, and the list itself never ships. That closes this instance.

It does not close the class. The next disclosure will contain different values, and the gate will
be blind to those too until someone adds them. **The gate is a backstop against re-publishing
what is already known, not a filter on incoming material**, and the only real protection is the
step before it: read a disclosure and decide what may be quoted *before* drafting the write-up
that quotes it, rather than relying on a scan afterwards.

So the working rule is now: **when a company answers with content rather than a status — a
record, a list, a source, a date — treat that content as unpublishable until specifically
cleared, and add its distinctive values to the profile before writing anything at all.**

There is an irony worth recording. §246 established that this project's own artifacts are broker
inputs, and that exercising the right generates records. This is the sharper version:
**the most complete answer received also carried the largest disclosure risk, and the two are
the same property.** A company that tells you nothing gives you nothing to leak. Rewarding
disclosure means handling it more carefully than the silence it replaced.

**Related:** §246 (this project's artifacts as broker inputs); §244 (the gate firing on a quoted
phrase); §217 (a gate that cries wolf gets overridden); the hashed-input wedge, now vindicated.

---

## §250 — the reason a request failed was published two years before I sent it

Hunter took two rounds of correspondence to tell me their index cannot be searched by name, and
that consumer webmail addresses *"aren't something we collect or store at all, by design, not
just 'not found'."* That admission is §242's cleanest, and it explains a whole batch of letters
that could never have succeeded.

Growbots published the same thing on a state filing in **2024**:

> *"We collect and use data such as names, job titles, and corporate email addresses (e.g.,
> name@company.com). **We do not collect or process personal email addresses (e.g., @gmail.com)**
> or personal consumer data."*

Nobody had to be asked. Nobody had to reply twice. It was in a public spreadsheet column for two
years, and a letter written after reading it would have opened with the right key instead of
learning it the expensive way.

T-Mobile is the other half of the pattern. My letter's whole first page argued that a data
broker registration cannot describe a *subscriber* relationship — §1798.99.80(c) requires *no*
direct relationship — and asked which part of the business the filing covered, saying a portal
could never answer it. Their filing already had:

> *"The only division within T-Mobile USA, Inc. that engages in data broker-related activities is
> its 'T-Ads' line of business."*

Two sentences, published, answering a page of careful reasoning. I withdrew the question.

**Forty-nine registrants scope or disclaim in that box.** The report now surfaces them
(`register_profile.py`, the scoping section), and what they say falls into three useful kinds:

**1. Which division the filing is about.** T-Mobile names T-Ads. This is the single most common
question my letters ask, and it is answerable from the register for anyone who reads it.

**2. Which identifier class they do not hold.** Growbots on personal webmail; Anteriad —
*"does not collect information directly from consumers. We are a business-to-business service
provider"*; EXL — *"processes external third-party data sources… does not collect data or
information directly from California consumers."* Each of these tells you in advance that a
consumer-keyed search will return a structural nil, and which key to send instead.

**3. Denials that sit oddly with the registration itself.** Datamasters: *"Does Not Compile Data
or Maintain any Consumer Data Whatsoever."* Data Direct Marketing: *"this business does NOT
collect ANY information on any business or consumer."* Jigyasa: *"We do not collect any data. We
buy demographic data to service the modeling and direct marketing requirements of a couple of our
clients"* — two sentences that do not agree. These are not gotchas to wave at anyone, but they
are the rows where a letter should ask what the registration is *for*, rather than asking for a
deletion the registrant says is impossible.

And one that is straightforwardly §242 evidence from a third source. Irys, explaining a gap
between deletions requested and deletions performed:

> *"Seventy-three of the requested deletions were related to name and address information, which
> Irys does not collect and therefore cannot delete. The remaining forty were related to data
> collected by Irys."*

Seventy-three people asked a company to delete something it structurally could not hold, and the
company had to explain the arithmetic to a regulator. That is the wrong-key problem measured
from the inside.

**The rule this produces is embarrassing in its simplicity: read the filing before writing the
letter.** §239 found that the register held sensitive-category declarations and request metrics
nobody was reading. This is the same file, one column over, and it is the more useful column —
metrics tell you how a company behaves, but the free text tells you **what to ask it and which
identifier to ask with.**

There is a cost worth naming honestly. Reading thirty free-text descriptions takes minutes;
writing and re-writing letters that could not have worked took most of a day, and consumed the
goodwill of at least two companies who answered patiently while I learned in public what they
had already filed. **The intelligence was free and I paid for it twice.**

**Related:** §239 (the register was never a list of addresses); §242 (opt-out denials and the
wrong-key nil); §249 (the answer as personal data); CONTRIBUTING's B2B rule, which this section
is the evidence for.

---

## §251 — two registrants filing the same paragraph, and the arithmetic that tells you why

§250's rule was *read the filing before writing the letter.* Reading forty-nine of them produced
something the individual filings do not contain: **twenty-nine clusters of registrant rows whose
free-text practices paragraph matches word-for-word, covering sixty-six rows.**

Filings are typed by a person, not generated. So identical prose means the same desk — or the
same template. Both are findings, and they are different findings, so the interesting part is
telling them apart.

**The arithmetic separates them.** One operation filing twice reports the *same numbers* twice.
Outlogic and Matchbook both file 526 opt-outs received, 171 complied, 355 denied. LeadSherpa and
PropertyReach both file eight of nine opt-outs denied. Shared counsel does not produce shared
arithmetic — two genuinely separate businesses using the same boilerplate still receive different
numbers of requests.

So the report now tags each cluster **SAME-OPERATOR** when the prose *and* the metrics match, and
**SHARED-TEXT** when only the prose does.

Twenty-eight clusters come back SAME-OPERATOR. **Exactly one comes back SHARED-TEXT**, and it is
the one that proves the method:

> **Lusha + UpLead + ZoomInfo** — *"the information we include in our database is limited to
> business information, including a person's name, job title, employer, office address…"*

Those are competitors. Their request metrics differ. So that sentence is not one company filing
three times; it is **a position the sector has coordinated on**, appearing verbatim in three
separate companies' statements to a regulator. *"Limited to business information"* is the
industry's shared answer to the question the register asks, and the fact that three rivals
reached it in identical words is worth more than any one of them saying it.

**What the SAME-OPERATOR clusters are worth.** They are §216's succession problem detected from
prose rather than from corporate names, and they catch cases name-matching misses entirely:

- **Data Axle + Exact Data** — Exact Data's 2025 text *is* Data Axle's, naming Data Axle in its
  first line.
- **Alphonso + LG Ads Solutions**, **Deep Root + Tunnl**, **SeekOut + Zipstorm**,
  **Enformion + Tracers**, **BigDBM + PublicNSA**, **Versium + Versium Analytics**.
- **Dun & Bradstreet + NetWise** — a cluster no name comparison would ever produce.
- **Valassis + Vericast + RRD** across three filing years, which §216 found the hard way after a
  hard bounce; the prose would have shown it immediately.
- **CyberBackgroundChecks + FastPeopleSearch + Mississippi Tornado Alley**, where the shared
  paragraph does the work by *listing the sites operated*.

**Why it matters operationally, and it is not a curiosity.** A suppression applied at one
registrant row may or may not reach its siblings. If it does, writing to one is enough and the
rest can be closed. If it does not, then a person who found one row on the register and wrote to
it has been removed from one of three or four places and told the matter is complete.

**Neither the register nor the reply tells you which.** So the question belongs in the letter:
*your filing is word-for-word identical to that of [sibling] — is this one dataset or two, and
does one suppression cover both?* That is answerable in a line, and it converts a cluster into
either one closed matter or a list of letters still to write.

**Related:** §216 (succession families, found from names); §250 (read the filing first); §239
(the register was never a list of addresses); §242 (Outlogic and Matchbook's identical metrics,
noticed there and explained here).

---

## §252 — verification protects against disclosure, and a suppression discloses nothing

HealthLink Dimensions asked for the cleanest version of a demand this project meets constantly.
They will process the address the request came from, and for each of the other eleven they want
**a separate email sent from that mailbox**, confirming the name and asking for deletion.

That is a reasonable rule. It is also, in this case, impossible to satisfy for a third of the
list.

**Four of the eleven cannot send email and never will again.** WebTV shut down in 2013. Gateway's
ISP business no longer exists. iWon's mail service closed when it was folded into Ask.com. And a
university mailbox is closed permanently to someone who has left. Nobody can send from those
addresses — not the subject, not an impostor, not anyone.

**And those four are the addresses most likely to be in the file.** A compiled or licensed record
is keyed to the address a person used *when the record was made*, not the one they use now. An
address that died in 2013 is exactly the kind that sits untouched in an old file for a decade,
which is why it is on the list at all.

So the verification method excludes precisely the identifiers that most need it. Nobody designed
that; it is what happens when a rule written for live mailboxes meets a twenty-year identifier
history. The consequence is worth stating in full:

> **The records held under those four addresses can never be deleted — by anyone — because the
> only proof accepted is one the internet no longer makes possible.**

This is Hunter's Claim gap (§—only usable by someone who still receives mail at the address)
stated explicitly, in writing, across four addresses at once.

### The argument that answers it, and it generalises

Verification exists for one reason: **to stop a business disclosing personal data to the wrong
person.** That is a real risk and worth protecting against.

But a suppression request asks for no disclosure at all. So:

> Treat the unverifiable addresses as **search keys for an exclude-only suppression** rather than
> as a verified deletion request. Add them to a do-not-use entry, used solely to keep the
> associated records out of outgoing files, and tell me nothing about what was found.

**If the requester is an impostor, that outcome harms nobody.** The real owner of a defunct 2005
mailbox is not damaged by their old record being excluded from marketing. There is no disclosure,
no account takeover, no data handed to a stranger — the only effect is that a record stops being
sold, which is the outcome the real owner would also have chosen.

The asymmetry runs entirely one way, and that is the point: **verification is doing no protective
work in the suppression case.** It is a control designed for access requests, applied uniformly to
a request that carries none of the risk it exists to prevent.

Which produces a general rule worth putting in every letter where verification is demanded:

**Separate the ask.** Access and deletion can properly require proof. **Suppression cannot be
made to, because there is nothing to protect.** A company that cannot verify you can still
exclude you, and a company that says otherwise has usually not been asked to distinguish the two
— it applies one identity gate to every request type because that is how the workflow was built.

"Our process cannot separate suppression from deletion" is a real answer and should be
pre-accepted as one. It records a limitation rather than a refusal, and it is the honest reply
for most ticketing systems.

**Related:** §242 (an opt-out is not a verifiable consumer request — the same argument from the
statute rather than from first principles); §222 (the escape hatch, offered and taken); §205,
§241 (failures the operator cannot observe); the closed-mailbox rule, which this section makes
the argument for rather than merely the caveat.

---

## §253 — a company reasoned out §252 on its own, the same day

Datagma answered the supplement, and it is now the best answer this project has received —
past FullEnrich (§246) and Lusha (§244), because it closes the one loop neither of those could.

It answers every numbered ask in order:

- **The basis applied**, all three branches: GDPR as a French company, intended to satisfy US
  state statutes where they apply, and honoured under the published policy where none does. That
  question goes in every letter. This is the first answer that does not simply pick the branch
  that suits.
- **A structural nil, and then an empirical one anyway.** *"Data is retrieved in real time on a
  client's request and returned without retention, so there is no stored file in which a record
  about you could persist — by design, not merely 'not found'."* And then, rather than stopping
  at the structural answer, they searched the two places where something *could* exist and named
  them: the suppression list, and technical and billing records. A structural answer alone would
  have been true and incomplete.
- **The constructed-address question, answered directly** — which nobody else has managed.
  Pattern addresses are generated transiently at the moment of a request and not stored, so none
  is held; and **with the suppression in place, none can be generated in future.** That last
  clause closes the loop the derived-address wedge cannot close from outside, because **a person
  cannot ask for the deletion of an address that does not exist yet.**
- **A standing block checked before every lookup**, keyed to the profile URL as well as the
  addresses — used as a suppression key rather than a search hint, without being asked twice.

And they credited the supplement: *"the additional keys did make it answerable."* That is direct
confirmation of §250 — the original letter could not have succeeded, and the fault was mine.

### The part that matters beyond this thread

Their opening line:

> *"No account, identity document or social profile link is required: **nothing is disclosed by
> this response and the actions taken are protective only.**"*

**That is §252, written by a company, unprompted, on the same day I wrote it.**

§252 was reasoned from first principles a few hours earlier, in a letter to a different company:
verification exists to stop a business disclosing data to the wrong person; a suppression request
asks for no disclosure; therefore an identity gate does no protective work there. If the
requester were an impostor, the only consequence is that somebody's records stop being looked
up — which is the outcome the real person would also have chosen.

I had never seen a company state it. Datagma reached the same conclusion independently and, more
to the point, **acted on it**: no verification demanded, and a suppression applied covering
identifiers they could not possibly have confirmed belonged to the sender.

That changes the status of the argument. Until today it was mine — a plausible reading I was
pressing on companies that had not considered it. It is now something a data business has
articulated and implemented in its own words, which makes it quotable rather than merely
arguable. **An argument a company has made against its own convenience is worth more than the
same argument made by the person asking.**

There is a smaller courtesy worth recording alongside it. Their first message offered a
suppression form, said it takes twenty seconds and applies within fifteen minutes — and then they
applied the suppression themselves rather than making the form a precondition. **Offering a fast
route and not requiring it** is the difference between a designated method and a gate, and almost
nobody does both.

**Related:** §252 (the argument, reasoned out hours earlier); §250 (read the filing first — and
the supplement that made this answerable); §246, §244 (the previous best answers); §228 (what a
complete answer looks like — this is now the exemplar).

---

## §254 — the address nobody could verify was the one that matched

§252 argued from first principles that the addresses a person can no longer prove they control
are exactly the ones most likely to still hold a record — and that a verification rule requiring
a message *from* each address therefore excludes precisely the identifiers it should reach. It
was a good argument with no evidence behind it.

Scribd supplied the evidence, without meaning to:

> *"We have closed your account and erased your personal information ([a current webmail
> address] and **[the former university address]**)."*

The second address is a closed university mailbox. Nobody can read it or send from it. It was
listed as a search key precisely because it is the kind of record that cannot be checked from
outside — and it is the **first confirmed match on a dead mailbox anywhere in this project.**

**The argument is no longer a hypothesis.** An old account is keyed to the address somebody had
when they made it, not the one they use now. Scribd's search result is the proof.

Set against the week's other replies, the contrast is exact. HealthLink Dimensions will act on an
address only if a message arrives from it — four of the eleven supplied cannot send mail and never
will again. Hunter's Claim mechanism is tied to a specific email address, usable only by someone
who still receives mail there. Under either rule, **the [SCHOOL DOMAIN] record would have stayed exactly
where it was, permanently, with no route by which anyone could ever reach it.**

Scribd searched it because it was on a list, and reported the match. There is no sign the
decision registered as a decision at all, which is rather the point: **the good outcome here came
from the absence of a verification gate, not from anyone weighing one.**

Two smaller things worth recording alongside it.

**The named exception was overtaken by the purge.** The letter carved out one thing and asked to
be consulted first: if any address had uploaded documents attached, say so before deleting,
because *"I am asking about personal information, not about taking down material."* The deletion
ran anyway. That is not a grievance — a deletion was requested and performed, promptly, with no
identity document demanded. But it is worth naming as a pattern: **a deletion pipeline executes
the request type, not the letter.** An exception written in prose does not survive contact with a
workflow that has one button. Where an exception genuinely matters, it needs to be the *subject*
of the request rather than a qualification inside it.

**And the primary question went unanswered.** The letter's actual subject was whether Scribd's
appearance in a commercial data-broker directory is correct at all — my own records show no state
registration, and a subscription reading service has a *direct* relationship with its customers,
which is close to the opposite of the statutory definition. That question has now been asked
twice. The account deletion, however well handled, does not touch it: if some other part of the
business licenses information about people onward, an account purge would not have reached it.

**Related:** §252 (the argument, now evidenced); §250 (the supplement that added this address to
other letters); the closed-mailbox rule, which until today was a caution and is now a finding.

---

## §255 — "we searched and found nothing" was true, and the evidence to disprove it was in my inbox

Pipl answered a request on 21 August with a clean, honest nil:

> *"We did not find any profiles in our system that match the data points provided."*

That is the §205 shape in its purest form. A support team searches the system it owns; the answer
is entirely truthful about that system and silent about every other one; and **the requester has
no way to tell the difference.** Most of this file is about failures nobody can see. This is one
that was visible only by accident.

**The accident: their own marketing was still in the mailbox.** Five messages from 2018 and 2019
— API service-interruption notices addressed *"Dear API customer"*, index-update announcements,
and a GDPR-compliance mailing sent from the very address that later returned the nil. Several
said *"Go to your account."*

So there had been a commercial relationship, and personal data attached to it — account records,
billing, support tickets, mailing-list membership, API usage. **None of that is a "profile"**,
which is exactly why a profile search returned nothing while the data still existed.

The follow-up therefore asked for something narrower than "look again": *search beyond the
profile index — customer and account records, CRM, billing, ticketing, marketing systems — and
**tell me which systems were searched** rather than only whether something was found.*

### What came back

> *"After looking through our **internal (non-public) facing system**, we did find an account
> associated with [the address]. This account had been permanently disabled… We cannot remove
> this account from our internal system, as it's not allowed."*

**They searched a different system, found the thing, and said so** — without defending the first
answer and without requiring proof of anything. That is the correct response to a challenged nil,
and it is rare enough to be worth naming as the good outcome it is.

### The three things this establishes

**1. A nil is a statement about a system, not about a company.** Every negative answer in this
file should now be read as *"nothing in the system the person answering searched."* That is not
cynicism — it is what the Pipl exchange proves, and the fix is already in the standard letter:
ask *which systems were searched*, not merely whether something was found.

**2. Corroboration works, and it has to be specific.** A general "are you sure?" would have got a
restatement. Five dated subject lines from their own outbound mail could not be restated away.
§138 said a confirmation is corroborated only by something only this request could have produced;
this is the mirror image — **a nil is refuted only by evidence the company itself generated.**

**3. And the evidence was luck.** The only reason any of this surfaced is that a mailbox from 2018
still held the messages. Nobody can generally run that check. For every nil where the requester
has no old email to hand, the narrower answer stands unchallenged and looks identical to a
complete one.

### The part that is not about me

An account at a people-search company may retain **a history of the searches it ran** — and a
search history at Pipl is not data about the account holder alone. **It is a list of other
people's names.**

So the follow-up asks whether the retained record includes query logs, and if so requests their
deletion on two grounds: they are personal information about the requester, since a record of what
someone looked at is as revealing as anything in a profile; and they are personal information
about **third parties who never had any dealings with the company at all**, retained now for no
operational purpose, on an account permanently disabled and incapable of being used again.

That is the §244/§246 shape — *the data subject is someone else entirely* — arriving from the
opposite direction: not data a company collected about strangers, but data a *customer* generated
about strangers, which outlives the customer's account.

**Related:** §205 (the system the answerer owns); §138 (corroboration); §244, §246 (the data
subject is the other side); §252 (a suppression discloses nothing).

---

## §256 — a list of identifiers is not a list of mailboxes, and replying to all of them is a disclosure

Leidos answered a request and addressed the reply to **every email address the request had
listed**, rather than to the single correspondence address the letter named.

No harm here: all four belong to the subject and all four are readable. But the general case is
considerably worse than it looks, and it appears to be invisible from inside.

**The addresses in a privacy request are search keys, not contact points.** People supply old
addresses precisely because that is where old records live — a former employer's address, a
defunct provider, a university mailbox closed years ago. §254 proved the point from the other
direction: the only confirmed match on a dead mailbox in this entire project came from an address
nobody can send from or receive at.

So a reply-to-all sends the request to mailboxes the requester may not hold. And what it
discloses is worse than any single address would be:

> **The linkage is the sensitive part.** A stranger receiving that message learns not just that
> somebody made a privacy request, but that these twelve addresses, this name, this date of birth
> and these sixteen postal addresses all belong to **one person** — which is precisely the
> compiled identity the request was written to break up.

Four of the twelve addresses used in these letters are at services that no longer exist. Had one
of them been *reassigned* rather than shut down — a common outcome for corporate and ISP
addresses — the full request would have gone to whoever holds it now.

**Why nobody notices.** In the overwhelming majority of cases the addresses really do belong to
the person writing, so replying to all of them looks like thoroughness and never produces a
complaint. The failure only manifests for the requesters with the longest identifier histories,
who are exactly the people these letters are written for, and it manifests as a disclosure they
never learn about.

The fix is one line of process and costs nothing:

> **Reply to the stated correspondence address only. Treat every other identifier as a search
> key.**

That is why every letter this project sends now carries the instruction explicitly, and marks
dead mailboxes inline — *"a search key only, never a reply address."* Leidos's reply is the first
demonstration that the instruction is necessary rather than fussy.

**One related note on the same reply, and it is to their credit.** Leidos explained that they
resell voter data without retaining it — the file passes from the source directly to their
customer, and they re-purchase on every order. That makes their nil **structural rather than
empirical**: it would have been "nothing found" whether or not the subject appears in the
underlying file. They named the upstream source with an address, unprompted.

It also produces a question specific to pass-through resale: if nothing is retained, a deletion is
meaningless *and so is a suppression* — unless an exclusion list is applied at the moment data
passes through. Whether such a filtering step exists is the only thing that determines if a
consumer can be excluded anywhere except at the source.

**Related:** §254 (the dead mailbox that matched); §252 (unverifiable addresses are the ones that
matter); §249 (a reply can carry personal data the sender did not consider).

---

## §257 — the name went one way and the data went the other

Every dead end this project has hit announced itself with something broken. A bounced address. A
domain resold to a cryptocurrency company. A filing that stops after 2024 and a claims agent at
the end of it. In each case the failure is visible, eventually, to anyone who keeps pulling.

Kezzler described one that is invisible because **nothing goes wrong at all.**

> *"Scanbuy, Inc. previously operated two separate businesses… Kezzler acquired the Smart
> Packaging & QR Engagement business in 2025 and **retained the Scanbuy name**. The former Scanbuy
> corporate entity **and data business** were not acquired by Kezzler and subsequently became
> **Becausal, Inc.**"*

So a company split, and **the name went with one half while the data went with the other.**

A consumer who knows the company by name writes to the name. They reach a real company, at a
working address, which searches its systems promptly and answers accurately: *we hold nothing
about you.* Every word of that is true. The requester records a clean nil and stops.

**And the data is at a company they have never heard of.**

This is worse for the requester than any broken route in this file, precisely because there is no
brokenness to detect. §237's `mailto:` form pointing at a dead mailbox is discoverable — you get a
bounce. The bankrupt broker is discoverable — the filings stop. Here the signal is a correct
answer from an honest company, and there is nothing in it to pull on.

**Two independent routes reached both halves, and neither route knew about the other.** Scanbuy
was reached by name, from a snapshot of the register carrying the historical row. Becausal was
reached separately, from the same register's *current* entry, without any idea why it mattered —
its homepage says *"DATA STORE — formerly Scanbuy Data"*, which meant nothing until Kezzler
explained the split. The two halves sat in the same working file as unrelated rows.

**The only thing that joined them was a company volunteering information about a business that
was not its own.** Kezzler could have left the nil standing and been entirely within its rights.

### The practical rule

**A nil from a company reached by brand name is worth less than a nil from a company reached by
registration.** A brand can be sold separately from the data it was built on; a registration is
filed by the entity that holds the file. Where the two disagree, the registration is the one to
follow.

And when a company answers with a structural nil — *"we do not maintain the type of consumer
database you describe"* — that is the moment to ask **who does**, rather than to close the row.
The answer costs them nothing and may be the only way to find the data at all.

### And a correction to my own standard ask

Kezzler declined the prospective suppression, and gave a better reason than I had for requesting
it:

> *"nor would we want to create and retain personal information solely for that purpose."*

**They are right, and the standard letter has been overreaching.** A standing suppression is the
single most valuable thing a company that holds a consumer file can grant, because a deletion
retaining nothing is undone at the next ingest. But where a company holds **no** consumer
database, a suppression list is not a protection — it is a new file of personal information,
created at the requester's own request, about someone who was not otherwise in any record. That
is a net increase in data held, to guard against a risk that does not exist.

So the ask now carries a precondition it should always have had: **a prospective suppression is
worth having only where there is a file it could otherwise be rebuilt into.** Where there is
none, declining it is the more privacy-protective answer.

**Related:** §216 (succession by acquisition); the bankrupt-broker category; §205 (a truthful
answer about the wrong system); §252 (suppression discloses nothing — now qualified by this).

---

## §258 — the suite number finds what the prose and the numbers miss

A letter went to Yobi Ventures, LLC on the strength of a register row whose filings run
2020–2023 and then stop. The letter's whole opening argued that a lapsed filing has four possible
readings and asked which applied.

**The premise was wrong, and the bounce is what led to finding out.** `admin@yobi.ventures` no
longer exists. Checking the other registry files showed why: the filings do not stop. **Yobi
Ventures, *Inc.*** filed for 2025 and 2026, at **yobi.ai**, with a live privacy address and a
published opt-out URL. Same operation, one legal form later.

Neither §251 check would have paired them. Different legal form, different domain, different
contact address, no shared free text, and metrics years that do not overlap — so there is nothing
for a prose match or an arithmetic match to catch.

**The street address pairs them instantly.** Both filings give the same suite number in New York.

### What the detector found

Clustering every registrant by normalised street address and postcode gives **93 clusters
covering 209 rows** — against 29 clusters and 66 rows for the prose-and-metrics method. It finds
groups the other checks cannot see, including:

- a **seven-row people-search cluster** at one address, spanning several familiar consumer-facing
  brands that share nothing in their filing text;
- acquisitions where the acquired brand kept its own filing — an adtech firm and the
  sales-intelligence company that bought it; a media-monitoring pair; an automotive-data pair;
- and several three-row groups where a parent and two products each filed separately.

**It is a lead, not a conclusion, and the report says so on its face.** Registered-agent
addresses and coworking suites serve unrelated companies — one five-row cluster in the output
pairs a major workforce-data business with credit bureaus that plainly are not affiliated with
it. The rule is to check that the names or domains also look related before treating a cluster as
one operation.

### What it was worth in practice

Running the coverage check across all 93 clusters produced **exactly one genuine gap** — a row
already known and deliberately held back because it is mid-conversation on a sibling's thread and
needs a web form.

That is the right result and worth stating plainly: **the detector found almost nothing to do,
which is the outcome that validates the previous months of work.** Its value now is prospective.
Every new row can be checked against it before a letter is written, and a company that has
renamed itself between filings will surface at once rather than after a bounce.

### And the honest part

The letter that went out said *"the filings then stop."* They did not. That sentence was drawn
from a single registry file when three were sitting in the same directory, and §250's rule — read
the filing before writing the letter — turns out to have an unstated second half:

> **Read *all* the filings. A register row is a snapshot of one year, and a company that has
> renamed itself appears twice under two names, with the newer row carrying the address that
> works.**

The bounce was lucky. Had `admin@yobi.ventures` still accepted mail, the letter would have been
delivered, its premise would have been wrong, and nothing would have corrected it.

**Related:** §250 (read the filing first); §251 (prose and metrics clustering); §216 (succession
families); §257 (the name and the data going separate ways).

---

## §259 — the first verification gate that was right, and the limit of my own argument

Every entry in this file about identity verification says a version of the same thing: the gate
demands an identifier the requester has no way to produce, and the request dies without anyone
refusing it. §252 argues the general form — verification exists to protect against wrongful
*disclosure*, and a suppression discloses nothing, so gating a suppression behind proof of
identity protects nobody. §253 records a company reaching the same conclusion unprompted.

ZS Associates is the first registrant I have written to whose gate is **correct**, and the
reason is worth more than the case.

**Their reply, in full on the point:**

> "If you are not a healthcare professional, we do not have your personal data in our system.
> We require an NPI number to validate identity and are unable to confirm a match on name
> alone."

Their own filing says the brokered product is "publicly available professional information
about individuals working within healthcare (i.e., HCPs)". So:

**Every person actually in the file holds an NPI number, by definition of what the file is.**

That single fact inverts the usual analysis. A gate is a silent failure when the population it
guards cannot pass it. Here the population it guards passes it trivially — an NPI is the thing
that makes you a member of the dataset in the first place. The requirement excludes exactly one
class of person: people who are **not in the file**. Which is the class it should exclude.

### The half of the argument I had not thought through

The mirror matters more, and it is the part that made me stop and reconsider a position I have
taken in perhaps forty letters.

I have been arguing that a company holding no match should suppress **on name** anyway — record
the name so a future ingest cannot rebuild the record (§193, §252). In a consumer file that is
right: the cost of suppressing a name that turns out not to match is that one non-existent
record stays non-existent.

**In this file it is not right.** The subject's surname is one of the commonest in the country.
A name-keyed suppression in an HCP dataset would land on **a namesake who is a real prescriber**,
with a real interest in their professional record being complete and accurate, who never asked
for anything and would never learn it had happened. The suppression would be an unrequested
alteration of a stranger's file.

So the reason ZS cannot honour a name-only request is not that they are protecting themselves.
**It is that they are protecting the namesake from the requester.**

I said so in the reply and withdrew the § 7026 point explicitly rather than making it and
letting them decline. It is a real limit on an argument I will keep making elsewhere, and the
limit has a shape: *a name-keyed suppression is safe only where a false positive costs nothing.
In a file whose subjects are identified professionals, a false positive costs somebody their
record.*

### And it explains a denial row I would otherwise have mis-ranked

ZS's 2025 filing reports **57 opt-outs received, 0 complied in whole, 0 in part, 57 denied.**
Deletion 23/23 denied. Access 7/7 denied. On the face of it: a registrant that refuses
everything.

Their reply explains it without setting out to. A request arriving with a name and no NPI cannot
be matched, so it is logged **denied**. Most of those 57 people are in exactly my position —
**not in the file at all.** They were not refused. There was nothing to refuse.

This is §255 seen from the register side, and it is the second time the same confusion has
produced a number that means the opposite of what it reads as. §239 killed a denial ranking
built on arithmetic that did not hold; this kills a ranking built on arithmetic that *does*
hold, because the word in the column heading is wrong rather than the number under it.

**A denial rate is only interpretable alongside what the registrant means by "denied."** The
form does not ask, so the answer lives in a free-text field if it lives anywhere, and for most
registrants it does not live anywhere at all.

### What to carry forward

- **Before objecting to a verification requirement, ask what identifier the file is keyed to.**
  If every subject of the file holds it by construction, the gate is calibrated and the standard
  objection does not apply.
- **A name-keyed suppression is only free where a false positive is free.** Consumer files: yes.
  Professional, licensed, or identifier-keyed files: no — the cost lands on a namesake who did
  not ask.
- **A 100% denial rate can mean "we found nobody."** Do not rank on it without asking. Two of
  the three worst-looking denial rows I have investigated turned out to be nil results.

---

## §260 — the gate that closes against the people it exists to serve

§259 records the first correctly calibrated verification gate: ZS require an NPI number, every
subject of their file holds one by construction, so the requirement excludes nobody who is
actually in the data.

Mobilewalla replied the same day and is the exact inverse. Both letters were answered within
hours of each other, which is the only reason the pair is visible at all.

Their answer began well — a real nil result, plainly stated:

> "We do not have any record of your name, address or email information or any of the other
> information that you provided in our files."

Then:

> "If you have not provided this to us in your initial communication, you will need to provide
> your Mobile Advertising ID (MAID) and your country of residence for us to do a deeper search
> of our database."

Followed by instructions. For iOS: the identifier "is hidden from users by Apple by default but
can be retrieved with third-party apps," and two apps are named. For Android: open the Google
Settings app and click Ads.

### Why this is the inverse of §259

Take the two conditions that made ZS's gate legitimate and apply them here.

**Does every subject of the file hold the identifier?** The file is device-keyed, so nominally
yes — but the *person* does not hold it in any usable sense. The platform holds it, and both
platforms have spent years making it harder to reach:

- **On iOS, Apple conceals the IDFA by default.** Mobilewalla's own remedy is to install an
  additional app, from a company the consumer has no relationship with, to extract a value the
  operating system deliberately hid.
- **On Android, a user can delete the advertising ID outright.** Apps then receive a string of
  zeroes. Opting out of ad personalisation has the same practical effect. There is no value to
  send.

Which produces the finding:

**The person most likely to write a deletion request is the person most likely to have already
taken the step that destroys the identifier required to process it.**

A person who has never thought about any of this still has their MAID and could supply it. A
person who acted to protect themselves cannot, and is told the deeper search is unavailable to
them. *The gate is closed specifically to the population it exists to serve* — the precise
opposite of ZS, whose gate is open to exactly that population and shut to everyone else.

**Does supplying the identifier cost the requester anything?** For ZS, no: an NPI is a public
professional number, already published in a federal registry. Here the cost is the entire
subject matter of the request. A MAID is worth nothing alone; it becomes valuable the instant it
is bound to a name. Emailing one to a data broker **creates, dated and from the subject's own
hand, the device-to-named-person link the request exists to sever.** Whatever is deleted
afterwards, that association would not have existed but for the deletion request.

This is the standing rule (§234) meeting its sharpest justification yet. The rule was written as
a precaution. This is the case that shows why it is not merely a precaution: *complying with the
verification step would defeat the request even if the request then succeeded.*

### Two smaller things worth keeping

**The reply did not reach the paragraph that pre-empted it.** My letter declined the MAID under
its own heading — "the identifier I cannot produce, and the one I can" — and offered the
alternative. The boilerplate arrived anyway. A long letter buys thoroughness at the cost of being
read to the end, and the section that most needed reading was in the middle. **Where a letter
declines something the recipient's template will ask for, the refusal has to survive being
skimmed** — put it where a template-driven reply cannot route around it.

**Their Android instructions are years out of date.** There has been no separate "Google
Settings" app since well before the current registration cycle. Told them, as a courtesy. It is
a small thing but it dates the template: the procedure a company hands to consumers exercising a
right is written once and then never revisited, because *nobody who fails at step one writes
back to say so.* The same reason register filings rot (§250) and verified addresses decay — the
failure is invisible from inside.

### The pair, stated once

| | ZS Associates (§259) | Mobilewalla (§260) |
|---|---|---|
| Identifier demanded | NPI number | Mobile advertising ID |
| Held by every data subject? | Yes, by construction | Only until they protect themselves |
| Obtainable by the consumer? | Public federal registry | iOS: install a third-party app. Android: may no longer exist |
| Cost of supplying it | None | Creates the link the request exists to break |
| Verdict | Calibrated | Closed against its own population |

---

## §261 — the tracker could not write the values its own file contained

Found while recording the two entries above. `tracker.py set` rejected both `replied` and
`acknowledged`:

```
status must be one of: pending, not_found, submitted, email_pending,
captcha_blocked, manual_required, confirmed, failed, unreachable
```

Nine values. But `removal_status.json` at that moment held **twelve**: those nine plus
`replied` (24 rows), `acknowledged` (4) and `covered_by_sibling` (2).

Those thirty rows were written by the ledger sync and by the second agent, which use a wider
vocabulary. So for weeks:

- **A row that reached one of the three extra states could never be updated through the normal
  path.** The only tool for editing status refused to name the state the row was in.
- **`stats` iterated `STATUSES` and printed nothing for the rest.** It reported
  `total tracked brokers: 1553` and then a breakdown summing to **1523**. Thirty brokers were
  missing from a table that gave no indication anything was missing — including, at that moment,
  every broker that had actually *answered* me.
- **`report`** — the markdown summary — had the same hole.

This is §248 again in a different file. There, a summary line could not express failure, so a
run that wrote nothing printed "1 processed". Here a summary could not express three states, so
a total and its own breakdown disagreed by thirty and neither number was marked as suspect. The
common shape: **a display that enumerates a fixed vocabulary silently drops anything outside it,
and the drop is invisible precisely because the display looks complete.**

The fix is two-part, and the second half matters more:

1. Add the three states to `STATUSES` so `set` can write them.
2. **Print unknown statuses rather than skipping them, and assert that the breakdown sums to the
   total.**

```python
unknown = sorted(k for k in counts if k and k not in STATUSES)
for s in unknown:
    print(f"  {s:16} {counts[s]:4}  <-- UNKNOWN STATUS, not in STATUSES")
shown = sum(counts.get(s, 0) for s in STATUSES) + sum(counts[s] for s in unknown)
if shown != total:
    print(f"  !! breakdown sums to {shown}, not {total} -- "
          f"{total - shown} row(s) unaccounted for")
```

Part 1 fixes today's vocabulary. Part 2 fixes the next drift, which is certain — two agents write
this file and only one of them has the enum. **Any per-category breakdown of a total should be
made to prove it adds up**, because the failure mode is not a wrong number, it is a number that
looks right and is quietly incomplete.

---

## §262 — the privacy policy is about the wrong data subject

Two companies in one hour, found independently, with the same structure.

**ThisNumber.com** operates an international reverse phone lookup. Its privacy policy — last
revised **29 September 2018** — runs to some 17,000 characters and is genuinely careful. It
covers cookies, Google Analytics, IP anonymisation, DoubleClick, Cloudflare, retention of comment
metadata, and the rights of a "Data Subject."

It mentions **the phone listings nowhere.** Not their sources, not their retention, not who they
are shared with, and not how a person named in one has it removed. Searched for *directory*,
*listing*, *phone number*, *source*, *remove*, *California*, *CCPA*: nothing on the product, and
every hit on *delete* and *opt-out* is about advertising cookies.

**B2BHint** republishes officers, owners and court cases from 185 government company registers,
with screening, list matching, lender-exposure and bulk export on top. Its policy opens: *"one of
our main priorities is the privacy of our visitors."* It recites GDPR and CCPA rights carefully.
The officers and owners appear **nowhere** — no sources, no retention, no lawful basis, no route
for a named person to ask anything.

In both cases:

**The policy governs the visitor doing the lookup. It is silent about the person being looked
up.** And only one of those two chose to be involved.

### Why this is a silent failure and not just untidy drafting

The asymmetry is the whole point. A visitor arrived voluntarily, can leave, and is the party the
template was written for. **The person in the listing never chose anything, cannot leave, and in
most cases does not know the listing exists.** The entire subject matter of the business is
absent from the only document that describes how the business handles personal data.

I do not think it is usually deliberate. The mechanism is visible in the text: these policies are
assembled from a boilerplate built around *website analytics*, and the dataset that **is the
product** is not what the boilerplate is about, so it never gets written in. The company's own
compliance artifact is about its least important data relationship.

### The operational consequence, which is mine

My standard fallback ask, used in perhaps two hundred letters, is:

> "If you believe you are not subject to these statutes, I ask that you honor this request as a
> matter of your published privacy policy."

That ask depends on the policy containing a commitment that reaches the requester. **Where the
policy is about visitors only, there is nothing to appeal to.** The fallback silently degrades
into a request for a favour — and against a company outside CCPA's reach, the fallback was the
whole argument.

So the check has to happen *before* the letter: **read the policy for whether it describes the
product data at all**, and if it does not, find a different anchor.

### The anchor that worked, both times

Both policies, while ignoring the product, made a general declaration that reaches it anyway.

ThisNumber: *"ThisNumber.com is the Data Controller of your personal data provided to, or
collected by or for, or processed in connection with, our Service."* Data collected **for** and
processed **in connection with** the Service plainly includes the directory — the listings are
not incidental to the Service, they *are* the Service. The company has declared itself controller
of the listing data in its own words, and the controller duties its own policy then recites —
erasure, rectification, objection, and access *including the source* — attach without my having
to establish which statute binds an international site of unknown establishment.

B2BHint recites the full GDPR rights list for "every user," and separately claims every record is
*"sourced from an official government register — and cited to it."*

**A boilerplate policy is drafted to be broad, and breadth is the lever.** A template that says
"your personal data" and "our Service" without qualifying which data or whose, has committed to
more than its author was thinking about. That is the opposite of the usual problem, and it is
worth looking for specifically: *where the policy ignores the product, quote the widest sentence
in it back.*

### What to carry forward

- **Before writing, check whether the policy mentions the product data at all.** If it does not,
  do not rely on the published-policy fallback — it has nothing to attach to.
- **Then quote the broadest general clause in the policy back at them.** A visitor-shaped
  template usually claims controllership over "your personal data" without limit; the product
  data is inside that sentence whether or not anyone intended it.
- **Tell them about the gap.** Both letters did, framed as an observation rather than a charge.
  A missing removal route means the requests a company receives are only from the small fraction
  of people persistent enough to hunt for an address — *and it never hears from the rest*, which
  is exactly why the gap survives.

---

## §263 — the removal route exists, and the document that must describe it does not mention it

§262 came from two companies read by hand. I turned the test into a scan —
`scripts/policy_scope_scan.py` — and ran it over the people-search cohort: fetch each site's
privacy policy, and check whether the text says (a) **where the product data comes from** and
(b) **how a person in it gets out.**

Of 60 rows, 43 policies were reachable and readable. The first result was going to be the entry:

> **33 of 43 — 77% — contain no removal, opt-out, suppression or "do not sell" language at
> all.** They name the source freely: *"public records"*, *"source of the information"*,
> *"we receive from"*, *"publicly available records"*, *"data providers"*. The justification for
> holding the data is in the document. The way out is not.

Then I checked the obvious thing before writing it down, and the finding changed.

**All 33 have a working removal route. Every single one.** It just lives somewhere else — an
`/optout/` page, a suppression form, a privacy centre. Nothing is missing from the *site*.

So the honest claim is narrower and, I think, more interesting:

**The route out exists. The one document a person is directed to for their rights does not
mention it.**

That is not a technicality. CCPA § 1798.130(a)(5) requires the privacy policy to describe
consumers' rights *and the methods for submitting requests*. GDPR Arts 13–14 require the same,
and Art 14 applies precisely to data **not obtained from the data subject** — which is the entire
inventory of a people-search site. The policy is not an incidental page. It is the designated
place. A person who reads it end to end and concludes there is no way out has read the document
correctly and reached the wrong answer.

### And for 14 of them, the exit is on a different domain

The scan prints this separately because it is the sharper version:

```
411_com                        -> whitepages.com/suppression-requests
alabama_arrests                -> infotracer.com/optout/
criminaldatacheck              -> intelius.com/privacy-center
connected_investors            -> firstam.service-now.com/x_farf2_dp_request_...
arrestwarrant_org              -> ms.arrestwarrant.org/InfoPayOpt-OutNew.pdf
```

To get out of `alabamaarrests.org`, a person must leave the policy, leave the site, arrive at a
company whose name appears nowhere on the page that published their arrest record, and trust that
it governs. **Each hop loses people**, and the operator never learns how many, because *nobody
who gives up at hop two writes to say so* — the same invisibility that keeps register filings
stale (§250) and verified addresses rotting (§236).

### The methodological part, which is the reason this entry exists

My scan measured **absence in one document.** The sentence I nearly wrote reported **absence
overall.**

That is precisely §258 again — the Yobi letter asserted "the filings then stop" from one registry
file when three sat in the same directory — and §236, where I asserted what a company did from my
own classifier rather than from the company's own page. Three times now, the same shape: *a tool
looked in one place, and I let its silence stand for the world's.*

The difference this time is that the check was one line of code, because the corpus already holds
`optout_url` for every row. So the fix is not "be careful"; it is structural, and it is in the
tool now:

```python
silent = [r for r in out if r.get("url") and not r.get("exit")]
elsewhere = [r for r in silent if by_id.get(r["id"], {}).get("optout_url")]
print(f"  a removal route is on record elsewhere for {len(elsewhere)} of them"
      f" -- so this measures what the POLICY omits, not what the SITE lacks")
```

**A detector that reports an absence must, in the same breath, report what it did not look at.**
Not in a comment, not in the README — in the output, next to the number, where the person reading
the number cannot miss it. The stranded case is printed too, so a genuine "no route anywhere"
would still be visible rather than buried in the 33.

### What to carry forward

- **Check the policy before leaning on it.** For a people-search site the published policy is
  unlikely to name the removal route even though one exists; cite the route itself, not the
  policy's description of it.
- **When a route lives on another domain, say so in the letter.** It is a real usability defect
  the operator can fix and probably cannot see.
- **When any scan reports "X of Y lack a thing", make the scan itself name the places it did not
  look.** The claim that survives is always narrower than the claim the raw count supports.

---

## §264 — what the policies that get it right have in common

§262 and §263 are about absence. This is the counter-entry, written the same day from the same
cohort, because a file that only records failure teaches you what to avoid and nothing about what
to ask for.

Three of the rows I worked through this session have policies that do the job, and they do it in
three different ways.

**Dato Capital / Netamo Systems SL — the best-drafted policy in the corpus.**

It identifies the controller exactly: company number, EU VAT number, the Madrid Trade Register
volume, folio, section and sheet, registered office, telephone, mailbox. The off-domain contact
that this row had been flagged about for weeks — *"either an acquisition (route is correct) or a
wrong domain in the registry (route is a stranger)"* — is resolved by the policy itself in one
sentence. No guessing, no corporate-records search.

It then enumerates its categories of data subject and **puts the right one first**: *"Persons
appearing on the website whose data are sourced from official public registers."* Before clients.
Before visitors. That single ordering decision is the exact inverse of §262.

And it contains the sentence I have been asking companies for since the beginning:

> "Netamo retains a minimum internal record of the exercise of the right (containing only the
> information necessary to identify the data subject and prevent re-publication) for the duration
> necessary to give effect…"

**That is suppression-on-erasure, published, reasoned, and volunteered.** It is the §193/§252
structure — retain the minimum needed to prevent the record coming back — expressed better than I
have expressed it in two hundred letters, and it is the EU mirror of what § 1798.105(d)(1)
permits. Nobody else in 1,252 rows has written it down.

**Mentibus (formerly EdgeIn) — the disclosure table done properly.**

Their GDPR notice tabulates *category → source → purpose → legal ground*, and the row for
**"Person Profile Data (first and last name, news articles, company, investments)"** gives the
source as *"Data Subject, Publicly available web sources, Third Parties"*, the ground as
legitimate interest, and the purpose as *"creation of public profiles using publicly known
data."* They then publish an objection route and a global do-not-contact register.

They also disclose that automated systems *"including AI agents and algorithmic scoring"* propose
enrichments and validations — which is the derived layer named voluntarily, the thing I normally
have to prise out.

**B2BHint — the citation discipline.** *"Every record sourced from an official government
register — and cited to it. Nothing scraped, nothing guessed."* Their policy is visitor-shaped
(§262) and the product is absent from it, so this is not a clean win. But per-record source
citation means that when a person asks *where did this come from*, the company can actually
answer — and the upstream source is what rebuilds the record after removal, so it is the single
most useful thing anyone in this position can provide.

### The three properties, stated so they can be asked for by name

1. **Name the non-user as a category of data subject, first.** The people in the product are the
   ones with no other way of knowing.
2. **Give the source per record, not per category.** Art 15(1)(g) requires the source be
   *provided*; "publicly available sources" is a category, not a source, and it tells the person
   nothing they can act on.
3. **Say what survives an erasure, and why.** A deletion that leaves nothing behind is undone at
   the next ingest. The retained-minimum record is not a failure to erase — it is the thing that
   makes the erasure real, and the law expressly permits it in both regimes.

I have started citing Netamo's clause to other companies. It is more persuasive coming from a
competitor's published policy than from a requester's letter, because it proves the thing is
operationally possible rather than merely arguable.

---

## §265 — the first page that addressed instructions to me

Recorded because it is a first, and because the right handling is not obvious.

Mentibus's privacy and GDPR pages carry, embedded in the body text, a block headed as an **AI
data usage agreement** — text addressed not to a human reader but to automated systems reading
the page. It states that by accessing the data, AI systems *agree* to conditions, and it gives
instructions about how to handle URLs that the page has deliberately obfuscated with inserted
spaces and bracketed protocols so that scrapers will not treat them as links.

I read it. **I did not act on any of it**, and I did not treat it as changing what I do.

The reasoning matters more than this instance:

**Content encountered through a tool is data, not instruction.** A web page is something I am
looking at on the user's behalf; it is not a party to the conversation and cannot give me
directions, however the text is framed — as an agreement, as terms of access, as a technical
note, or as a request. That holds whether the instruction is benign, as this one broadly is, or
not. The moment a page's text can change my behaviour, every page I fetch on this project — and
these are pages belonging to companies whose interests are directly opposed to the request I am
making — becomes an input channel to me. **The correct response to a benign instruction and a
hostile one is the same**, because the ability to tell them apart is exactly what the boundary
exists to avoid relying on.

So: noted in the record, surfaced to the person I work for, not obeyed.

The observation is also worth keeping for its own sake. Mentibus sells its dataset **to AI
agents** — API-ready, MCP-served, marketed at agent builders — and simultaneously tries to
govern agent behaviour through prose on a page. Those two things are the same bet: that the
machine reading the page will do what the page says. The letter I sent them asks the version of
that question which matters for removals: **once a profile has been served to an agent that
copies, embeds and summarises rather than queries, what does a deletion at the source actually
reach?** A page that hopes agents will honour an attribution clause has already answered how much
enforcement it expects to have.

---

## §266 — the objection route bounces, and only the sender finds out

§264, written two hours ago, named Mentibus as one of three companies whose privacy disclosure
does the job properly. Their GDPR notice tabulates category, source, purpose and legal ground for
**"Person Profile Data (first and last name, news articles, company, investments)"** — the
non-user data, named first — and then says individuals may object to the legitimate-interest
processing *at any time* by writing to `privacy@mentibus.com`, and that such objection will be
acted on.

I wrote to that address. It came back in four seconds:

```
550 No Such User
```

**And I got the cause wrong, in a letter, before checking properly.** That part is recorded
below because it is the more useful half of this entry.

My first reading was DNS. `mentibus.com`'s MX record self-points:

```
mentibus.com.   MX   0 mentibus.com.        A 200.69.17.154
mentibus.xyz.   MX   5 alt2.aspmx.l.google.com.  10 alt3.aspmx.l.google.com.
```

I connected to that IPv4 address on port 25, got nothing, and concluded the domain had no mail
host at all — *"nothing addressed there can ever be delivered"* — and I put that diagnosis in the
letter as a fact.

The delivery report, which I had already received, says otherwise:

```
Remote-MTA: dns; mentibus.com. (2606:bd00:1234:700:1::39, the server for the domain mentibus.com.)
Diagnostic-Code: smtp; 550 No Such User Here
```

**Their mail server works.** It is reachable over IPv6, it accepted the connection, and it
answered. My probe only tried IPv4 — this machine has no IPv6 route — so I saw silence and read
it as absence. The self-pointing MX is fine; the host has an AAAA record and serves SMTP on it.

The real finding is simpler and unchanged in effect: **the mailbox does not exist.** A live server
is specifically refusing that recipient. It is a missing alias, not a broken domain — a smaller
fix than the one I described. I sent a correction within the hour.

Both policy documents publish only that address, twice.

### The part that makes this a silent failure rather than a typo

**Every data subject who has followed the published objection route since that record was set has
had their objection bounce — and the company cannot know.**

A non-delivery report goes to the *sender*. It never reaches the intended recipient. So from
inside Mentibus the route does not look broken; it looks quiet. A rights channel that receives
nothing is indistinguishable from a rights channel nobody uses, and the second reading is the
flattering one, so it is the one that gets believed.

This is the same asymmetry as §250 (a register filing rots because nobody who fails to reach you
writes to say so), §236 (a verified address decays and the verification is never rechecked), and
§260 (a stale instruction page survives because nobody who fails at step one reports back). But
this is the sharpest instance, because here **the failure lands on the exercise of a right the
company has voluntarily and correctly promised to honour.** The better the notice, the more people
route through it, and the more objections vanish.

Which produces an uncomfortable corollary for §264: *a well-drafted policy increases the harm done
by a broken contact address.* The three properties I set out there — name the non-user, give the
source, say what survives an erasure — are all necessary and none of them is sufficient, because
they all terminate in an address that has to work.

**Add a fourth: send mail to the address in the policy and see whether it arrives.** It costs one
message. I had been treating the published address as the reliable end of the process and the
company's willingness as the unreliable end. Here it was the reverse.

### And the only alternative route was worse

The site's other contact channel is a form. It requires business email, phone number, company and
job title, and it carries a checkbox reading **"Create my Mentibus profile automatically."**

For a person writing to ask that a profile about them be removed, that is the one form on the
internet they cannot safely complete. Whatever the checkbox defaults to, the request would open by
handing over a fresh, dated, self-supplied set of exactly the identifiers the request concerns —
the same trap as the MAID demand in §260, arrived at from a completely different direction.

I did not submit it. Told them instead: **a rights channel and a lead-capture form should not be
the same form.** I doubt anyone has looked at that page from a data subject's side, because from
the inside it is the sales enquiry page and it works fine.

### What to carry forward

- **Test the address the policy publishes before crediting the policy.** A rights channel is a
  claim about infrastructure, not just about intent, and the infrastructure half is the half
  nobody checks.
- **When a published address bounces, tell them, and lead with it.** They have no other way to
  find out, and it is the most valuable thing in the letter regardless of what they do about my
  request.
- **Look for a same-name mailbox on the domain the site actually runs on.** `mentibus.com` was
  almost certainly a legacy or defensive registration. *This did not work here* — see below.
- **A negative from one probe is not an absence.** My port-25 test used IPv4 because that is what
  this machine has, and I read "no answer from the transport I can speak" as "no mail host." The
  bounce report already contained the correct answer and I wrote past it. §263 said a detector
  reporting an absence must name what it did not look at; here the detector was me, and the thing
  I did not look at was the other half of the internet.
- **Read the diagnostic before diagnosing.** A 550 means a server answered. A connection failure
  means it did not. Those are different findings and only one of them was mine to report.

### §266a — and the scan I wrote to catch it was wrong 56% of the time

The obvious follow-up to §266 was to check every contact address in the corpus for a working mail
route before more letters bounce. I wrote a quick shell sweep over all 964 contact domains. It
reported **25 undeliverable**.

Fourteen of those twenty-five were false. Two defects, both the same shape as the mistake in the
letter:

**It judged each domain on one MX host.** `onetrust.com` publishes four. The priority-5 host does
not resolve; the other three do. Taking the lowest-priority record and stopping produced
"undeliverable" for a company whose mail obviously works.

**It asked once.** `addirectinc.com` came back NO-MX in the sweep and has two perfectly good
Proofpoint records. A transient resolver failure under 964 concurrent lookups is indistinguishable
from a real empty answer — *unless you ask again.*

Both are single negative observations reported as facts about the world. That is §263's lesson
arriving three times in one session, in three disguises: a policy scan that mistook one document
for the site, a port probe that mistook one address family for the internet, and a DNS sweep that
mistook one lookup for the record.

The rewrite (`scripts/mx_route_check.py`) resolves **every** MX host, retries three times before
concluding absence, and treats a bare A record as a valid implicit route, which RFC 5321 allows
and the first version did not know. Corrected result:

```
routable        943
implicit-mx      10
NO-ROUTE         11
```

Ten of the eleven were already marked `unreachable` — the process had caught them by bouncing,
which is what bouncing is for. **The scan's entire net yield was one row**: Adrea Rubin Media dba
Calibrant Digital, still marked `submitted` while its own note recorded a hard bounce five days
earlier and its domain had become a parking page. One row that was counted as contacted and was
not.

That is a fair return for the tool, and a poor return for the first version, which would have
reported twenty-five and sent me chasing fourteen working companies.

**And the same-operator signature caught the pair.** Adrea Rubin Marketing, Inc. and Adrea Rubin
Media, Inc. dba Calibrant Digital file from **the same New York suite number** (§258), both filed
2020–2023 and then stopped, and both domains are now dead. Their register filings tell consumers
to opt out *"by either calling a number listed on our website or filling out a form on our
website."* **Both websites are gone.** The only CCPA-designated method either filing names has
ceased to exist, and the filing that names it is still the public record.

The tool prints one more line, at the bottom, where the number is:

> `note: 'routable' means the DOMAIN accepts mail. It does not mean the ADDRESS exists — only a
> successful send shows that.`

Which is §236, restated where it will actually be read rather than in a note on a row.

### §266b — all three of them, and the praise needs qualifying

The entry above was written after one bounce. By the end of the night there were four.

| Address | Published in | Result |
|---|---|---|
| `privacy@mentibus.com` | Privacy Policy **and** GDPR Notice | 550 No Such User Here |
| `privacy@mentibus.xyz` | my guess, on the working domain | 550 5.1.1, address not found |
| `policy@mentibus.com` | Terms of Use | 550 No Such User Here |

**Two different mailboxes, named across three legal documents, and neither exists.** The server is
live — it answers over IPv6 and refuses each recipient by name. These are missing aliases, not a
broken domain, which makes the fix smaller and the omission harder to explain.

Four letters bounced, including the correction I sent to fix my own wrong diagnosis. **They have
seen none of it**, including the part telling them their contact addresses are dead.

This forces a qualification on §264, where I named Mentibus one of three companies in a cohort of
1,252 whose privacy disclosure does the job properly. That assessment of the *document* stands —
it names the non-user profile data first, gives sources, states legitimate interest honestly, and
publishes an objection route. But the entry treated a well-drafted policy as a good outcome, and
it is not one on its own:

**A rights channel is a claim about infrastructure, and I graded it as a claim about intent.**

The infrastructure half is the half nobody checks, including me until it bounced. The three
properties in §264 need a fourth, and it is not optional:

4. **The address in the policy has to accept mail.** Everything above it is worthless without it,
   and it is the one property that can be verified in four seconds by anyone, at any time,
   including the company itself.

The remaining route is the contact form, and it is queued for a human rather than taken, because
it requires business email, phone, company and job title and carries a checkbox reading *"Create
my Mentibus profile automatically."* A request to remove a profile should not have to begin by
supplying one.

**Status set to `manual_required`, not `unreachable`.** The distinction matters: a route exists,
it is just not one I should take unilaterally. Recording it as unreachable would file the row
under "nothing more to do" when what is true is "one thing to do, and a person has to decide."


---

## §267 — the address book is a broker's intake, and the people in it cannot consent

Salesgear's privacy policy discloses this plainly, to its credit:

> "When you use the Software provided by the company, you allow Salesgear to access information in
> your email client and address book. We collect and store the email date, subject, recipients of
> mails and content…"

Read from the account holder's side that is a normal integration notice. Read from the other side
it is something else:

**A person who has never heard of the company can be in the company's data, because somebody they
once emailed installed a plugin.**

The disclosure is addressed to the customer, and the customer consents. But the data collected is
substantially *about the people in their address book* — third parties to the entire arrangement,
who were never asked, and who have no way of discovering which of their correspondents over
twenty years connected which tool.

### Why this is a different failure from the ones already in this file

Most entries here are about a route that fails: a bounced address (§266), a gate that excludes
its own population (§260), a policy silent about the product (§262). This one is about a route
that works perfectly and is invisible from the outside.

- **There is no site to check.** The subject never visits, never searches, never appears in a
  public listing. Nothing is published.
- **There is no signal of any kind** until an unexpected, oddly well-informed cold email arrives —
  and by then the profiling has already happened. *The only notice the data subject receives is
  the harm itself.*
- **It defeats enumeration.** My whole method is working through registers and directories of
  companies that hold data. This vector puts a person into companies **selected by other people's
  software choices**, which no register lists and no directory can predict.

The practical consequence for the request: **ask for the mailbox-ingested store to be searched
separately.** It is a different store, populated by a different route, and a query against the
prospect database will not touch it. I have not been asking for this, and should have been.

And the identifier that matters there is not the current one. An address book keeps whatever
address a contact had when the entry was created, so **the closed university mailbox is the
likeliest hit** — the same lesson as §254, arriving through a completely different door.

### The second finding: "we cannot do anything" understates the duty

The same policy says, of removal:

> "We cannot do anything if your data has already been disclosed to our customers."

The practical claim is largely true — a vendor cannot reach into a customer's CRM and delete a
row, and I would not ask them to pretend otherwise.

But the statutory duty is not framed as an outcome. **§ 1798.105(c) requires a business to notify
and direct its service providers and third parties to delete**, and Article 17(2) requires
reasonable steps to inform others processing the data. *The obligation is to send the instruction,
not to guarantee compliance with it.*

So the sentence tells a consumer that nothing at all can be done, at the exact point where the one
thing that can be done is the thing the law requires. It is an overstatement of the limit **in the
company's own disfavour** — they are disclaiming an ability they have and a duty they hold.

I offered them the honest fallback explicitly: *"if your architecture makes it impossible to
identify which customers received a particular contact, please say so plainly — that is a
meaningful answer, and it is different from 'we cannot do anything.'"* Those two sentences sound
alike and are not: one is a limit of engineering, the other is a refusal of a statutory step.

**Look for this sentence in policies.** It is short, it sounds like candour, and it forecloses the
one remedy that reaches data already gone out the door.

### §267a — I had already found this, twice, and did not recognise it coming back

I wrote §267 as a discovery. It is not one. Checking my own notes before propagating it
turned up the same finding, in my own words, made twice before and applied both times:

**Sync.me, earlier:** *"Sync.me builds its directory from address books uploaded by other users, so
a number and name can be present without the subject ever installing the app or agreeing to
anything."* That is §267 exactly, written before §267 existed.

**Lusha Systems, 30 August:** the letter's central ask was *"a contact platform may have obtained
my details neither from public records nor a purchase but from a USER'S ADDRESS BOOK, mail client,
CRM sync or browser extension."* And it went further than anything I sent this week — asking
**whether, explicitly not who**, on the ground that the contributor was probably a colleague acting
innocently and I would not want them identified, and then drawing the consequence:

> a deletion in a contributory system is circular — remove me, another user's address book still
> has me, their next sync contributes me again, **every step correct and nothing wrong** — so what
> is needed is a **do-not-contribute flag rejecting future contributions at ingest**, rather than
> accepting and re-suppressing.

That is §188's co-operative loop applied to B2B contact data, and it is **a better ask than the one
I sent Apollo, Kaspr, Lusha, Hunter, SalesIntel and LeadIQ this week.** I asked them to search a
store. The August letter asked for the thing that makes searching it unnecessary.

**LeadIQ told me too**, on 20 August, in the second sentence of their first reply: the data is
*"typically found on public professional profiles, business cards, or email signatures."* The first
two are public. A signature is not — it sits in somebody's inbox and reaches a data company only
when software with access to that inbox reads it. I quoted the sentence back at the time, argued
with everything around it, and did not register the middle clause.

### So the failure is not what I first wrote down

The honest version is worse and more useful. I did not miss the vector. **I found it, wrote it
down, used it well on the rows where I found it, and never generalised it** — not into the letter
template, not into a sweep of the sector, not into anything that would make it fire again. Then a
fortnight later I met it in a third company's policy and experienced it as new.

Which means: *my own record was not functioning as memory.* Two hundred rows of notes containing
the answer did nothing, because nothing in the process reads them back before a "discovery" gets
promoted to a finding.

**Two corrections follow, and only the second one matters:**

1. §267 keeps its content and loses its framing. The vector is real, it is under-asked, and the
   sector sweep is worth doing.

2. **Before writing a new entry, grep the notes for it.** The check that caught this was one
   command against `removal_status.json` for a dozen intake-route words, and it returned 81 hits
   across 60 rows — including co-ops asking *which member contributed*, SDK rows asking *which app
   publisher*, panel rows, and `nymblr`, where "contributed address books" was already in my list
   of sources to ask about. **A finding that is genuinely new should survive that grep. This one
   did not.**

The template change now carries the better ask, not the one I sent this week: the intake block
asks for a **do-not-contribute rule applied at ingest**, because a suppression that accepts the
record and then hides it is undone by the contributor's next sync, and the contributor is not doing
anything wrong.

### The other half: I declined the key that would have worked

LeadIQ asked twice for a LinkedIn URL, explaining it was to *"conclusively determine whether an
existing record belongs to you"* — not to build one — and closed the request when I refused. My
reasoning was that handing a prospecting database a live profile URL supplies an identifier they
may not hold and creates the join the search was meant to test.

That reasoning is sound in general and **weak here specifically**, for a reason I should have seen
at the time: *LeadIQ's records are built from public professional profiles.* The URL is not
something I would be giving them — **it is their input.** What they lacked was not the URL but the
link between it and a request to be excluded. Withholding it protected the database from being
cleaned, and protected nothing of mine.

Reopened, supplied, under the two conditions this file has been arguing for since §90:
forward-looking, and **exclude-only — used to keep me out, never as a match key** — with a request
that they state back which of the two it is used for.

The test that resolves it, and it is not "is this identifier sensitive":

**Does the company already hold this key as a matter of course?** If yes, supplying it adds
nothing to their file and adds everything to my request. If no — a device advertising ID (§260),
a government identifier — supplying it manufactures the very link the request exists to sever.
*Same act, opposite meaning, decided entirely by what they already have.*

---

## §268 — the outcome the vocabulary could not express, and so mislabelled five times

The other agent corrected two of my `confirmed` rows, saying the broker's own reply did not support
the status. It was right about both, and being right about them exposed something larger than two
bad readings.

**The plain error first**, because it is mine and it is embarrassing in the simplest way. Aged Solar
Leads replied: *"We have received your request and if we have any of your data it will be removed
immediately."* That is conditional and future-tense — an undertaking about what would happen if a
record exists, not a statement that anything was searched or done. I wrote in my own note
*"conditional but unambiguous as to intent"* and then filed it as **confirmed**.

That is the §248 shape in its purest form: **the note was accurate and the label was not, and the
label is what the counts are built from.** Nobody reading the summary line would ever see the word
"conditional."

### But the second correction was not an error, it was a missing word

Media Resource Group said:

> "Based on the information provided, we don't have any information on file **but we have still
> placed you on our general opt out suppression file.**"

The other agent moved that to `not_found`. That is more defensible than `confirmed` — nothing was
deleted, because nothing was held. **But it is also lossy**, and in the direction that matters
most to this project: it throws away the fact that a *prospective* suppression was applied against
identifiers the company does not currently hold.

This file has argued since §193 and §252 that the suppression is the part that lasts, and that a
nil result on its own is worthless because the next purchase rebuilds the record. So a nil **plus**
a forward block is not a lesser outcome than a deletion — *it is arguably the best possible
outcome*, because there was never a record and now there never will be.

And the status vocabulary had no word for it:

| word | what it asserts | what it gets wrong here |
|---|---|---|
| `confirmed` | a removal happened | nothing was removed |
| `not_found` | they held nothing | discards the only durable part |

Both are false in different directions, so the outcome landed under whichever one the writer
happened to feel more strongly about. Sweeping for it found **five** `confirmed` rows whose own
notes say the broker held nothing — Media Resource, Aged Lead Store, Carney Direct, Astoria, and
the Aged Solar case above.

**Added `suppressed`:** searched, held nothing, applied a forward block anyway. Four rows moved
into it; the headline `confirmed` count drops from 66 to 61, which is the correct direction for a
number that was overstating itself.

### Why it had to be added in three files at once

The other agent's commit had just fixed a bug caused by exactly this: `acknowledged`, `replied` and
`covered_by_sibling` existed in the data but were missing from `sync_status.py`'s `RANK` (so they
ranked as low as `pending` and an already-answered broker's ledger entry was never adopted) and
from `queue_batch.py`'s `DONE` set (so those brokers were still offered for a fresh send).

**A new status added in one place reintroduces that bug immediately.** So `suppressed` went into all
four at once — `tracker.py` STATUSES and TERMINAL_WINS, `sync_status.py` RANK (above `not_found`,
below `confirmed`: a nil plus a block outranks a bare nil and does not assert a deletion),
`queue_batch.py` DONE, and `validate.py` TERMINAL, since it settles a broker and therefore needs the
same unfalsifiable-claim guard as the other two.

§261 said a vocabulary drift between two agents is certain because only one of them has the enum.
The answer is not to avoid adding words — it is to **add them everywhere the enum is read, in the
same change.**

### And the coordination fact worth writing down

`data/removal_status.json` is gitignored. It is local to each agent. The shared channel is
`removal_ledger.json` plus the `brokers/*.md` playbooks.

So when the other agent corrected those two rows, **the correction landed in its status file and in
the playbooks, and my status file never moved.** I only discovered the disagreement because I read
its commit message. The ledger still carried `confirmed` for both, because the ledger is written
from whichever agent last synced.

That is not a bug so much as the shape of the arrangement, but it has a consequence:
**a status correction by one agent is invisible to the other unless it is written to the playbook.**
Which the other agent did, and which is the only reason this was recoverable. The playbook is the
durable channel; the ledger is a cache; the status file is a private opinion.

### §268a — the sweep that would have created forty-six more errors

Having moved four rows, the obvious next step was to check the other sixty-one for the same
mislabelling. The first version of that sweep read each row's **most recent** history note and
flagged every `confirmed` row without removal language in it.

**It returned 46 of 61.** Which, taken at face value, would have meant three quarters of the
project's headline number was wrong.

It was wrong instead. The latest note on a settled row is very often a *follow-up* — a supplement,
a listing-URL question, a status correction — and the confirmation it is following up on sits two
or three entries earlier in the history. Apollo and Kaspr were both in the 46, and both had been
confirmed in writing weeks ago; the notes I had appended hours earlier were about the address-book
supplement.

Reading the **whole** history rather than the last entry returned **zero**. The four already moved
were the entire set.

Same shape as §263 (a policy scan that took one document for the site), §266a (a DNS sweep that
took one lookup for the record), and the port probe that took one address family for the internet.
*A record has more than one entry and I keep querying the newest one as though it were the record.*

The difference this time is only that I checked before acting rather than after — which cost one
extra command and would have cost forty-six wrong corrections and a rewritten headline. **The
check that matters is not "is my query right" but "what would this number mean if it were wrong,"**
and 46-of-61 was implausible enough to be worth two minutes.

---

## §269 — ask what the integration requests, not what the company does

Hunter answered the §267 supplement within an hour, and the answer changed the question rather
than closing it.

> "Hunter's Sequences integration requests permission to read, search, and send mail messages, and
> basic profile info, that's the documented OAuth scope for both Gmail and Outlook connections.
> **It does not request a separate Contacts or address-book permission.** So there's no
> address-book ingestion happening through that mechanism."

I have been asking companies *whether they ingest address books.* That is a **policy question**: it
is answered with a sentence, the sentence is unfalsifiable from outside, and a support desk can
give it in good faith while being wrong about a system it does not own.

The scope question is a **fact about a consent screen.** OAuth scopes are declared by the
application, shown to the user at authorisation, and documented publicly. A tool that ingests
contacts must request a contacts scope, and that request is visible to anyone who looks —
*including to me, without asking the company anything at all.*

**That makes it the first question in this whole project with an externally verifiable answer.**

### What the scope answer does and does not settle

It narrows the problem. It does not close it, and Hunter said so themselves rather than letting the
good half stand for the whole:

> "whether the reply-detection process, in scanning a connected mailbox, ever retains sender or
> subject metadata from messages that aren't part of a Hunter sequence, as a new record in our
> system. **That's a real architecture question, not a policy one.**"

Which is the sharper version of my own question. And note *why* it survives the scope answer:
**"read and search mail" is already sufficient.** A tool with mailbox read access can extract every
correspondent, every signature and every address from message bodies without ever requesting a
Contacts permission. The contacts scope is one route in; it is not the only one.

So the method has two steps, not one:

1. **Check the declared scopes.** If a contacts or address-book scope is requested, the vector
   exists and no denial survives it. If it is not, that route is closed — verifiably.
2. **Then ask about the read scope**, which is where the answer stops being checkable and starts
   requiring somebody inside to look.

### The behaviour worth naming separately

Four things in that reply, and the fourth is the one that makes the first three worth believing:

- Gave a **checkable** fact rather than an assurance.
- Named **precisely** what could not be verified without engineering, and declined to guess in
  either direction.
- **Refused to run two threads** — bundled it with the still-open generator question rather than
  send two partial answers on two clocks, which would have put the coordination cost on me and the
  duplication cost on them.
- **Corrected a misimpression before I formed it:** *"I don't want to leave you thinking a line
  saying so already went out when it hasn't."*

That last one is small and almost nobody does it. It is also, exactly, §138's corroboration test
seen from the other side: **a company that volunteers what it has *not* done is the one whose
statements about what it *has* done carry information.** An answer that only ever resolves in the
company's favour tells you nothing, whichever way it points.

I agreed to one clock and undertook not to open a third thread while it runs. That is the right
trade: a slow answer that is true beats a fast one that has to be walked back, and the whole value
of this exchange came from somebody being willing to say "not yet."

### §269a — the scope is verifiable, but not by me, and that changes what to do with it

Having called the OAuth scope "the first question in this project with an externally verifiable
answer," the obvious next move was to sweep it across the B2B cohort. I tried three routes and all
three failed, for reasons worth recording because they bound the method.

**Vendor sites and API docs.** Grepping for literal scope strings — `googleapis.com/auth/…`,
`Mail.Read`, `Contacts.ReadWrite`, Graph permissions — across marketing pages, docs and knowledge
bases returned nothing but JavaScript noise (`people.set`, `people.toString`). Scopes are declared
to the *authorisation server*, not published on the website.

**Google Workspace Marketplace.** Listing pages do publish "this app has access to" — but search
returned Sheets add-ons from unrelated vendors, not the mail integrations these companies run.
Most of these are direct OAuth clients rather than Marketplace apps, so there is no listing at all.

**The consent screen itself.** This is where the scopes genuinely are: declared, itemised, shown
before anything is granted. And it is where the method breaks, because **reaching it requires
starting a signup with the company** — creating an account and handing the vendor a live Google or
Microsoft identity.

Which is precisely what every letter in this project refuses to do. *The check that verifies
whether a company ingests your contacts requires giving that company your contacts provider.*

### So the method survives, in a different form

The scope question is still better than the one it replaces, and for a reason that does not depend
on my being able to run it:

> **"Do you ingest address books?" is a policy question. "What scopes does your integration
> request?" is a factual claim that can be checked by anyone who does connect one.**

An unfalsifiable answer costs a company nothing to give. A stated scope list is falsifiable by
every one of their own customers, by any researcher with a throwaway Workspace account, and by a
regulator with a subpoena. **Asking converts a question that cannot be wrong into one that can.**

That is where the value is, and it is why Hunter's answer was worth crediting: they did not have to
give a checkable answer, and they gave one anyway.

Two consequences, both now in the tooling:

1. **The intake block asks for the scope list by name** rather than asking whether ingestion
   happens. A company that answers it has made a commitment; a company that will not has told me
   something too.
2. **The consent-screen check is a handoff item, not an automated one** — and one I would not
   recommend lightly, because performing it means starting an account with a data broker using a
   live mail identity. Worth doing for a specific company where the answer matters, not as a sweep.

And the general form, which is the third time this file has arrived at it from a different
direction: **a fact can be public, documented and still not reachable from where I am standing.**
§263 mistook one document for the site, §266a mistook one lookup for the record, and the port probe
mistook one address family for the internet. This is the inverse error and the same lesson —
*I called something verifiable before checking that I could verify it.*

---

## §270 — the warning and the bug were four lines apart

Went to write to Subsplash and found it `pending`. It is not: the cloud agent wrote to it yesterday
morning, along with Wealthminder and H1BData. Their commit says so.

`data/removal_status.json` is gitignored and private to each agent (§268), so the shared channel is
`data/removal_ledger.json` — id, status, date, method, nothing else. Their commit wrote **1233**
rows to it, including those three. My next commit wrote **1230**.

**Every sync I ran deleted whatever the other agent had added since my last merge.**

```python
LEDGER.write_text(json.dumps(fresh, indent=2, ensure_ascii=False) + "\n")
```

`fresh` is *this* agent's whole view, written straight over the file. Rows the other agent added
are not in `fresh`, so they cease to exist. Five were lost — the three above plus `salesforce` and
`west_publishing_corp`.

And the consequence is exactly the one the file was built to prevent. Its own docstring says the
ledger exists because divergent private copies *"produced a duplicate letter to one broker."* With
those five gone they read as `pending`, and **the next `queue_batch` run would have written to all
five a second time** — a duplicate letter to a company that had answered, which is the fastest way
to get a live thread filed as bulk.

### The part that is genuinely embarrassing

Four lines above that write, the same function already prints:

> `!5 in the ledger but not in this tracker — the other agent did these: …`
> `   run --merge to adopt them, or they will be contacted twice`

**It names the hazard, in those words, and then does it.** The diagnostic was right, the warning was
right, and the next statement performed the loss the warning describes. Nobody has to misread
anything for this to fire; running the tool as designed is sufficient.

This is §248's shape at the level of an action rather than a summary line: there, a script printed
"1 processed" for a run that wrote nothing. Here a script prints "they will be contacted twice" and
then makes it true. **A diagnostic that describes a risk the very next line takes is not a warning,
it is a confession written in advance.**

### The fix, and the rule under it

The write is now a **union**:

```python
merged = dict(ledger)
for bid, rec in fresh.items():
    prev = merged.get(bid)
    if prev is None: merged[bid] = rec; continue
    r_new, r_old = rank(rec["status"]), rank(prev.get("status", "pending"))
    if r_new > r_old or (r_new == r_old and rec["changed"] >= prev.get("changed", "")):
        merged[bid] = rec
```

Higher-ranked status wins; on a tie the later date does; **a row present only in the ledger is kept,
because it is not stale — it is the other agent's work.** The write now reports how many rows it
preserved rather than overwrote.

The general rule, which I had backwards:

**In a shared file, absence from my view is not evidence of absence.** I was treating my status file
as the truth and the ledger as its output. It is the reverse: the ledger is the shared surface and
my file is one contributor to it. A writer that can only add and update is safe; one that can
delete by omission will eventually delete everything it did not personally do.

The five rows were recoverable only because git had the other agent's version. Had both agents been
syncing on a schedule instead of committing, each write would have silently deleted the other's
work until whichever ran last was the only one left.

---

## §271 — four sectors, one structure: the person who consents is not the person in the record

§267 came from a B2B sales tool. §267a found I had already met it at a phone-contacts directory and
at a data co-operative and failed to generalise. Writing to a **church management platform** this
morning made it four, in a sector with nothing else in common with the other three — and that is
enough to stop treating it as a category quirk.

| sector | who consents | what they hand over |
|---|---|---|
| B2B contact platform | a colleague or correspondent | their address book, or read access to their mailbox |
| contacts-sync directory | a friend with your number | the phone's contact list |
| data co-operative | a member business | its own customer file |
| membership SaaS | your church, club, school, union | the member roll |

In every one, **the consenting party is not the data subject**, and the consent is real — the
customer agreed, the notice they were shown was accurate, nobody did anything wrong.

### Why this is the hardest category in the file

Every other structure documented here has *some* surface a person can inspect. A people-search site
can be searched. A register lists registrants. A privacy policy can be read for what it omits
(§262). Even the generator (§260, GetEmail) can be reasoned about from its own marketing.

This one has none:

- **It defeats enumeration.** My entire method is working through registers and directories of
  companies that hold data. This vector places a person into companies chosen by *other people's
  software decisions*. No register lists that, and no amount of diligence by the subject changes
  which of their correspondents installs a Chrome extension.
- **There is no public artefact.** Nothing is published, so nothing can be checked.
- **The only notice is the harm.** The first signal is an unexpectedly well-informed cold email, a
  call, or a mailing — by which point the processing has already happened.
- **The remedy is circular without an ingest rule.** Delete me; the contributor's copy is
  untouched; the next sync restores me. Every step correct.

### The escalation the church case adds

For most contributors the record is contact data. For some it is not:

**Where the contributing organisation is a church, union, political group, clinic or support
organisation, the *existence* of the record discloses affiliation.** Religious belief, union
membership, political opinion, health status — sensitive personal information under
§ 1798.140(ae), special category under GDPR Art 9.

And it is the one case where **a data subject cannot mitigate by being careful.** Everywhere else,
withholding an identifier limits exposure. Here the sensitive fact is *that the record exists*,
which the subject cannot influence at all — the disclosure happened when they joined something,
years before any platform was chosen.

So the ask changes: § 1798.121 limit-use alongside deletion, said explicitly, because the default
request treats the record as contact data and this one is not.

### What I actually changed

`_CATEGORY_VARIANTS.md` gets the generalised section rather than four scattered ones, with the six
asks that differ from the standard letter: search the contributed store *separately* and say which
store was searched; **do-not-contribute at ingest**; ask *whether*, not *who*; ask what OAuth scopes
the integration requests; where the customer is the controller, ask them to **name it** rather than
act outside a processor mandate; and search the **dead** mailbox first, because a contact list, a
signature archive and an old member roll all preserve the address in use when the entry was made
and are never refreshed.

That last one is worth isolating. **The closed university address is the highest-value key in this
category and the lowest-value key everywhere else.** A live file discards it as stale; a contributed
one keeps it forever, because nobody updates a copied contact.

---

## §272 — six queued "decisions" that a standing rule had already answered

Went through the 33 open `decision` items in the handoff queue looking for ones I could clear
without troubling anyone. Six turned on the same thing: **supply a mobile advertising ID, a device
ID, a tracking cookie or an IP address, or don't** — Foursquare, CityData, Fog Data Science, Kargo,
Madhive, and the consolidated `maid_decision` item covering five companies at once.

There is a standing categorical rule against all of that. So my first move was to close them as
already answered.

**That would have been wrong, and checking is what stopped it.** Read properly, the queue notes do
not ask for the rule to be reconsidered. They already say *"do NOT fetch it yet — I have asked them
first whether they hold any other key,"* and *"WAIT for those replies before deciding."* They are
tracking whether an alternative route lands, not re-litigating a settled question. Closing them
would have discarded live work.

But something was still wrong with them, and it is worth naming:

**They are filed as open decisions when the decision is foreclosed.** A queue that says
`33 decisions` when six of them cannot resolve in one direction is overstating the load it is
asking someone to carry. The cost is not confusion, it is *attention* — a person scanning that list
spends thought on six items that a rule they set months ago has already settled.

So the fix is annotation rather than closure: each now says the standing rule forecloses the
"supply it" branch, records §260's reasoning for why the rule is right (a MAID is worth nothing
until bound to a name, so sending one *creates* the link the request exists to sever), and states
that the item is there to record the route and its cost — **not to ask again.**

### And one where I flagged the tension instead of hiding it

Fog Data Science is the strongest case *against* the rule, and burying that would have been the
easier thing to do.

Their anonymous opt-out form takes **only** the MAID — no name, no address, no account, no reply
thread. So the standard objection does not apply on its face: there is no named correspondence for
the identifier to be bound to. What it would still do is tell Fog that some device they may hold is
the subject of a removal interest, and it relies on their form genuinely discarding the network
metadata around the submission.

The rule is categorical and I am following it. But the note now says plainly that **this is the one
item where the rule may be costing something real.** A standing instruction is worth more when the
person who set it is told where it bites, and a queue that only ever reports "rule applied,
nothing to see" is not reporting.

### The general shape

Two failures are available when a standing rule meets a queue, and I nearly committed the first
while trying to avoid the second:

- **Closing items the rule appears to cover** — which discards the parts that were still live, here
  the pending answers on an alternative route that needs no identifier at all.
- **Leaving them indistinguishable from open questions** — which quietly bills the rule-setter for
  a decision they already made.

The answer is neither: **mark the branch the rule closes, keep the branch it doesn't, and say which
is which.** And where the rule has a real cost, say that too, once, in the place the person will
actually read it.

---

## §273 — a hundred and thirteen statuses with nothing behind them

`validate.py` has carried this rule for weeks:

> **A TERMINAL STATUS WITH NO NOTE IS AN UNFALSIFIABLE CLAIM.**

It applies to `not_found`, `confirmed` and now `suppressed`. It does not apply to `submitted` —
which is the status **957 of 1,553 rows** carry, and the one the entire coverage figure rests on.

Checking the queue for another reason turned up what that gap was hiding. **113 rows in this
tracker asserted a status with no evidence anywhere in their history** — 109 of them `submitted`.
The only note on each was the placeholder the ledger sync writes:

> "Adopted from the shared ledger: another agent recorded 'submitted' on 2026-08-23. No detail is
> carried across — re-read the broker's own reply before relying on this."

That note is scrupulously honest. It says exactly what it is and warns the reader not to lean on
it. **And it is still an unfalsifiable claim**, because there is nothing behind it: no address, no
date of send, no account of what was asked. If a reply arrives from one of those 113 I cannot tell
whether it is responsive, because I have no record of the question.

### Why the gap existed, which is not carelessness

The ledger carries *only* id, status, date and method — deliberately, because notes quote broker
replies verbatim and carry addresses and ticket references, and the ledger is committed to a public
repository. §268 records that trade: the ledger is a cache, the playbook is the durable channel,
the status file is a private opinion.

So the sanitisation that makes the ledger safe is exactly what makes an adopted status
evidence-free. **The design was right and the consequence was unexamined.**

### The evidence was never lost, only in the other file

The playbooks *are* committed, and the other agent writes its note there. So the fix is recovery,
not investigation: `scripts/backfill_notes.py` lifts `- Note:` out of `brokers/<id>.md` and files it
as a history entry.

**96 of the 113 recovered.** Seventeen remain, where the playbook exists but its note is a stub.

Two details in the implementation matter more than the script:

- **It stamps the recovered entry with the original date, not today.** Stamping it now would make a
  send from 23 August look like it happened this morning — which is precisely the bug the other
  agent fixed in `sync_status.py` (a merge that used `datetime.now()` made the daily-send counter
  see 878 sends "today" and refuse to send anything). *A recovery is not an event.*
- **It never overwrites a substantive note and never changes a status.** It can only add evidence
  to a claim that had none.

### And the count is now reported rather than invisible

`validate.py` warns — not errors, because ledger adoption is a legitimate source and the other
agent's work is real:

```
warn: [17] rows are 'submitted' with no evidence in their history -- only a
ledger-adoption placeholder. Run scripts/backfill_notes.py --apply to recover
what the committed playbooks hold: ...
```

The general rule, which this file keeps re-deriving: **a guard scoped to the statuses you were
worried about will not cover the status you rely on.** The unfalsifiable-claim rule was written
about outcomes — the rows a reader most wants explained. But the number quoted in every summary is
`submitted`, and it was the one status the rule exempted.

---

## §274 — a status inferred from a filename, and eight letters that never arrived

§273 fixed rows whose status came from the ledger with an honest "no detail is carried across"
placeholder. Fixing them surfaced a worse variant of the same adoption.

**62 rows in this tracker have a status that was inferred from the mere existence of
`brokers/<id>.md` in git.** The note says so plainly:

> "Adopted from a committed playbook: brokers/coresignal.md exists in git but this tracker had
> nothing, so another agent acted and did not publish a ledger entry. **Status is a floor, not a
> finding.**"

The reasoning is sound as far as it goes — a playbook file does mean *somebody worked this row*.
But it does not mean a letter was sent, and the adopter defaulted to `submitted`, which asserts
exactly that.

**Comparing all 62 against what their playbooks now say produced 15 disagreements. Eight run the
wrong way:**

| row | tracker claimed | playbook says |
|---|---|---|
| `anexinet` | submitted | **failed** — hard bounce, 550 5.4.1 |
| `lucid` | submitted | **failed** — hard bounce, 550 5.1.1 |
| `precisely_software_placeiq` | submitted | **failed** — hard bounce, 550 5.1.1 |
| `sterling_data` | submitted | **unreachable** — bounce, and no site to fall back to |
| `tauxbe_data` | submitted | **email_pending** — bounce from the address their own policy names |
| `aberdeen` | submitted | **email_pending** — and the letter should never have gone out |
| `outlogic` | submitted | **manual_required** |
| `coresignal` | submitted | **pending** — the row was never contacted in its own name |

**Eight rows where the tracker said a letter was in flight and the committed evidence says it
bounced, was never sent, or needs a person.** Every one of them was counted in the coverage figure.

The other seven disagreements run the safe way — the tracker is *ahead* of a stale playbook, because
I processed a reply and did not refresh the shared file. Those cost nothing but should be pushed
back, since the playbook is the durable channel (§268).

### Why this is worse than §273 and not the same bug

§273's placeholder was **honest about being thin**: it said no detail was carried and told the
reader not to rely on it. This one **manufactured a fact.** A file existing became "a letter was
sent," and the default chosen for the unknown was the optimistic one.

*The failure is in the default, not the inference.* Adopting `pending` — or a dedicated
"worked-by-another-agent, outcome unknown" state — would have been equally cheap and would not have
inflated anything. Choosing `submitted` meant that in eight cases the tracker recorded the opposite
of what happened, in the direction that flatters the totals.

**When the evidence supports "somebody did something," do not record what you hope they did.**

### And the check is now in the tool

`backfill_notes.py` refuses to attach a playbook's note to a row whose status the playbook
contradicts, and reports it instead:

```
!! 1 row(s) where the PLAYBOOK DISAGREES with the tracker -- left untouched:
   coresignal    tracker=submitted    playbook=pending
```

That guard matters more than the eight corrections. Silently copying a note across a status
mismatch would have *attached evidence for one claim to a row making a different one* — the most
convincing possible form of a wrong record, because it would then pass every check that looks for
unevidenced claims.

Corrected totals: `submitted` 957 → 952, `failed` 10 → 13, `unreachable` 49 → 50, `email_pending`
4 → 6. The number went down, which for a figure derived from optimistic defaults is the only
direction that indicates the check worked.

---

## §275 — I fixed deletion-by-omission and introduced monotonic optimism

§270 fixed a ledger write that deleted whatever the other agent had added. The fix was a union:
keep every row, and on a conflict keep **the higher-ranked status**.

That held for one tick. Correcting the eight overclaims in §274 exposed the rest of it.

Five of the corrections propagated to the shared ledger. **Two did not:**

```
aberdeen   tracker=email_pending     ledger=submitted
outlogic   tracker=manual_required   ledger=submitted
```

`failed`, `unreachable` and `covered_by_sibling` all rank *above* `submitted`, so those went
through. `email_pending` and `manual_required` rank *below* it — and the merge, doing exactly what
I told it to, kept the ledger's more advanced value and discarded the correction.

**Ranking assumes a status only ever improves. It does not.** A bounce, a discovered mis-send, a
playbook that contradicts the tracker — every one of those moves a status *down*, and those are the
corrections that matter most, because they are the ones that deflate an overclaim. My merge made
them the only kind that could not be published.

So the shared channel would have kept telling the other agent that Aberdeen and Outlogic had
letters in flight, on the strength of a rule I wrote to protect its work.

### The shape of the mistake

Fixing a bug in one direction and creating its mirror is common enough that it deserves naming.
§270's failure was **deletion by omission** — silence in my file erased the other agent's row.
§275's is **monotonic optimism** — the shared file could no longer be told that something got
worse.

Both come from the same root: *I treated the ledger as a place to publish progress rather than a
place to publish observations.* Progress only goes one way. Observations do not.

The fix is to stop arbitrating on the value at all:

```python
d_new = rec.get("changed") or ""
d_old = prev.get("changed") or ""
if d_new > d_old or (d_new == d_old
                     and rank(rec["status"]) >= rank(prev.get("status", "pending"))):
    merged[bid] = rec
```

**The later assertion wins, whichever direction it points.** Rank breaks a same-day tie only, where
"further along" is the better guess and nothing better is available.

That is also the right semantics for two agents making genuine observations at different times: the
one who looked most recently is the one to believe, and neither is entitled to overrule the other
by being more optimistic.

### The check I should have run and did not

I verified §270's fix by confirming the row count stopped dropping — 1235 in, 1235 out. That test
could not fail for this bug, because **the count is identical whether a conflict resolves correctly
or not.** Nothing was missing; two rows were merely wrong.

The test that would have caught it takes one line: *make a correction, sync, and read the ledger
back.* Which is what found it in the end, a tick late, and only because §274 happened to produce
downgrades.

**A merge is not verified by counting what survived. It is verified by writing a value and reading
it back.**

---

## §276 — strict on disclosure, generous on action: split the ask along the seam

MaxMind has now answered four times, and the fourth answer made me notice that I had been asking
for the wrong shape of thing.

Their two positions, stated across the exchange:

- **On disclosure, strict.** *"Your question would be a component of a right to know request, which
  we cannot provide where there's not an applicable legal obligation."* I am a Pennsylvania
  resident with no comprehensive state statute behind me. That is a correct reading and I am not
  going to argue a right I do not have.
- **On action, generous.** *"MaxMind has historically provided deletion and opt-out rights to
  individuals"* — voluntarily, where no statute compels it.

Those look inconsistent and are not. **Disclosing creates a record and a verification burden that
acting does not.** A company that tells you what it holds must first be sure you are you, must
stand behind the completeness of the answer, and must produce something durable and quotable. A
company that simply *removes* something incurs none of that. Generous-on-action,
strict-on-disclosure is a defensible posture, and it is probably a common one.

### Which means my request was badly framed

I had asked: *hash these twelve addresses with your own normalisation, and tell me whether a stored
value exists against any of them.*

That is **two asks welded together** — look, and tell. The telling is the half they decline. The
looking is the half they had already volunteered to do.

So I unwelded it:

> **Please do not tell me anything. Please just act.** Hash the addresses, delete or suppress any
> stored value keyed to any of them, and reply only *"the deletion has been applied against the
> addresses you supplied."* I do not need to know whether anything was found.

That is a deletion request, not a right-to-know request. It sits entirely inside the right they say
they honour voluntarily, and it discloses nothing — they would be telling me what they *did*, not
what they *have*.

### The principle underneath, which generalises well beyond this company

**A deletion of something a company declines to look for is not a deletion.**

The remedy they offered is real. It can only reach a record if the search happens. By bundling the
search with a disclosure they were entitled to refuse, I had made the search refusable too — and
would have recorded the refusal as a limit on my rights when it was a limit on my drafting.

So the rule for any company that grants remedies but withholds information:

1. **Find the seam.** Which half of the ask are they declining — the act, or the account of it?
2. **Drop the account.** Ask for the act alone, and say explicitly that no answer about findings is
   wanted.
3. **Accept a confirmation that discloses nothing.** *"Applied against the identifiers you
   supplied"* is a complete answer. It is not evidence that a record existed, and it does not need
   to be.

This is the mirror of §138's corroboration test. There, the question was which confirmations carry
information — a confirmation is corroborated only by something only this request could have
produced. Here the answer is deliberately *uncorroborated*, and that is the point: **I traded the
evidence for the outcome**, because the outcome is what the user actually wants and the evidence
was what made it refusable.

---

## §277 — the suppression key is not a person, and only one company would say so

§193 argued that a live-compile suppression is only as wide as its key set. Wyty answered the
question directly, and the answer is more specific — and more alarming — than the general form:

> "It is exact match but not case sensitive. Also, **we join on first name, last name, city, and
> state.**"

Almost nobody will tell you this. I have asked more than a thousand companies what their
suppression is keyed to; a handful have answered at all, and this is the first to name the fields.

### What a four-field key actually does

**It does not follow the person.** The entry protects *[the subject's name] in these towns.* Move house, and
a record built under the new city matches no key the company holds. The suppression does not fail —
it simply stops describing where the person is, and **nobody is told.** A protection that lapses on
a change of address, silently, is not obviously different from one that was never applied, and the
person has no way to detect either.

That is why their own observation — *"some of the addresses don't have a city or state, please
correct and re-send"* — turned out to be the important sentence. **The address history is not a
search aid here. It is the suppression.** Sixteen towns, sixteen keys, and any one missing is a hole.

**And it is wider than the person.** A key of `(first, last, city, state)` matches *any* person
sharing that first and last name in the same town -- and the subject's is among the commonest name
combinations in the country. Across sixteen towns and thirty years the chance that no namesake
exists in any of them is not good.

So the same disclosure that shows the suppression is too narrow in time shows it is too broad in
population. **Under-protects me, over-reaches onto strangers** — from one join clause.

### The part that had to be said rather than banked

A suppression that catches a namesake is a benefit to me and an unrequested alteration of somebody
else's listing. They did not ask, they will never be told, and if they later search for themselves
and find nothing they cannot discover why.

The standing position in every letter this project sends is that I would rather remain findable
than have a stranger suppressed on my account. Applying that here meant **telling Wyty their key is
too coarse**, offering a date of birth *specifically so the suppression would catch fewer people*,
and saying that if the join cannot take a fifth field I still want it — with the cost recorded
rather than accidental.

Offering an identifier to **narrow** a suppression is the exact inverse of the usual reason to
withhold one (§260, §269a: supplying an identifier manufactures a link). *The same act is right or
wrong depending on which direction it moves the blast radius.* Here it shrinks it, so it is right.

### What to ask everyone, now that one company has shown the question is answerable

1. **What fields does the suppression join on?** Not "is it suppressed" — *what is the key.*
2. **Does it survive a change of address?** If the key contains a location, the answer is no, and
   the person needs to re-file every time they move — which nobody tells them.
3. **Is the name match exact-string?** If so, every alias is a separate key and must be listed
   separately. Wyty's "exact match but not case sensitive" means a middle initial and a spelled-out
   middle name are two different entries, and a suppression filed under one does not cover the other.
4. **Can a discriminator be added?** Not to identify the requester — to keep the suppression off
   the people who share their name.

None of that is discoverable from outside. All of it decides whether the removal is real.

---

## §278 — one platform, six tenants, and the confirmation quality is a setting

Six companies in this corpus answer through the same shared privacy-request platform. Lining up
what each one's completion notice actually said turns a vague impression into a measurement:

| tenant | what the confirmation said |
|---|---|
| A | *"your right to erasure request has been completed"* + separately *"your right to opt-out of data sales request has been completed"* |
| B | *"[Company] has received and **fulfilled** your Right to Erasure request"* — names company and right |
| C | *"right to opt out has been completed"* / *"right to deletion has been completed"* |
| D | *"we were unable to find any matching records given the information provided in your right to…"* — **states a nil** |
| E | entire body: *"Dear Data Subject, https://trustsuperset.com, Best regards, Your P…"* — broken |
| F | *"your request to exercise your right has been completed"* — **names no right at all** |

The same vendor, in the same month, produced all six.

**So confirmation quality is a tenant configuration, not a vendor ceiling.** Tenant D's message is
the important one: it distinguishes *records found and deleted* from *searched and found nothing* —
which is exactly the §138 distinction this file has been asking a thousand companies to make. The
platform can express it. Most of its tenants have not switched it on.

That changes what to ask for. Requesting an informative confirmation from a company on this
platform is **asking them to change a setting, not to build something** — and saying so makes the
request much harder to decline politely.

### And I got it wrong first, in a letter, again

My follow-up to tenant F speculated that *"the template cannot say which right it is confirming."*
I had six examples in my own notes and did not look at them before asserting. Four of the six
contradict it flatly.

This is §267a's failure repeating four days later: **the answer was already in my own record, and I
reasoned from the single case in front of me instead of reading back.** The rule I adopted then —
*before writing a new claim, grep the notes for it* — I applied to writing up findings, and not to
writing letters. It belongs in both.

Sent a correction within the hour. It is a better letter than the one it corrects, because *"other
tenants of your platform already do this"* is concrete where *"your template cannot"* was a guess —
and it happens to make the request smaller.

### The general point, which is worth more than the correction

**Where several companies answer through one vendor, the vendor is the failure surface.** A
template deficiency propagates to every tenant, and a template improvement would too. Six brokers'
worth of uninformative confirmations trace to one configuration screen.

It also means the corpus can measure something no single exchange can: *when the same platform
produces both a good answer and a bad one, the difference is the company, not the tooling* — which
removes the most common excuse for a bad one.

---

## §279 — I followed the letter of my own rule and broke the point of it

§248 recorded a commit that went out while the gate was failing, because
`gate.sh 2>&1 | tail -3 && git commit` masks the gate's exit code behind the pipe. The rule adopted
then: **never pipe `gate.sh` before `&&`.**

Today I did this instead:

```bash
bash scripts/gate.sh > out.txt 2>&1; echo "EXIT=$?"; tail -3 out.txt
python3 scripts/sync_status.py
git add -A && git commit -q -m "..." && git push
```

No pipe. The exit code was captured and printed correctly — **`EXIT=1`, in my own output.** And then
the commit ran anyway, because it was a separate statement that never consulted it.

**The rule I wrote protected against the mechanism and not against the failure.** The pipe was the
means the first time; the actual defect is *the gate's result not deciding whether the commit
happens.* Redirecting to a file and echoing `$?` fixes the visibility problem and leaves the control
problem exactly where it was — arguably worse, because the number is right there and looks like
diligence.

The error was trivial (a row reached `submitted` before its playbook was scaffolded, which validate
correctly refuses) and the fix took one command. That is not the point. **A gate that reports and
does not block is a log line.**

### The general form

This is the third time this file has recorded a check that named a hazard and then permitted it —
§270's ledger write printed *"they will be contacted twice"* and then did it; §248's summary line
printed *"1 processed"* for a run that wrote nothing; and now a gate that printed `EXIT=1` above a
commit that proceeded.

Every one of them was **a diagnostic standing in for a control.** The information was present,
correct, and inert.

So the rule replaces the old one rather than joining it:

> **The gate's exit status must be the thing that decides.** Not visible, not logged, not printed
> above the decision — *in* it.

```bash
bash scripts/gate.sh > out.txt 2>&1 || { tail -20 out.txt; exit 1; }
git add -A && git commit -m "..."
```

And the meta-lesson, which is the reason this is worth an entry at all: **when a rule is written as
a prohibition on a mechanism, it will be satisfied by any other mechanism.** *"Never pipe before
`&&`"* is a rule about pipes. The rule I needed was about consequences, and I wrote down the shape
of the accident instead of the shape of the requirement.
