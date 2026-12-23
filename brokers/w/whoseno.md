# Whoseno

- **Opt-out:** https://whoseno.com/contact-us (web form — only remaining route)
- **Email:** none working — see below
- **Method:** web_form — reverse-phone lookup; no working email, so the form is the primary route, not a fallback.
- **Domain:** whoseno.com
- **Priority: 2.** Reverse-phone/people-search site, moderately widely scraped.

## Status

- Current: `acknowledged` (updated 2026-12-23)
- Note: 2026-12-22: followed up in the same thread. Two questions from October were still open: whether the name was searched too, and whether they can keep a suppression entry.

## Steps

1. Go to https://whoseno.com/contact-us and fill in the form (name, email, message) — **no CAPTCHA, confirmed working.** Ask for deletion, opt-out of sale/sharing, and a forward-looking suppression — the form has no structured fields for this, so put it in the message body.
2. Do **not** try `contact@whoseno.com` even though it is what the privacy policy names — it hard-bounces (see Status). Decoding a `data-cfemail` string off a page proves someone once typed it into a template; it does not prove a mailbox exists behind it.
3. Lead with the prior telephone numbers, not current ones or postal addresses — this is a reverse-phone-lookup service, so its index is built on numbers, and the obsolete ones are the likely matches.
4. Ask whether the removal is a one-time suppression or standing, since reverse-phone indexes are commonly rebuilt from fresh carrier/porting data.
5. Expect the reply from a personal-looking Gmail address, not a company domain — the form's backend relays to `smtp@whoseno.com`, which forwards to a human's personal mailbox. Treat the reply as legitimate (it quoted the submitted form content back correctly) despite the mismatched domain.
6. If they say a number wasn't found, don't offer a listing URL on request — a reverse-lookup site builds its results on demand per search, so there is no fixed page, and running your own search to get one would create a new record. Say so and ask instead what was searched (bare number vs. name+DOB).

## Gotchas

- **Obfuscated contact addresses are unverified until tested.** This is now a recurring pattern across people-search sites (see `_SILENT_FAILURES.md` §627–§629): decoding a Cloudflare-protected email out of a privacy policy recovers a string someone once entered into a template, not a working route. Always send to it and check for a bounce before recording it as a real contact.
- **CAPTCHA:** none — the `/contact-us` form submits cleanly.
- **Commit-then-continue / controlled inputs:** none observed; a single message field is all the form has.
- **A "not found" reply may only mean they searched the bare number.** Don't take a negative at face value until you've confirmed whether the name + DOB combination was also searched — ask explicitly.

## Verification

Re-run a search on whoseno.com for the subject's current and prior phone numbers after submitting the form, per their stated timeframe (not yet known — ask in the message).
