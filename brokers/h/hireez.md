# Hireez

- **Email:** privacy@hireez.com — **unverified, may bounce**
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** hireez.com
- **Priority: 2.**

## Status

- Current: `confirmed` (updated 2026-12-21)
- 2026-12-21: Read in full: their reply of 2026-09-17 says "we have completed your request. We no longer possess any information about you" and names three suppliers: Alpha Data Labs, Xverum and People Data Labs.
- Note: VERIFICATION INCOMPLETE, AND SAYING SO RATHER THAN CLEARING THE FLAG. A reply does exist -- 2026-09-17 from datarequests@hireez.com -- so this row is not in the no-evidence category. But what is visible of it is a DISCLOSURE, not a deletion confirmation: 'Thank you for your inquiry about hireEZ's data collection. hireEZ is a recruiting software tool, based in Mountain View, California. WE COLLECT THE FOLLOWING INFORMATION FROM THIRD PARTIES:' and then it runs on. The message is roughly 300 KB, far larger than any other reply in this project, which suggests enclosed tables or images rather than prose. I have NOT read it in full this pass and will not claim it confirms a deletion on the strength of an opening paragraph -- that is exactly the inference 465 warns about. LEAVING THE STATUS AT confirmed rather than regressing, because unlike freephonetracer there IS a substantive answer here; regressing on an unread reply would be as unevidenced as the adoption was. QUEUED FOR A CAREFUL READ. What to look for: whether deletion is confirmed at all, or only collection described; the THIRD-PARTY SOURCES it names, which is the provenance answer this project asks everywhere and almost never gets; and whether a recruiting-software framing is being used to claim a processor role for data they in fact assembled themselves.

## Steps

1. Email `privacy@hireez.com`.
2. Ask which identifiers they hold you under; invite a written negative.
3. Ask them to search **professional** identifiers, not consumer ones.
4. Ask for the assembled profile, including inferences.
5. Ask which customers saved or exported the profile.
6. Ask for suppression against re-ingestion.

## Gotchas

**The exported copy is the one that matters.** These platforms exist to be
exported: a user runs a search, saves or downloads a record, and it lands in a CRM
or applicant-tracking system the platform cannot reach. Deleting the source record
removes the least consequential copy — the exported one is what actually contacts
you.

So ask for the recipient list in the same breath as the deletion. Without it there
is no way to pursue the copies, and a company that will not delete should at
minimum say who can. See `_DEFLECTIONS.md` §21.

**Suppression matters unusually much here.** A candidate index is rebuilt from
public sources on a cycle, so a deletion without a suppression entry means the
profile is *reconstructed* at the next crawl from the same public material. It was
deleted exactly as requested and it is back within a cycle, and nothing in the
confirmation indicates it. Ask which was applied.

The rest is the talent-intelligence shape covered in `findem.md`: professional keys
rather than a home address, and the derived profile — seniority, tenure, predicted
openness to a move — as distinct from the raw fields.

## Verification

Nothing public to search. Ask which identifiers they held you under, whether the
suppression survives a re-crawl, and which customers hold exported copies.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** HireTeamMate, Inc.
- **Trading as:** hireEZ
- **Registered address:** 2513 E. Charleston Rd., Suite 200, Mountain
  View, CA, 94043
- **Filed contact email:** privacy@hireez.com
- **Filed phone:** 888-797-9291
- **Website:** https://www.hireez.com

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
