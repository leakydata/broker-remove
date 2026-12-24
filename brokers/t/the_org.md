# The Org

- **Email:** privacy@theorg.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** theorg.com
- **Priority: 2.**

## Status

- Current: `not_found` (updated 2026-12-24)
- Note: 2026-12-24: the profiles with the same name on their opt-out page were compared with the person's history; none is theirs.
- Earlier: 2026-12-15 reply, a fifth deflection cycle: after the GDPR-citation
  correction (CCPA's actual proportionate-verification standard, 11 CCR §
  7060, cited back with the specific identifiers already on file), the rep
  dropped the statute argument entirely rather than engaging with it, and
  just pointed to a self-service form instead: "We're unable to search
  without the ability to determine that you are the data subject. Feel free
  to self-service this request here" → `https://theorg.com/opt-out`. No
  CAPTCHA assessment yet — queued in `handoff.py` for a human to complete,
  since the email channel has now been exhausted (five rounds, three
  distinct deflections: profile-URL circularity, "work email is our primary
  identifier" circularity, then two rounds of the wrong verification
  statute). **Gotcha:** a support desk citing a statute, having that
  citation corrected, and then simply switching to a different stall (here,
  "go use the web form") rather than acknowledging the correction, is a
  pattern worth naming on its own — don't read "pointed to a form" as
  progress on the email request; it's a deflection that happens to come
  with a legitimate fallback route attached.
- Earlier: 2026-12-08 reply: after the identifiers were supplied a second time (name forms,
  closed institutional email, LinkedIn URL), the support rep pivoted to a FOURTH deflection —
  citing **GDPR Article 12(6)** as grounds to require LinkedIn-based identity verification.
  **This is the wrong statute for this request**: GDPR Art. 12(6) governs verification for EU/UK
  data subjects; this is a US request under California's data broker law (The Org is CA-registered,
  which is how the address was found). Replied correcting the citation, pointing to CCPA's actual
  verification standard (11 CCR § 7060 — proportionate to data sensitivity/risk, no account or fee
  required), and noting the identifiers already supplied (three consistent name forms, a closed
  work email as search key, a public LinkedIn URL) are a reasonable match for low-sensitivity
  org-chart data. Asked again for a simple match/no-match on those identifiers, and asked them to
  point to their own documented verification policy if "message us on LinkedIn" isn't just an ad hoc
  suggestion. **Gotcha for other B2B/org-chart playbooks: a support desk can cite the wrong privacy
  statute's verification bar as a stalling tactic — check which law actually applies to the
  requester before accepting a verification demand at face value.**
- Earlier: `submitted` (2026-11-30)
- Note: 2026-11-30 reply: an AI-flavored support reply (from "Taylor") deflected on three fronts at once — asked ME for the URL I had asked THEM to find, said work email is their "primary identifier," and said the request should come from "an identifiable personal or work email," suggesting LinkedIn instead. Replied pointing out the original letter already supplied exactly what they asked for: the closed institutional address [EMAIL] (a work-identifier search key) and the public LinkedIn profile URL as a second identifier — and that the URL request was circular, since whether a page exists was the question I'd asked them. Declined to create a LinkedIn account solely to message them. Asked them to search the identifiers already given and report back. Lesson for other B2B/org-chart playbooks: when a company's deflection asks for an identifier the letter already included, say so explicitly and point back to it rather than resupplying more data.
- Earlier: 2026-11-16 CHASED in-thread: over 80 days with no reply to the August request; asked one line, did it arrive, and if this mailbox is wrong, which address or form handles privacy requests.
- Earlier: SF 212 residue, register-sourced. The Org publishes ORG CHARTS -- who works where and who reports to whom -- so unlike almost everything else I write to, the record may be on a page anyone can read. LED WITH THE LISTING-URL ASK (SF 185: 58 confirmations, 0 listing URLs): is there a public page on theorg.com naming me, and if so send the URL. Said why -- a URL is the one piece of evidence that lets a person verify a removal instead of taking it on trust, before and after. Pre-empted the publicly-available defence honestly rather than waiting for it: 1798.140(v)(2) covers government records and what a consumer made public, it is not a general exemption for anything findable, and it does not reach COMPILATION -- a reporting line inferred by joining sources is not itself a public record. Asked them to name which FIELDS any exclusion covers so I can tell an exemption from a decision. Email-only identifiers with the standing offer to send more if they resolve differently.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Email `privacy@theorg.com`** with a written request. Ask for four things explicitly — deletion, opt-out of sale and sharing, a direction to any third parties they sold to, and a **forward-looking suppression** so the record is not simply re-added at the next data import.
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

- **Legal entity:** Orgio, Inc.
- **Trading as:** The Org
- **Registered address:** 250 Broadway, Fl 24, New York, New York, 10007
- **Filed contact email:** privacy@theorg.com
- **Filed phone:** 6469606241
- **Website:** theorg.com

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
