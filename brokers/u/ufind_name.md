# Ufind Name

- **Opt-out:** https://ufind.name/opt-out
- **Email:** support@ufind.name — **unverified, may bounce**
- **Method:** web_form_captcha — Web form with a CAPTCHA — see where it sits (page load vs submit).
- **Domain:** ufind.name
- **Priority: 2.**

## Status

- Current: `email_pending` (updated 2026-12-24)
- Note: 2026-12-24: the opt-out form was sent and a verification code arrived by email. The page is still up. Whether the code was entered is not known.
- Earlier: 2026-12-24: searched the name page. One entry on it matches the subject. The opt-out form is filled in with the page address; the human check and Send are left for the person.
- Earlier: Form staged 2026-08-20 08:05 UTC, blocked on CAPTCHA. Route: ufind.name/opt-out, which takes ONLY a page URL - no name, no email, no message field - plus a CAPTCHA. The page loads BOTH an hCaptcha and a reCAPTCHA widget (two textareas, h-captcha-response and g-recaptcha-response), which is unusual and may mean either will satisfy it or that one is vestigial. NO PUBLISHED EMAIL ANYWHERE on the site, so this form is the only route. THE SUBSTANTIVE FIND IS THE PAGE ITSELF: ufind.name/[PERSONAL]+[PERSONAL] is a name-aggregate carrying 331 records across many unrelated people of the same name, and it republishes HISTORICAL WHOIS REGISTRATION DATA - 30 domains with registrant name, contact address and phone as recorded before registrar redaction became standard. That is a data source not represented anywhere else in this project: pre-GDPR WHOIS snapshots are archived and resold by domain-intelligence firms, and a removal here does nothing about the upstream archives.

## Steps

*Written for anyone, not just the person who filed the original request.*

1. **Search your first and last name** at https://ufind.name/. You get one long page for everyone with that name. Leave out the middle name, because that only shows Google results.
2. **Look for yourself on it.** Use your browser's find command for your past streets, phone numbers and email addresses. Read to the very end: the last section lists domain names, with the owner's email address and home address as they stood years ago.
3. **Copy the page address** and open https://ufind.name/opt-out.
4. **Paste the address, tick "I am human" and press Send URL.** This page has no email box, but a code was emailed after sending it, so expect a second step that asks for your email address. Keep the tab open.
5. **Watch for an email from support@ufind.name** titled "Verification code". It holds a 32-character code and no link, so it most likely has to be typed into the page you sent the form from.

## Gotchas

- **Both an hCaptcha and a reCAPTCHA load on the page** — two response
  textareas, `h-captcha-response` and `g-recaptcha-response`. Unusual; either
  one may satisfy it or one may be vestigial. Hand off regardless.
- **The page is a name-aggregate, not a profile.** `/{First}+{Last}` returns
  every record the site holds for that name, which can be hundreds of records across
  many unrelated people. Because the opt-out form operates on a URL, removal is
  necessarily at page granularity. That is the site's own design, not a choice
  the requester makes, but it is worth telling the human before they submit:
  strangers' records come down too. That is not a harm to them, but it should
  not be a surprise.
- **Read the page before submitting, because it names its sources.** This one
  carries CV and social-profile entries, vehicle and real-estate records, and —
  the find worth the whole exercise — a block of **historical WHOIS
  registrations** with registrant addresses and phone numbers (§67).
- **Do not confuse an aggregate hit with a match.** Most of the records
  belong to other people with the same name. Establish which are actually the
  subject's by matching against known prior addresses before claiming any of
  them; see §60 on not asserting more than the evidence supports.

## Verification

Open the same page again after a week or two. The form works on the whole page, so the page may be gone altogether. If it is still there, look for the entries that were yours.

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
