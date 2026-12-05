# DonorBureau

- **Email:** ccpa@donorbureau.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** donorbureau.com
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-12-03)
- Note: 2026-12-03 19:32 UTC: DonorBureau followed up and closed the request —
  "completed the deletion of the matching records... and recorded the
  applicable suppression information." Confirms the matched data was
  voter-file only (personal identifiers, contact info, demographic/geographic
  attributes); reiterates no donation history was found. States they
  "consider your request fully addressed and closed." Broker-issued closure
  with specifics on which categories matched — this is the artifact the
  `confirmed` status requires. No further action; a later re-check could
  re-search to see whether the voter-file row reappears after a future
  import.
- Earlier: 2026-12-02 18:32 UTC: DonorBureau (bungar@, cc dataengineering@)
  completed its review: no donation history (no contributions, amounts,
  donor classification or donation-scoring records), but it DID identify
  "voter-file data" — demographic, contact, geographic and other
  voter-related attributes — associated with the identifiers. They are
  "preparing to process your deletion request and apply the appropriate
  suppressions" and will follow up once done. Useful distinction worth
  keeping for other voter-file-adjacent brokers: a donor data broker can
  hold a voter-file layer entirely separate from its named product line,
  and a plain "do you hold donation data" question will get a correct
  "no" that misses it — ask about every data type named in their registry
  filing, not just the one in the company name.
- Earlier: 2026-11-16 19:13 UTC: DonorBureau (bungar@) accepted the emailed confirmation in place of the broken Apps Script link: 'verification confirmation has been received', processing begins, reply expected within a few weeks.
- Earlier: 2026-11-16 17:04 UTC: DonorBureau sent a fresh 'Please Confirm Your Data Removal Request' (Apps Script link, request of 2026-08-25). The link again returns Google 'unable to open the file' (Page Not Found) under both URL forms; it seems limited to signed-in donorbureau.com accounts. Replied in that thread (cc dataengineering@): confirmed the request is mine and asked them to take the reply as confirmation and send a line once processed.
- Earlier: 2026-11-16: found two unanswered 'Please Confirm Your Data Removal Request' emails of 2026-08-27 from DonorBureau (Google Apps Script yes/no links). The 'Yes, this was me' link now returns Google 'Page Not Found' (script removed). Confirmed by email instead, replying to the sender and cc'ing dataengineering@ and ccpa@donorbureau.com, asking for a one-line note when processed.
- Earlier: 2026-08-25: emailed ccpa@donorbureau.com. Donor data, with the sensitivity argument stated plainly rather than implied: whom a person gives money to can reveal their religion, politics, health circumstances, family situation and bereavements, and a gift to a disease charity, religious body, shelter or hospice is a statement made to THAT ORGANISATION and not to a commercial file. Asked for giving history, cause/interest coding, capacity and bequest-propensity scores (an estimate of what someone can afford to give, and a prediction about their will, are financial assessments made without their knowledge), and age/life-stage/BEREAVEMENT inferences used for legacy and in-memoriam targeting. Key structural ask: if they participate in a DONOR CO-OP, is the suppression registered with the co-op itself rather than only locally - in a co-op a local suppression is undone by the next member contribution.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `ccpa@donorbureau.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
2. **List every address, email and phone number you have ever had**, not just current ones. Records are filed under whatever was current when they were created — a search on today's details misses them.
3. **Ask them to state which identifiers matched.** "We deleted your record" and "we searched and found nothing" are different outcomes, and a reply that does not distinguish them tells you nothing about whether you were ever in the file.

## Gotchas

<!-- Fill in from their reply. Recurring things worth capturing:
     - Do they refuse email and point at a form? Which form?
     - Is a CAPTCHA on page load (blocks automation) or at submit (can hand off)?
     - Does the form silently drop values not committed with an Add/+ button?
     - Do they gate on state of residence? Does their own form contradict that?
     - What does the removal NOT cover — name search only? FCRA-exempt products?
     - Any upsell to a paid removal service? -->

## Verification

<!-- How to check it worked: the search URL to re-run, and their stated timeframe. -->

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** DonorBureau LLC
- **Trading as:** DonorBureau
- **Registered address:** 1900 Reston Metro Plaza, Suite 600, Reston,
  Virginia, 20190
- **Filed contact email:** CCPA@donorbureau.com
- **Filed phone:** 650-9066708
- **Website:** https://donorbureau.com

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
