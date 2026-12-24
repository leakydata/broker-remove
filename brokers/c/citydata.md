# Citydata

- **Opt-out:** https://www.citydata.ai/privacy/
- **Email:** [named individual]@citydata.ai (verified; full address in `data/brokers.csv`)
- **Method:** web_form — Web form.
- **Domain:** citydata.ai
- **Priority: 2.**

## Status

- Current: `email_pending` (updated 2026-10-10)
- Reference: `no acknowledgement; 45-day window open until ~2026-10-01`
- Note: FOLLOW-UP SENT TO dpo@citydata.ai, the only working address, making the point the 2026-09-07 note had set up and that my own letter an hour earlier missed. I WROTE THE SUBSTANTIVE LETTER WITHOUT READING THIS ROW FIRST, which is why it went out as a fresh request rather than as the diarised chase it actually was. The LAST NOTE display that tracker.py prints before writing (452) caught it, but only after the send. Reading the row before composing is the cheap version of that check; relying on the printout afterwards is the expensive one. ALL THREE PUBLISHED ROUTES ARE NOW DEAD OR UNANSWERED, which is the finding the September pass predicted in terms -- 'if my email did not reach you there is now no route at all'. (1) privacy@citydata.ai BOUNCES: a Google Group that rejects outside mail, signed 'citydata.ai admins'. (2) Their published opt-out URL returns 404, recorded 2026-09-07 and unchanged. (3) The 17 August letter was never acknowledged -- nearly eight weeks. The follow-up puts all three together, deliberately NOT as an accusation: a dead mailing list and a stale URL are what happens when a site changes faster than its policy, and nobody inside the company is likely to know. The DPO is the only published contact that works and the only person positioned to fix it, which is the reason for telling them rather than anyone else. Asked for three things: confirmation a human received it, that the two broken routes be passed on, and that the earlier letter today be treated as the substantive request. ALSO NOTED FROM THE PRIOR ROW HISTORY, and it partly answers my own question: CityData will HASH A SUPPLIED ADVERTISING ID, check it against their database and tell you whether there is a match. That is better than most offers in this category -- but it still requires supplying the identifier, so it does not resolve the objection, and the letter's question about suppressing on a hashed or derived value they compute themselves still stands.

## Steps

**Do not use email.** Their desk sent the identical canned reply twice, ignoring a
message that answered its own question — a template loop, not a channel
(`_SILENT_FAILURES.md` §19).

1. Go to `https://www.city-data.com/delrequest/form.php` — *Request to
   disassociate name from street-level assessment address*.
2. Fill name, email, state, county, city and the reason box. Put the **address**
   in the reason box, since the form has no address field.
3. The Address (URL) field wants a link to the specific page. If you cannot find
   one, leave it blank and see whether it submits — that settles whether the route
   is usable at all.
4. A text-image CAPTCHA sits on "Next step", so this is a hand-off.

Operator: **Advameg, Inc.**

## Gotchas

See the sections below: their reply searched by name while the pages are keyed to
address, the form needs a URL that is not discoverable from outside, and the email
desk repeats itself verbatim.


## Verification

Re-check the assessment page for the address, not a name search — and note their
own warning that search-engine caches update independently and slowly, which is
true and not something they control.

If the form is submitted successfully, ask on the confirmation whether it is a
permanent suppression or a one-time removal: county assessment data is re-ingested
on a cycle, and the form only promises the name "will be automatically erased".

## Their own form title answers their own search

They replied:

> *"We're unable to locate your name on our website, or your information has
> already been removed. To better assist you, could you please provide a direct
> link (URL) to the specific page on city-data.com where your details are
> displayed... Otherwise, we will have to close your request."*

And in the same message supplied a self-service route:

> *"If you meant Property Assessment pages, you can unlink your name using the
> respective link at page bottom, or directly via this form:
> https://www.city-data.com/delrequest/form.php"*

That form is headed **"Request to disassociate name from street-level assessment
address."**

**Read those two things together.** They searched by *name*. The pages they then
pointed at are organised by *address* — occupants listed under a property. A name
search does not necessarily surface them, so "we cannot find your name" and "there
is a page listing you at your address" are perfectly compatible statements.

This is `_SILENT_FAILURES.md` §17 in a new dress: the negative answered a narrower
question than the one asked, and the giveaway was in their own next sentence.

**The reply that fits:** supply the addresses, not more names, and ask them to look
those up.

## The URL catch-22, with a twist

Their form requires a direct link to the page. I could not find one — the obvious
street-page URL patterns 404 — which leaves the standard circularity: the form
needs a URL obtainable only by finding the page, and finding the page is half of
what the request was for.

The twist that makes it worth pressing rather than abandoning: **an address lookup
resolves it either way.** If the pages exist, they can send the URLs and the form
becomes usable. If they do not, there is nothing to remove and the written
negative closes the broker. Say both outcomes are acceptable; it makes the ask
cheap to grant.

## Two things the assessment form does not cover

- **Forum accounts.** City-Data hosts large discussion forums. An account is
  frequently a decade old and registered under an email address the person has
  stopped using — precisely what a name search misses and what an assessment-page
  form cannot touch. Ask by email address, and ask for the **username**, since a
  pseudonymous account is only pseudonymous until something links it to a name.
- **Suppression versus hiding.** Assessment data is re-ingested from county
  sources. The form says the name "will be automatically erased", which does not
  say whether it stays erased through the next refresh. Ask.

## They answered the question that matters, and made a fair offer

Note: this is **CityData.AI**, the location-data company — distinct from
City-Data.com, the community-forums site covered in `citydata.md`'s other sections.
Two unrelated businesses with near-identical names, which is itself worth flagging
when working a registry.

Their reply is one of the more useful in this project:

> *"CityData.AI does not collect personal data attributes like names, phone
> numbers, addresses, email contact information, or dates of birth. In other words,
> we cannot look up an individual based on your name, email address, physical
> address, or phone number. If we have any data about you, it would only be a hashed
> (or anonymized) identifier in our cloud based on the Mobile Advertising ID."*

That answers the question the letter actually asked — *is there any other key?* —
and the answer is no. It is worth much more than a deletion confirmation would have
been, because it tells you what a deletion could even mean here.

**And the offer is better than the industry norm:**

> *"If you send the mobile phone's MAID, we will hash it, check it against our
> database of hashed IDs, and let you know if there is a match."*

**Check-then-tell, not blind ingest.** Compare `foursquare.md`, where the
advertising ID goes into an opt-out form and nothing comes back. Here the
identifier is used to answer a question and the answer is returned to you.

That does not make it free — sending a MAID still discloses a MAID, and their
stated process is unverifiable from outside. But it converts the decision from
"hand over an identifier and hope" into "hand over an identifier to get an answer",
which is a materially better trade and worth putting to the person whose device it
is.

**Still unanswered**, and worth chasing: whether deletion removes the underlying
location observations or only the mapping; whether device data has been sold or
licensed onward; and which basis they applied to a resident of a state with no
comprehensive privacy statute.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** CITYDATA Inc.
- **Trading as:** CityData.AI
- **Registered address:** 548 Market Street, San Francisco, CA, 94104
- **Filed contact email:** [named individual]@citydata.ai
- **Filed phone:** 6502040028
- **Website:** https://citydata.ai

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
