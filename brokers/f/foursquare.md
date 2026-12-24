# Foursquare

- **Email:** privacyteam@foursquare.com (verified)
- **Method:** email — Statutory request by email. No web form needed.
- **Domain:** foursquare.com
- **Priority: 2.**

## Status

- Current: `replied` (updated 2026-12-23)
- Note: 2026-12-23: logged late. It answered that it can only act on a device, cookie or advertising identifier, which this project does not send. No route remains by name, email or phone.
- Earlier: 2026-08-27: THE MOST COMPLETE TECHNICAL ANSWER THE PROJECT HAS RECEIVED, and worth holding up as the standard. Foursquare answered four things almost nobody answers: (1) deletion is NOT merely unlinking the MAID from retained device-level observations but removal of the associated personal information - the edges-vs-nodes question answered directly; (2) they retain a limited record specifically to IMPLEMENT the suppression, held for compliance and 'not used for advertising or audience activation' - which is the _SILENT_FAILURES 90 suppression-hash question answered affirmatively and unprompted; (3) a submitted MAID is used only to process the request and does not thereby enter commercial use; (4) deletion is communicated downstream, though they will not give a recipient-by-recipient inventory. And explicitly: 'the request is not implemented merely as a one-time deletion that permits the same identifier to be reintroduced during a later data refresh.' They also do not require government ID. THE REMAINING PROBLEM IS THE KEY, NOT THE POLICY: the whole mechanism is gated behind a MAID, which current iOS and Android no longer show the user. Replied thanking them specifically, then asking the two questions that matter - is there a non-MAID route via persistent overnight dwell with confirm-before-delete, and DOES THE SUPPRESSION SURVIVE AN ADVERTISING-ID RESET. That second question decides whether an opt-out survives ordinary privacy hygiene.

## Steps

1. Email `privacy@foursquare.com`.
2. Frame the request as covering **two separate systems**: any consumer app or
   account data, and the location/audience data held about people who never used a
   Foursquare app.
3. Ask for MAIDs, device IDs and hashed emails to be searched.
4. Ask for the location **observations** to be deleted, not the mapping.
5. Ask what identifier they can search on **before** volunteering one.

## Gotchas

**The two-systems framing is the important part of this letter.** Foursquare is
publicly a consumer app, and that is the reading a privacy request will get by
default: someone checks the app databases, finds no account, and answers
truthfully that no record exists.

The data that matters was collected through **partner SDKs embedded in other
companies' apps** and acquired from third parties — from people who never
installed anything of Foursquare's and have no reason to think of them at all. Say
so explicitly, and ask which system held a record. Otherwise the honest answer to
the question they think you asked closes the file.

**Do not open with a device identifier.** If they do not hold one for you,
supplying it creates a new identifier in their system in order to ask them to
delete a record that may not exist. Ask first what they can search on, and whether
any *other* key would re-link a record after a device ID is deleted.

**Observations, not mappings.** A location dataset can delete the row joining a
device ID to a person while keeping every ping that produced the derived home
location — and the derived home location is the address. This is the same
distinction as `factori.md` and `evorra.md`; it is the single most useful question
to ask a location broker.

## Verification

Nothing public to search. Ask the confirmation to name the identifier types
deleted, say whether observations or only mappings were removed, list the
downstream partners notified, and state whether the suppression persists across
ingests from partner SDKs.

## They confirmed the key is a device identifier — which is why not to send one yet

Their reply splits the two rights across two channels and is unusually clear about
the mechanics:

> *"To opt out of the sale or sharing of your personal data, please submit your
> request through our Opt-Out Page. You will need to enter your **Apple IDFA or
> Android Advertising ID** and select your opt-out preferences. **This identifier is
> used only to locate and process your request — not to verify your identity.**"*

Deletion goes through a separate Privacy Portal, which "may request additional
information to verify your identity".

**So the answer to "what can you search on" is: a mobile advertising ID.** That
confirms the shape but leaves the decision open, because the letter asked a second
question they did not answer: *do you hold any **other** key?*

That matters more than it sounds:

- **If they hold no record keyed to your device**, supplying an advertising ID
  hands Foursquare a new identifier for you in order to ask them to delete
  something that may not exist. The request creates the link it was meant to break.
- **If they do**, supply it immediately — there is no downside, since they already
  have it.

One round trip settles which. Ask before fetching the identifier, not after.

## Two questions that decide whether the opt-out is durable

An advertising identifier is **user-resettable**, and on iOS it is zeroed entirely
when app tracking is declined. So an opt-out bound to that string is a weaker thing
than it appears:

  a. **If the identifier is reset, does the opt-out follow?** Or does the reset
     produce a fresh identifier with no suppression attached — leaving the person
     opted in again through an action Apple and Google actively encourage?
  b. **If a device's IDFA is all zeros**, is there a record at all, and under what
     key? It cannot be that one.

Both are asked on the thread. Neither can be answered by a form field, which is the
general lesson: **the portal captures what its fields ask; the substance goes in
the email.**

## What the opt-out page cannot cover

Three asks from the original letter reach neither channel, and were re-put on the
thread:

- whether deletion removes the **location observations** or only the mapping to an
  identifier — a sequence of overnight dwell points identifies a dwelling with no
  name involved at any stage;
- which clients and platforms **received** the data, since an opt-out binding only
  Foursquare leaves live copies wherever an audience was activated;
- whether the suppression **persists across ingests** from partner SDKs.

## They closed the ticket without answering

Fourteen minutes after the follow-up:

> *"We've reviewed your case and can confirm that all available steps and guidance
> were provided based on the information at hand. At this time, there are no
> additional actions we can take on our end."*

Read what that actually says. It is about **steps** — routes for the consumer to
use — and on that narrow point it is true: they did supply the opt-out page and the
Privacy Portal.

But the outstanding items were never requests for steps. They were **questions of
fact about Foursquare's own systems**, which only Foursquare can answer:

- Is there any key other than a mobile advertising identifier?
- Does deletion remove the location observations or only the mapping?
- Does an opt-out survive an advertising-ID reset?
- Which partners received the data?

**This is a soft close, and it is worth recognising as a category.** Nothing was
refused, so there is nothing to appeal; the ticket simply reports completion
against a definition of the request that nobody agreed to. It is more comfortable
for everyone than a refusal and leaves the requester with less.

**The reply that fits:** separate the two explicitly — *these are not steps, they
are questions about your data model* — and then ask for the refusal instead:

> *"If the answer is that Foursquare will not say, I would rather have that in
> writing than have the ticket closed as resolved. A refusal I can read is useful
> to me; a closure that describes unanswered questions as 'guidance provided' is
> not."*

That converts a soft close into either an answer or a documented refusal, and both
are better than a resolved ticket with four open questions inside it.

## Who they are, and how to reach them

*Filed by the company itself with a state data broker registry — a public
record they are legally required to keep current. Use the **legal entity**
name in any formal demand; it is frequently not the brand on the website.*

- **Legal entity:** Foursquare Labs, Inc.
- **Registered address:** 1161 Battery St, Suite 275, San Francisco, CA,
  94111
- **Filed contact email:** privacyteam@foursquare.com
- **Filed phone:** 914-355-9124
- **Website:** https://foursquare.com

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
