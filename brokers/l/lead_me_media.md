# Lead Me Media

- **Opt-out:** https://policy.leadmemedia.com/States/privacyrequestform.html
- **Email:** [named individual]@leadmemedia.com (verified; full address in `data/brokers.csv`)
- **Method:** web_form_captcha — Web form with a CAPTCHA — see where it sits (page load vs submit).
- **Domain:** leadmemedia.com
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-12-22)
- Note: 2026-12-22: portal form submitted in a normal browser, but the result page showed only a server error (undefined key score, which looks like a failed reCAPTCHA check) and no confirmation. Reported the error by email the same day and asked them to say whether the request arrived.

## Steps

1. **Open the form:** https://policy.leadmemedia.com/States/privacyrequestform.html
2. **Enter email, name and postal address.** Any state is accepted, because it is a plain text box.
3. **Tick every request you want.** One submission can cover deletion, no sale or sharing, limited use, no targeted ads and no third-party sharing.
4. **Submit it yourself in a normal browser.** A background reCAPTCHA rejects automated ones, and submitting is also your statement that you are the person.

## Gotchas

- **Email is not acted on.** The privacy portal is the only route.
- **The portal may fail without saying so (2026-12-22).** Submitted by a person in a normal browser, it returned a blank page with `PHP Warning: Undefined array key "score"` and no confirmation. That looks like a failed reCAPTCHA check. Keep a note of the time and report it to californiaregistry@leadmemedia.com.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## The address in their privacy policy does not exist

`ccpa@leadmemedia.com` -- the address Lead Me Media designates for consumer rights
requests -- rejects mail with *"Address not found"*.

That is worth more than a routing correction, and the resent letter says so
directly rather than quietly using the fallback:

> *"an address published for consumer rights requests, which silently rejects them,
> means every request anyone has sent there has been lost, and each sender has no
> way to tell that apart from being ignored."*

The only working address published anywhere on the site is `info@leadmemedia.com`,
on the homepage. The privacy policy itself lives on a separate host
(`policy.leadmemedia.com`) and renders no contact address that a fetch can see.

**Report the dead mailbox as a fault, in the same message.** It costs one paragraph.
A company that has not noticed is more likely to fix it than to argue, and if they
do fix it, everyone who writes to them afterwards benefits -- which is the point of
doing this in the open.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Lead Me Media
- **Registered address:** 150 E Palmetto park Road, 200, Boca Raton, FL
  33432, United States
- **Filed contact email:** CCPA@LeadMeMedia.com
- **Website:** http://www.leadmemedia.com/
- **Opt-out route they filed:** Through our portal at:
  http://leadmemedia.com/CCPA/CCPA_portal.html
- **Route for protected individuals:** Through our portal at:
  http://leadmemedia.com/CCPA/CCPA_portal.html (Cal. Gov. Code 6208.1(b)
  / 6254.21(c)(1) — for survivors of domestic violence, stalking and
  similar, a stronger and faster route than the ordinary consumer
  request)
- **What they say they collect:** N/A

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
