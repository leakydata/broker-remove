# Salesforce

- **Email:** privacy@salesforce.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** salesforce.com
- **Priority: 1.**

## Status

- Current: `confirmed` (updated 2026-11-30)
- Note: 2026-11-30: `noreply-dsr@salesforce.com` sent a one-line confirmation on a separate "Deletion Request" thread (not threaded to the original `privacy@salesforce.com` message): "We can confirm that we have now actioned your request in accordance with applicable laws." Pure boilerplate — it does **not** say which identifiers matched, whether anything was found, or which of the original two questions (Salesforce-as-controller vs. a customer's own CRM instance, which Salesforce cannot unilaterally touch) it is answering. Recorded as `confirmed` because the broker affirmatively states the request was actioned, but the scope is unverified — treat this as a weak confirmation, not a clean "nothing was held."
- Earlier: 2026-11-17 00:08 UTC Salesforce DSR verification email arrived; confirmation link opened: 'Thank you for verifying your email... Our team will now review and process your request.'
- Earlier: Recovered from the committed playbook brokers/s/salesforce.md, because the ledger carries no notes and this row's status had no evidence behind it: Salesforce is registered as a California data broker but I have no account or customer relationship with them. Sent a scoped letter distinguishing Salesforce-as-controller (any Salesforce-branded data product, contact database, or append/enrichment service) from Salesforce-as-processor (a customer's own CRM instance, which Salesforce cannot unilaterally act on and which I explicitly said I was not asking them to touch). Asked which of the two applies before anything else.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@salesforce.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

- **The DSR confirmation lands in a fresh thread, not a reply.** It comes from
  `noreply-dsr@salesforce.com` with subject just "Deletion Request" — no
  reference to the original message or subject line. Don't search only the
  original thread for a resolution; search the mailbox for "Deletion Request"
  too, or you'll conclude there was no reply when there was one.
- **The confirmation is a one-line template with no specifics.** It does not
  distinguish "we searched and found nothing" from "we deleted a record," and
  does not say whether it covers only Salesforce-as-controller or also touches
  the scoped question about customer-CRM data. If you need the distinction,
  you have to ask again — the DSR system does not volunteer it.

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
