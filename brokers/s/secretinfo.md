# Secretinfo

- **Email:** support@peoplesearcher.com (verified)
- **Opt-out:** https://www.secretinfo.org/api/helper/optOutLight/search
- **Method:** email, with a bot-gated self-service form as the documented alternative
- **Domain:** secretinfo.org
- **Priority: 2.**

## Status

- Current: `suppressed` (updated 2026-12-22)
- 2026-12-22: Already-removed answer on the shared platform: its new Privacy Requests page says "We already have a confirmed removal request for that person" and that results are not returned.
- Note: Sent 2026-08-20 07:20 UTC as ONE letter to the eleven optOutLight brands that have not confirmed, citing the five that have. This is the _DEFLECTIONS.md 40 move executed: the four same-template confirmations of 20 August, plus privaterecords on 19 August, quoted verbatim with their dates, and then a single yes/no question a database can answer - 'Was this site included in the removal that was applied for me on those five sites?' Explicitly does NOT ask anyone to confirm corporate structure, which is the thing a support agent cannot answer and which invites escalation to someone who says less. Three exits offered, all of which close the matter: yes (recorded complete), no (apply it now), or an unqualified we-hold-nothing. Plus the suppression-vs-one-time question framed so that 'one-time, we do not suppress' counts as a good answer rather than a refusal, the relatives/associates cross-listing question, and - specific to the inmate/sealed-record/mugshot brands in this group - a request for the SOURCE of any criminal entry whether or not it is removed, since an entry hidden rather than corrected returns on the next ingest.

## Steps

*Checked 2026-12-22. This site is one of sixteen on a shared platform; see [[peoplesearcher]].*

1. **Open the Privacy Requests page:** https://www.secretinfo.org/api/helper/optOutLight/search
2. **Choose "Remove My Information".** There is no CAPTCHA, no account and no search step. Leave the "on behalf of" box unticked if you are writing about yourself.
3. **Fill in** name, middle initial, date of birth, city, ZIP, state and an email address you can open.
4. **Submit, then click the link in the email** titled "OptOut Request Confirmation". Nothing is removed until you do. The page should then say "Removal confirmed".
5. **Repeat for each city you used to live in.** The site treats the same name and birth date in another city as a new request.
6. **One confirmed request covers the whole platform.** The other sites then answer "Already removed" for the same details, so there is no need to file on all sixteen.

## Gotchas

- **Sixteen brands, one platform.** Every one serves the same non-obvious route,
  `/api/helper/optOutLight/search`. DNS is no help: they all sit on Namecheap's
  shared registrar-default nameservers, which is not a family signal at all.
- **The reply-to-acknowledge trap.** The platform's own wording: *"Respond to the
  acknowledgement email to authorize removal of your listing. If you do not respond
  to the email, your listing will NOT be removed."* Check spam and trash.
- **Fronts are deliberately differentiated** — different signer names, phone
  numbers and postal addresses per brand. Disagreeing contact details are not
  counter-evidence to the family.
- Two sibling sites were each asked directly whether they operate a named sibling.
  Neither said yes and neither said no; the question was simply not addressed.

## Verification

Re-run the site's own search after a few days with cache cleared — the platform
pre-empts the cache trap in its own replies.

Their stated meaning for an empty result is worth quoting back if needed:

> "If you are unable to locate your listing then it means your information was
> never collected, or has already been removed."

**But only trust an empty result you watched load.** The search form carries a
hidden `captchaId` and can reject a submission silently, rendering a page
identical to a genuine negative.

See [[privaterecords]] for the fully worked example and [[_BROKER_FAMILIES]] for
the sweep that found this site.

> **Update 2026-08-19: the family is SIXTEEN, not thirteen.** Mining the A-record
> sweep found `checksecrets.com`, `inmatessearcher.com` and `sealedrecords.net`
> sharing an address with an already-confirmed member, and the path test then held
> for all three. Note that these three are branded around **inmate searches, sealed
> records and mugshots** — so the criminal-record question in the standard letter
> stops being boilerplate for this family. See [[_BROKER_FAMILIES]].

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
