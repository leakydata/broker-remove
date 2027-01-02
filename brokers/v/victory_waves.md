# Victory Waves Co.

- **Opt-out:** https://www.victorywaves.com/legal/privacy-choices
- **Email:** info@victorywaves.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** victorywaves.com
- **Priority: 2.**

## Status

- Current: `suppressed` (updated 2027-01-01)
- Note: 2027-01-01: full written answer, reference PR-2026-12-20-57. They found a match in their Pennsylvania voter data and suppressed it 2027-01-01: excluded from every list, export and campaign tool they give customers, and the exclusion survives their voter-data refresh. Phone numbers, emails and all commercial/modeled data tied to the record were removed; opted out of sale, sharing, targeted advertising and profiling.
- **What they keep, and why:** the bare public voter-registration record (name, registered address, party, DOB, registration status, voting history) as a government public record — and one stated exception to the suppression: if a customer submits a petition for signature validation, they may still match the signature to the registration record and hand the customer the matched result. That is narrower than the general suppression and worth knowing if a petition match ever surfaces the data again.
- They answered the architecture question asked of every broker in this category: built on voter registration (their item 6), with phone/email (item 1), modeled scores/segments (item 4) and mobile ad IDs (item 2) added for some people where held. No location/movement or financial data.
- They answered the downstream question honestly rather than vaguely: voter data goes to political campaigns, committees, advocacy orgs and resale partners, plus their own processors; the record is now excluded from what all of them receive going forward, but **they have no way to recall a file a customer already exported** before suppression took effect.
- 2026-12-31: acknowledged receipt of both the Dec 20 and Dec 23 letters as one request under this same reference.
- Earlier: 2026-12-20: Sent statutory deletion/opt-out letter (tx_data_broker_registry-verified contact), category-tailored per _CATEGORY_VARIANTS.md.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email info@victorywaves.com with "Privacy Request" in the subject.** This is the one route they publish.
2. **Say which rights you are using, and give your full name, current and previous address, and the state where you are registered to vote.**
3. **Ask the architecture question directly** (which of: contact records, identity-graph data, location data, modeled attributes, financial records, public-record data, something else) — they answer it fully and it tells you what else to ask for.
4. **Ask who receives the data and whether the exclusion applies going forward to new recipients** — they will say plainly that they cannot recall files already exported to a customer, which is worth knowing rather than assuming.

## Gotchas

- They license voter files from L2 and TargetSmart, so ask those two as well.
- **They keep the bare voter-registration record as an unremovable government public record, but the suppression does have one live exception:** a petition-validation match can still surface the registration details to the customer running that validation. Everything else (phone, email, modeled data, sale/sharing/ad-targeting) is opted out and excluded from future campaign-tool output.
- They do not detect Global Privacy Control, so a browser signal does nothing here.
- **A confirmed suppression is not a confirmed deletion of copies already distributed.** They say so themselves: a customer's already-exported file is beyond their reach.

## Verification

They promised a receipt within 10 business days and an answer within 45 days;
both arrived faster than that (receipt Dec 31, full answer Jan 1, well inside the
Feb 3 deadline). Nothing further needed unless the listing reappears.
