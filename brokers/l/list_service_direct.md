# List Service Direct

- **Opt-out:** https://listservicedirect.com/opt-out/
- **Email:** [named individual]@listservicedirect.com (verified; full address in `data/brokers.csv`)
- **Method:** web form, with an "I'm not a robot" box
- **Email fallback:** info@listservicedirect.com
- **Domain:** listservicedirect.com
- **Priority: 2.**

## Status

- Current: `captcha_blocked` (updated 2026-12-23)
- Reference: `gmail:1a079d7033ae9cb0 -- dataremoval@ 452 mailbox full, other two delivered`
- Note: 2026-12-22: the opt-out form is filled in. The human check, typing YES to certify identity, and Send are left to the user.

## Steps

1. Open `https://listservicedirect.com/opt-out/` and fill in the form on the left. Name, email and postal address are required.
2. Put earlier addresses in the message box.
3. Tick the CAPTCHA, type YES to certify who you are, and press Send.

## Gotchas

- **Their removal mailbox is full.** dataremoval@ rejected mail in both August and September, so use the form.
- **Typing YES certifies who you are.** An agent should leave that box and the CAPTCHA to the user.
- **There are two forms on the page.** The opt-out is the one on the left.

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Mailbox full is not a dead address

`dataremoval@listservicedirect.com` bounced with:

> *"The recipient's mailbox is full and can't accept messages now. Please try
> resending your message later."*

This is a **soft** bounce and it means something quite specific: the address is
real, it was provisioned deliberately for data removal, and it has filled up
because nobody is emptying it. That is different from `Address not found`, which
means the mailbox was never there or has been torn down.

Retry once after a few days. This one was still full three weeks later, so use the
form instead.

**Worth noticing what a full removal mailbox implies.** It is not evidence of
malice, but it is evidence that requests are arriving faster than anyone is reading
them, and that at least some senders have had their requests bounce without ever
being told what to do next.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** List Service Direct Inc.
- **Registered address:** 1983 Marcus Avenue Suite 220, New Hyde Park, NY
- **Filed contact email:** [named individual]@listservicedirect.com
- **Website:** http://www.listservicedirect.com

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
