# Verinext

- **Phone:** +1-844-790-3952
- **Opt-out:** https://arctiq.com/notice-of-right-to-opt-out-of-sale/sharing-of-personal-information
- **Method:** phone. Their mail system blocks privacy requests.
- **Domain:** verinext.com (now redirects to arctiq.com)
- **Priority: 2.**

## Status

- Current: `manual_required` (updated 2026-12-23)
- Note: 2026-12-22/23: the company is now Arctiq (verinext.com redirects to arctiq.com — Verinext was acquired). Its mail system blocked the request to privacy@arctiq.com outright (550 5.7.1, custom mail-flow rule, org policy) and says to phone +1-844-790-3952 instead — no alternate address was offered. `dpo@verinext.com` separately got a permanent bounce (FireEye cloud mail) on its own 09-03 re-send. Its web opt-out is for California residents. Do not keep re-sending email here; it will keep bouncing by design — this one needs a human to call.
- Earlier: 2026-11-15: the 09-03 re-send to dpo@verinext.com got a permanent bounce from FireEye cloud mail. The 08-20 letter drew no reply. Verinext's site describes an IT consulting firm, so it was probably misclassified as a broker. Not chased.
- Earlier: Recovered from the committed playbook brokers/v/verinext.md, because the ledger carries no notes and this row's status had no evidence behind it: Emailed dpo@verinext.com. Verinext's own site describes an IT consulting / digital-transformation firm (cloud, data protection, automation, security, AI implementation) — another likely false positive on the broker list it came from.

## Steps

1. **Call +1-844-790-3952.** Verinext is now part of Arctiq, and Arctiq's
   mail flow rule blocks this category of request outright by email and
   gives no alternate address, only this number. This is the one step that
   needs the human — stage nothing else, just place the call and ask for
   the privacy/data-subject-request desk.
2. Use the "professional-services" short letter (see
   `brokers/_CATEGORY_VARIANTS.md`) as the script for the call: say plainly a
   "no records outside a business relationship" answer is complete, and
   concede any retention obligation up front.

## Gotchas

- **Email does not get through.** `privacy@arctiq.com` is published in their policy, but a mail rule blocks it and
  tells you to phone (2026-12-22). `dpo@verinext.com` bounces.
- **The web opt-out is written for California residents.**

Same pattern as `td_cowen.md` — an IT services vendor holding client and
vendor contact data under a business relationship, not a data broker with a
consumer-facing product. Don't escalate the ask; the honest answer here is
very likely a negative.

**Email is a dead end here, deliberately.** Arctiq's mail system rejects
privacy@arctiq.com requests with a custom mail-flow rule (550 5.7.1,
"rejected by organization policy") and tells the sender to call a phone
number instead of offering a second address. That is not a misconfigured
mailbox to route around — resending by email will keep bouncing.

## Verification

No public profile to search. A written negative is the expected and complete
outcome.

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
