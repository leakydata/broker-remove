# Findpeoplefast Net

- **Opt-out:** https://findpeoplefast.net/company/remove-my-info
- **Email:** support@findpeoplefast.net — **unverified, may bounce**
- **Method:** web_form — Web form.
- **Domain:** findpeoplefast.net
- **Priority: 2.**

## Status

- Current: `submitted` (updated 2026-12-24)
- Note: 2026-12-24: the human check is gone, but the form needs a link to a page there and none was found. Named in the request sent to CocoFinder support.
- 2026-12-21: The removal page is now behind a Cloudflare "Verify you are human" checkbox that did not clear by itself.
- Note: 2026-11-16 Retried the removal form in a real browser: Cloudflare passed, then the origin returned 522 (connection timed out). Site is down, not blocking; retry later.
- Earlier: ADDITIONAL FINDING: their on-site people search is not a search of their own index at all -- submitting it opens AFFILIATE REDIRECTS to third-party brokers, carrying the query in the URL. Observed: truthfinder.com/search/?...utm_campaign=findpeoplefast...firstName=[PERSONAL]&lastName=[PERSONAL] and intelius.com/phone/search/?...utm_campaign=findpeoplefast...phone=<number>. So a consumer trying to find their own profile URL in order to satisfy the removal form's required URL field instead hands their name and phone number to two further brokers as affiliate traffic. The removal route is not merely broken, it is a funnel.

## Steps

1. Email `support@findpeoplefast.net`.
2. Insist every former address and disconnected number is searched.
3. Ask whether relatives-and-associates listings are removed too.
4. Ask suppression versus one-time, and for the upstream sources.

## Gotchas

- **There is a form behind the removal page.** "Filling out this form" opens a Google Form asking for name, email and the link to your profile page.
- **The form accepts only a link that starts with findpeoplefast.net/person/.** It rejects a results page or a sister site's link. If you cannot find your page, email support instead.
- **State filters lead to a 404,** and the results page showed only its first page of names, so you may not reach your own page.
- **The search box also passes your name to advertisers.** Its own results are in the new tab.
- **Ask about relatives.** Your name can stay on a relative's page after your own is gone.
- The human check seen on 2026-12-21 was not there on 2026-12-24.

Same shape as `fastpeoplesearch_io.md`, and the same two asks that routinely go
missing: **former identifiers**, because the index is built from them, and
**relatives and associates**, because a profile-scoped deletion leaves the subject
named on other people's listings as a "related person".

That second one is worth insisting on. Reciprocal listings mean a person can be
found through a relative's page after their own is gone, and no confirmation will
mention it because the request was read as being about a profile.

## Verification

Re-run the public search on each former address and each old number separately,
and search a relative's listing for the subject's name in the related-persons
block — that is where a profile-scoped removal leaves residue.

## One Cloudflare account, seven front ends (updated 2026-08-19)

Four sites answered a consumer request within twenty-five minutes of each other
with a **byte-identical** message — same wording, same five bullets, same closing
sentence:

> "To ensure we accurately locate your specific record and **avoid inadvertently
> removing another individual's information**, we need a few more details to
> cross-reference our database.
>
> Profile Page URL(s) ... Full Name ... Associated Address ... Associated Phone
> Number ... Associated Email Address
>
> Once we receive these details, we will immediately locate the matching profile
> and proceed with your removal request."

DNS settled it. All four resolve to the **same Cloudflare nameserver pair**, and so
do three more sites in the tracker:

    coleman.ns.cloudflare.com + paloma.ns.cloudflare.com

    cocofinder.com          fastpeoplesearch.io     findpeoplefast.net
    realpeoplesearch.com    searchpeoplefree.net    truepeoplesearch.net
    usphonelookup.com

Cloudflare assigns a nameserver *pair* per account, so seven domains sharing the
identical pair is one account — the strongest structural family signal available
without insider knowledge. See [[_BROKER_FAMILIES]] for the ranked signal list and
the false-positive rule that matters here.

> **Write to the family, not the brand.** Four separate threads were doing the same
> work. Naming all seven in each reply and asking them to confirm the shared
> operator turns four conversations into one — and surfaces the three that had not
> been contacted at all.

## The request is reasonable; the framing is the problem

Unlike most "send us a profile URL" deflections, this one gives a real reason, and
it is the right reason: on a common name, removing a guessed profile takes down an
uninvolved stranger's listing. That concern deserves to be taken seriously rather
than argued with.

What to push back on is narrower — **the URL as a precondition**:

> **You can query your own index by any field. The requester can only query it by
> name, through a public search box, and read back whatever you choose to display.**
> A request scoped to the URLs a person happens to find is scoped to their search
> skill, not to what the broker actually holds.

The move that works: supply everything *except* the URL, point out that the
date-of-birth-plus-address-history combination is unique and therefore resolves
their accuracy concern completely, and offer the links only if that genuinely is
not enough. Then ask them to state any one-profile-per-request limit plainly rather
than letting it emerge later.

Still open across all four: standing suppression versus point-in-time deletion, and
whether they store the data or display an upstream partner's results.

## The form that requires an artifact the site will not issue (updated 2026-08-19)

Better placed than its sibling — the Google Form behind `/company/remove-my-info`
is **live** (CocoFinder's was taken down by Google for a Terms of Service
violation). But it is unusable for a different reason.

The form's fields:

    First Name *          Last Name *          Your Email *
    URL (Please paste the URL you request to remove) *
    Leave a message
    Removal Confirmation *  "I acknowledge that my information will be removed
                             within two business days."

**The URL is required.** And the site will not produce one:

- the on-site people search accepts a name and then **does not navigate** on
  submit — the page simply stays where it is;
- guessed profile paths in the obvious shape (`/name/<first>-<last>/<state>/<city>`)
  return a 404, and the 404 page is monetised with competitor advertising.

> **A removal route that requires a profile URL is only as good as the site's own
> search.** When the search does not work, the requirement is not a verification
> step — it is a precondition the requester has no way to satisfy, and the broker
> never has to refuse anything.

That is worth distinguishing from the ordinary "send us the profile link"
deflection, which is at least satisfiable with effort. Here the door is locked and
the key is not issued.

**Two further notes on the form itself:**

- It is a Google Form that captures the **submitter's signed-in Google account
  address** alongside the answers. Check which account the browser is signed into
  before submitting, and treat that address as disclosed.
- The confirmation checkbox commits *them* to two business days, which is a
  useful thing to have agreed in writing — if the submission ever goes through.

`support@findpeoplefast.net` is the same autoresponder loop as the rest of the
family: it re-sent its "we need a Profile Page URL" template in reply to a message
that already contained every field it asked for. See [[cocofinder]].

Family: Cloudflare pair `coleman` + `paloma`, seven brands. See
[[_BROKER_FAMILIES]].

## The search box is an affiliate funnel, not a search (updated 2026-08-19)

The removal form requires a profile URL. The obvious way to get one is the site's
own people search. Submitting it does not return results — it **opens third-party
brokers in new tabs**, with the query embedded in the URL:

    truthfinder.com/search/?…utm_campaign=findpeoplefast…firstName=…&lastName=…
    intelius.com/phone/search/?…utm_campaign=findpeoplefast…phone=…

Both carry `utm_campaign=findpeoplefast` and an affiliate sub-ID. The name went to
one; the **telephone number** went to the other.

> **A consumer trying to find their own profile URL — in order to satisfy this
> site's own removal form — instead hands their name and phone number to two
> further data brokers as affiliate traffic.**

That reframes the entry. It is not simply that the removal route is broken; the
only route the site offers for satisfying its required field routes the requester's
identifiers *outward*. Whether or not that is deliberate, it is the effect.

**Practical consequences:**

- **Do not use a people-search site's own search box to locate your profile for an
  opt-out.** Use an external search engine with a `site:` restriction instead, so
  the query never reaches the broker or its partners.
- **Watch for new tabs opening on a search submit.** A search that navigates away
  from the domain is an affiliate handoff, not a query — and the "no results"
  appearance is just the original page sitting unchanged behind them.
- If a phone number appears in an outbound affiliate URL, treat it as disclosed to
  that partner and add the partner to the removal list if it is not already there.

See [[_SILENT_FAILURES]] §55 for the required-field blocker this compounds.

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
