# Broker families — one letter can cover dozens of sites

Many "different" data brokers are one company running a template across every US
state. They share a single privacy contact, so **one well-scoped letter naming
every property covers all of them** — and is far more likely to be actioned than
fifty near-identical emails landing in the same inbox on the same morning.

## Families found so far

| Contact | Sites | What they are |
|---|---|---|
| `privacy@courtrecords.us` | **51** | `<state>courtrecords.us` for every state |
| `privacy@infotracer.com` | **48** | InfoTracer + `<state>arrests` for every state |
| `contact@licensedata.org` | **10** | California professional-licence sites (nursing, contractors, firearms, notaries…) |
| `support@mailer.intelius.com` | 5 | PeopleConnect: criminalrecords.com, publicrecords.com, reversephonelookup, snoopstation, peoplefinder |
| `support@verifyrecords.com` | 4 | verifyrecords, verifypublicrecords, arrestwarrant.org, texaswarrantroundup.org |
| `privacy@eab.com` | 2 | EAB, Appily |
| `notice@tunnldata.com` | 2 | Tunnl, Deep Root |

**120 brokers reachable through 7 addresses.**

## Finding them

Group pending brokers by `email_to` in `data/brokers.json` — any address with more
than one broker attached is a family. Worth re-running as the registry grows.

## Writing the letter

- **Name every property explicitly.** "All properties you operate" invites a
  narrow reading; an enumerated list does not.
- **Ask which properties held a record.** The answer maps the family for you and
  surfaces sites the registry may have missed.
- For arrest, warrant and court-record families, also ask them to **disclose any
  entry attributed to you and its source** — not only to remove it. A common name
  attracts misattribution, and you cannot correct a record you have never seen.
- Send **one** letter per family. Fifty separate emails to one privacy team reads
  as a mail flood and gets triaged accordingly.

## Remaining families (as of the latest sweep)

| Contact | Sites | Notes |
|---|---|---|
| `support@mailer.intelius.com` | 5 | criminalrecords.com, publicrecords.com, reversephonelookup, snoopstation, peoplefinder — PeopleConnect properties **not** covered by the main suppression portal |
| `privacy@eab.com` | 2 | EAB, Appily (education/student data) |
| `notice@tunnldata.com` | 2 | Tunnl, Deep Root (political audience data) |

**The long tail is genuinely long: 374 brokers now have a unique contact each.**
Family consolidation was worth roughly 120 brokers for 7 letters; beyond that,
there is no shortcut and it becomes a paced sending exercise.

## Hosted rights portals — a different shape of contact

A growing number of larger firms use a third-party privacy platform rather than
their own form:

- **OneTrust** — `<company>-privacy.my.onetrust.com/webform/<uuid>/<uuid>`
  (Affinity Solutions). Usually one right selectable per submission; email
  verification follows.
- **TrustArc** — `submit-irm.trustarc.eu/services/validation/<uuid>`
  (Dun & Bradstreet). **The bare host returns 400** — the full validation path
  with the company's UUID is required.
- **Transcend / Ketch / Osano** appear similarly.

These UUIDs are not discoverable by guessing. Find them in the company's **privacy
policy**, not on its homepage or in its support replies — the same lesson as
`_DEFLECTIONS.md` §7: the policy page is written for regulators and carries the
real route.

## Spotting a family from the ticket number

Brands that look independent often share one privacy queue, and the **support
ticket reference is the tell**. Three brands in this registry — a background-check
site, a court-records aggregator, and a court-case search site — all issued
Zendesk references in the same numeric range on the same day:

| Brand | Reference |
|---|---|
| court-records aggregator | 5381**35** |
| background-check site | 5381**36** |
| court-case search | 5386**31** |

Consecutive and near-consecutive numbers from one Zendesk instance. A fourth,
unrelated site issued `127xxx` — a different instance, therefore a different
operator.

That single observation collapses **52 separate registry entries** into one
contact, because the family includes a `<state>courtrecords.us` domain for nearly
every US state. One letter naming all of them, sent to the shared queue, does the
work of fifty.

**How to use this:**

- Record the reference number for every ticket, not just the fact that one was
  issued. It is free, and it is what makes the pattern visible later.
- When two brands return references in the same range, write one letter that
  **names every domain in the family explicitly**, so there is no ambiguity about
  scope and no chance of a partial removal being reported as complete.
- Sequential numbers also tell you roughly how much volume the queue handles,
  which is a decent proxy for whether a slow reply means backlog or neglect.

## Rebrands surface as an address on a different domain

A bulk check of published privacy contacts turned up two entries whose site
publishes a privacy address on a **completely different domain**:

| Registry says | Site publishes | What it means |
|---|---|---|
| `privacy@intentgine.com` | `privacy@pharosiq.com` | Intentgine now operates as PharosIQ |
| `privacy@iwave.com` | `privacy@kindsight.io` | iWave now operates as Kindsight (`iwave.com` redirects to `kindsight.io/iwave/`) |

Neither is an address correction — both are **companies that changed name**, which
is the same class as the acquisition redirect in `_DEFLECTIONS.md` §11 but found
without needing the broker to tell you.

This is worth doing deliberately, because the failure is silent in both
directions: writing to the old domain may bounce, or may reach an abandoned
mailbox that no longer has anyone behind it. A cross-domain privacy address on a
broker's own site is the cheapest rebrand detector available — no research
required, it falls out of the verification sweep for free.

**Check the redirect too.** `iwave.com` resolving to `kindsight.io/iwave/`
confirms the relationship rather than leaving it as an inference from a shared
contact address.

## Detecting a family from the privacy address alone

The cheapest signal in this whole project: **a broker whose published privacy
contact lives on another broker's domain**. No WHOIS, no corporate filings, no
reading of terms — the site has told you, in its own privacy policy, which desk
handles it.

`scripts/family_scan.py` groups the registry by contact address and marks each
member's status. Across 1,002 tracked brokers it found **115 whose privacy
address belongs to a different broker in the registry**, in these shapes:

| Shape | Example | What it means |
|---|---|---|
| One mailbox, dozens of state-named sites | 51 `*courtrecords.us` sites → `privacy@courtrecords.us` | A network, not fifty-one companies |
| A brand's address on unrelated-looking sites | `sheriffsdepartment.net`, `recordsquarry.com`, `instantcheckspy.com` → `truthfinder.com` | Affiliate fronts, or quietly-owned brands |
| A shared support mailbox on a mailer subdomain | five sites → `support@mailer.intelius.com` | One operator behind several products |
| A rebrand giving itself away | `intentgine` → `privacy@pharosiq.com` | The new name, before anyone announced it |

### The half that saves work

One letter naming every sibling is **one ticket** with an unambiguous scope,
instead of one ticket per brand — each re-verifying identity, each restarting a
clock, each an opportunity to be refused. With a daily send cap that is the
difference between a week and an afternoon. Fifty-one court-record sites went out
as a single message.

### The half that creates silent gaps

**A sibling your letter did not name is a sibling nobody removed** — and in the
tracker it is indistinguishable from one that was, because the request did go to
the right address. Sharing a contact is evidence of a shared **desk**; it is not
proof of a shared **database**, and no broker will volunteer that your request
was narrower than you assumed.

So `family_scan.py --actionable` reports the case that matters: a group where
some members have been written to and others are still pending. That is a prompt
to reply on the existing ticket naming the rest, not to open a new one.

### Ask the question that has no bad answer

Where a site merely *publishes* another company's address, it may be a front
rather than a subsidiary. So ask both halves at once:

> *"Please confirm whether these sites are handled by you. If they are, extend my
> request to cover them explicitly. If they are not, please tell me who does
> operate them."*

Confirmation extends the request. Denial names the real operator. Both outcomes
are progress; only silence is not.

### A caution from the same scan

A near-miss check for addresses one character away from a common role name turned
up `dprivacy@forddirect.com` — which looks exactly like a typo for `privacy@` and
is the **genuine published address**, confirmed against their own site. It also
turned up `optout@` on four sites, flagged only because `opt-out@` exists too.

Never auto-correct an address that looks wrong. Flag it, then verify it against
what the broker publishes. The one address in that batch that really was a typo —
`rivacy@truthfinder.com`, missing its leading `p` — would have bounced silently at
a domain that does exist, which is the worst kind of wrong address to hold.

## Ticket numbers give away a shared helpdesk

A helpdesk hands out ticket references from one sequence per tenant. So two brands
that look unrelated — different names, different domains, different reply addresses
— will issue numbers a few hundred apart if one company is behind both, and a few
million apart if not.

Three brands in this project number from a single sequence:

    537420   InfoTracer          (and its 46 state arrest-record sites)
    538631   CourtCaseFinder
    538837   IDStrong

**Why this is better evidence than it looks.** The number is assigned by the vendor
rather than chosen by the broker, and nobody involved thinks of it as identifying —
there is no incentive to obscure it and no reason to notice it leaks. It is the
kind of signal that survives precisely because it is beneath attention.

**Why it is still only a question.** A shared Zendesk instance is not a shared
database. Two companies can use one support vendor, or one agency can run the desks
of several clients. So the finding is a *question to put to the operator*, never a
fact to record — and the question is worth putting because every answer helps:

- *Same operation?* → one request covers all of them; name the properties.
- *Same vendor only?* → pursue them independently, nothing lost.
- *Some other relationship?* → they name the entity that actually holds the
  records.

`scripts/family_scan.py --tickets` clusters recorded ticket references and reports
where more than one brand shares a window. It is deliberately conservative:

- **Six digits minimum.** An earlier version matched five-digit numbers and
  cheerfully grouped two unrelated brokers because one note mentioned a **ZIP
  code**. Five-digit "references" are postcodes far more often than tickets.
- **The window is adjustable** (`--window`, default 5000). Wide enough to catch a
  busy desk's numbering over days; narrow enough that unrelated instances do not
  collide.

Compare the strength of the signals available from outside:

| Signal | Strength | Why |
|---|---|---|
| Shared privacy address on another broker's domain | Strong | The broker published it themselves |
| Word-for-word identical support template, same day | Strong | One desk, one macro |
| Ticket numbers in one sequence | **Moderate** | One vendor tenant; may be an agency |
| Similar domain name | Weak | Proves nothing; cheap to ask about |

## A form's own policy link can name a third brand

Found while working an education-data company's privacy form: the line *"Our
Privacy Policy can be found here"* pointed at a **different domain** from either
the company that sent the link or the brand on the form's letterhead.

    EAB  →  sends a form branded  Appily  →  whose policy is hosted at  cappex.com

Three names, one operation, and the evidence was a link target nobody thought
about. It is the same class of signal as a cross-domain privacy address — an
internal reality showing through a surface that was never curated for consistency —
and it costs nothing to check.

**Where to look, in rough order of how often it pays:**

| Place | What to check |
|---|---|
| Privacy contact address | Does the domain match the brand? |
| The form's "Privacy Policy" link | Same |
| The form's own URL or vendor tenant ID | Two brands sharing one OneTrust tenant UUID are one customer |
| Ticket numbers | Nearby numbers mean one helpdesk tenant |
| Reply-to and bounce paths | A DSN naming a different mailbox reveals the alias behind the published address |

The OneTrust tenant ID is worth singling out. A OneTrust form URL has the shape
`/webform/<tenant>/<form>` — **the first UUID identifies the customer**. Two brands
whose forms share that first UUID are the same OneTrust customer, whatever names
appear on the pages. That is close to conclusive, and it is sitting in the address
bar.

## The rights portal's hostname names the parent

A broker whose privacy request routes to a portal on **someone else's corporate
domain** has told you who owns it.

Connected Investors answers privacy mail by directing consumers to
`firstam.service-now.com` — a **First American** ServiceNow tenant, carrying Connected
Investors branding inside it. The brand on the page is the subsidiary; the hostname is
the parent.

This is the same detection as a privacy address on another broker's domain, and it is
often easier to spot, because a ServiceNow / OneTrust / Ethyca tenant hostname is
rarely white-labelled all the way down. Related tells worth checking on the same page:

  - the **email template's branding** — Arity's OneTrust mail is headed "Allstate
    Enterprise", and Arity is an Allstate company;
  - the **tenant UUID** in a OneTrust webform path, which is shared across every brand
    belonging to that customer;
  - the **support desk** — DrivenIQ and VisitIQ answer from one queue.

**What to do with it.** Ask the parent to apply the request across the group, and name
the siblings you know about. A tenant serving one brand today serves the others
tomorrow, and a request scoped to the subsidiary leaves the rest untouched while the
confirmation reads as complete.

## A dead charity's domain, wearing its old name

`menstoppingviolence.org` was **Men Stopping Violence**, a real organisation working
to end male violence against women for over four decades. The site says so itself:

> *"Dear visitor! We regret to inform you that the Men Stopping Violence (MSV)
> initiative has closed mid-2024 after over four decades of work to end male violence
> against women and girls."*

Immediately below that notice sits a people-search product:

> *"301 Million People / 140 Million Criminal Record / 340 Million Phone Numbers /
> 305 Million Email Addresses / 442 Million Social Profiles"*

The charity's name, its `.org`, and its domestic-violence statistics are retained as
the surrounding content -- a background-check funnel wrapped in the credibility of the
organisation that used to live there.

**As a detection pattern**, look for: a `.org` whose front page carries a "we have
closed" notice *and* a person-search box; mission-flavoured statistics used as SEO
padding around a records product; and a `/people/<name>/<hash>/` URL scheme.

**As a caution about our own judgement**, this entry was nearly dropped from a send
batch as an obvious false positive -- "we are not writing a data-broker deletion demand
to a domestic-violence charity". That reasoning was sound about the *name* and wrong
about the *entity*. One page load settled it.

**A registry entry that looks absurd is worth thirty seconds of checking before it is
dismissed.** An expired-domain repurposing is invisible from the name alone, and the
whole point of the pattern is that the name still reads as trustworthy.

## A shared internal URL path beats a shared privacy address

MugshotLook and InmatesSearcher replied to the same letter in **word-for-word identical
terms** — the greeting *"It's my pleasure to help you out today"*, the
reply-to-confirm instruction with NOT capitalised, the browser-cache advice, and the
closing line that *"all information contained in our database is public information"*.
Only the signature name, the street address and the telephone number differ.

An identical support template is good evidence. But the decisive tell is elsewhere:
both sites run their opt-out at

    /api/helper/optOutLight/search

**Nobody white-labels an internal API helper route.** A privacy address can be shared by
an outsourced desk; a support template can be bought or copied; a WHOIS record can be
proxied. A path like `optOutLight` is an implementation detail of one codebase, chosen
by one developer, and its presence on two brands means the two brands *are* one system.

**What to look for**, in rough order of strength:

  1. an identical **non-obvious URL path** — API routes, query-parameter names, the
     spelling of a token like `idv-form` or `optOutLight`;
  2. a **privacy address on another brand's domain**;
  3. a **rights portal hosted on a parent's tenant** (`firstam.service-now.com`);
  4. **ticket numbers from one sequence** issued by nominally separate brands;
  5. an **identical support template**, especially with an identical typo;
  6. replies arriving **within the same minute** from several brands.

The first three are close to conclusive. The last three are strong corroboration and
weak alone — a template can be a shared vendor rather than a shared owner.

**Use it the same way regardless:** name the siblings in one letter, ask the operator to
confirm the relationship and extend scope, and treat a confirmation that covers only the
brand you wrote to as a partial answer.

## A shared Cloudflare nameserver pair means a shared Cloudflare account

Cheap, decisive, and it belongs high in the ranked list — just below a shared
non-obvious URL path.

When a domain is put behind Cloudflare, Cloudflare assigns it a **pair of
nameservers drawn from a large pool** and, crucially, **assigns the same pair to
every domain in that account**. So two apparently unrelated brands answering on
the same pair are, in the ordinary case, two domains managed from one Cloudflare
login.

    $ dig +short NS publicdatacheck.com
    chloe.ns.cloudflare.com.
    ed.ns.cloudflare.com.

    $ dig +short NS publicinfoservices.com
    chloe.ns.cloudflare.com.
    ed.ns.cloudflare.com.

Two `dig` calls, no page loads, nothing to scrape.

**Why it outranks shared mail hosting.** `mx1.emailsrvr.com` (Rackspace),
`aspmx.l.google.com` and `*.mail.protection.outlook.com` are shared by millions
of unrelated businesses — finding two brokers on Google Workspace tells you
nothing. A Cloudflare nameserver pair is not a vendor, it is *an account within
the vendor*, which is a much smaller set.

**It also produces useful negatives.** In the same sweep, `privateeye.com`
answered on `alex.ns`/`ulla.ns` and `privatenumberchecker.com` on
`noel.ns`/`ada.ns`. Similar names, same category, **different accounts** — so a
family assumption based on branding alone would have been wrong, and the DNS said
so before a letter went out.

### Limits, and how to use it

- **Not proof.** A web agency or hosting reseller may hold many unrelated clients
  in one account. Treat a match as a strong question, not a finding.
- **Only applies behind Cloudflare.** Domains on Route 53, registrar DNS or their
  own nameservers need a different signal — for those, look at whether the mail
  provider *and* the DNS provider *and* the branding all coincide, which is
  weaker and should be phrased more tentatively.
- **State the inference and its evidence, and invite correction.** "These two
  share a Cloudflare nameserver pair, which normally means one account — if that
  is wrong, say so and I will write to them separately." That costs nothing if
  wrong, saves an exchange if right, and avoids an argument about the
  relationship instead of an answer about the data.

### Where this fits in the ranked signal list

1. identical non-obvious URL path (`/api/helper/optOutLight/search`)
2. **identical Cloudflare nameserver pair**
3. privacy address on another brand's domain
4. rights portal on a parent's tenant (`firstam.service-now.com`)
5. postmaster domain on a bounce naming a different company
6. shared ticket-number sequences
7. identical support templates
8. same-minute replies
9. shared mail vendor / shared DNS vendor — weak on its own; only worth citing
   alongside near-identical branding in the same niche

---

## Scanning the whole list for nameserver pairs (added 2026-08-19)

The Cloudflare-nameserver-pair signal (rank 2) was written up as something to check
when two brokers already look related. It is much more useful run the other way —
as a **sweep over every domain in the tracker**, looking for pairs that repeat.

It costs one DNS query per domain and finds families nobody suspected:

    # dump id + domain, then resolve NS for all of them in parallel
    cat doms.txt | xargs -P 40 -n 2 sh -c \
      'echo "$0|$1|$(dig +short +time=3 +tries=1 NS "$1" | sort | tr "\n" " ")"' \
      > ns_all.txt

    # then group by the pair
    sort -t'|' -k3 ns_all.txt | awk -F'|' '{print $3}' | uniq -c | sort -rn

639 domains resolved in a few seconds. One pair — `coleman` + `paloma` — turned out
to cover **seven** people-search brands, four of which had answered with a
byte-identical support template within twenty-five minutes, and three of which had
never been contacted at all.

> **Run the sweep before the letters, not after.** A family found in advance is one
> letter naming seven brands. A family found afterwards is seven threads, seven
> ticket numbers, and seven chances for a partial removal that each site considers
> complete.

### The false positive that matters: a shared *nameserver* is not a shared *pair*

The same sweep returned two other domains carrying `coleman.ns.cloudflare.com`:

    mainearrests.org    alina.ns.cloudflare.com  + coleman.ns.cloudflare.com
    nextroll.com        coleman.ns.cloudflare.com + rosalyn.ns.cloudflare.com

Neither is related to the seven, and neither is related to the other.

> **Cloudflare reuses individual nameserver hostnames across many accounts; it is
> the specific *pair* that is assigned per account.** Matching on one nameserver
> produces confident-looking nonsense — an ad-tech company and a county arrest-
> records site "related" to a people-search network they have nothing to do with.

So the grouping key must be the **sorted pair**, never a substring match on one
hostname. The `sort | tr` in the command above is doing real work: it normalises
the ordering so that `A B` and `B A` group together, and keeps both halves.

**And the negative still does not disprove anything.** Two brands under one owner
can sit on different Cloudflare accounts, or on different DNS providers entirely,
particularly after an acquisition. A matching pair is strong evidence of a family;
a non-matching pair is no evidence of anything.

## What the sweep actually found (2026-08-19)

Six Cloudflare nameserver pairs each covering multiple brokers in the tracker —
**48 domains across six accounts.** Every group is internally coherent, and several
retro-explain observations that had been recorded separately as coincidences.

    josh + sima  (11)   advancedbackgroundchecks · cyberbackgroundchecks
                        fastbackgroundcheck · fastpeoplesearch · peoplesearchnow
                        phonebooks · propertyreach · searchpeoplefree
                        smartbackgroundchecks · usa-people-search · usphonebook

    hans + ines  (10)   alarmscalifornia · californiabrokers · californianursing
                        californiaengineering · californiapharmacists
                        californialicensing · contractorscalifornia
                        dentistscalifornia · firearmscalifornia · notariescalifornia

    eva + igor    (8)   beenverified · bumper · freephonetracer · neighborwho
                        numberguru · ownerly · peoplelooker · peoplesmart

    coleman + paloma (7) cocofinder · fastpeoplesearch.io · findpeoplefast.net
                        realpeoplesearch · searchpeoplefree.net
                        truepeoplesearch.net · usphonelookup

    Added 2026-12-24, same pair: peoplefastfind.com · numlooker.com (9 in all)

    chloe + ed    (7)   kidslivesafe · publicdatacheck · publicrecordreports
                        publicinfoservices · quickpublicrecords
                        searchpublicrecords · spyfly

    amy + jeff    (5)   criminalrecords · peoplefinder · peoplefind
                        reversephonelookup · ussearch

Three of these explain earlier findings that had been noted without a cause:

- **chloe+ed** is why four brands returned identical Zendesk acknowledgements
  within minutes of each other, and it answers the open "how many sites does this
  cover?" question put to one of them — the answer is seven, not four.
- **eva+igor** is the BeenVerified group, and it is why two of its brands sent the
  same customer-care template on the same day.
- **hans+ines** is a set of California licence-lookup sites that were being worked
  as ten unrelated entries.

> **The sweep is worth running once at the start of a project and again whenever
> the broker list grows.** Every group above turns N letters into one, and surfaces
> siblings that were never on the list to be contacted.

### Two cautions the same data demonstrates

**Registrar default nameservers are not a family signal.** The largest group in the
sweep was 25 domains on `dns1/dns2.registrar-servers.com` — that is Namecheap's
shared default, and the equivalent traps are `domaincontrol.com` (GoDaddy),
`googledomains.com`, `dnsmadeeasy.com` and `constellix.com`. These are shared by
every customer of that provider.

> **Only *vanity-assigned* pairs carry the signal.** Cloudflare's `<name>.ns.
> cloudflare.com` pairs are allocated per account, so a shared pair means a shared
> account. A shared *registrar default* means only that two companies use the same
> registrar, which is no evidence at all.

**A non-matching pair disproves nothing, and here is the proof.** `reversephone.com`
sits on `braelyn + justin` — a different account from the eva+igor group — yet it
sent a *byte-identical* customer-care template to `peoplelooker.com` on the same
day. DNS said unrelated; the template said related; the template was right. Brands
acquired at different times commonly keep their own DNS accounts.

> **Use DNS to find families you did not suspect. Use behaviour to confirm the ones
> you did.** Neither signal subsumes the other.

### And a trap in the opposite direction: the same name is not the same company

    truepeoplesearch.com   david.ns.cloudflare.com  + kami.ns.cloudflare.com
    truepeoplesearch.net   coleman.ns.cloudflare.com + paloma.ns.cloudflare.com

Same brand string, different TLD, **different Cloudflare accounts** — and the `.net`
sits squarely inside the coleman+paloma people-search network while the `.com` does
not. These are two different operators.

> **Never assume a `.net`, `.org` or `.io` variant is the same company as the
> `.com`.** Treat them as separate entries, write to both, and do not let a removal
> confirmed by one be recorded against the other. The name is the one piece of
> evidence that costs nothing to copy.

---

## Sweeping by URL path and by IP, when nameservers fail (added 2026-08-19)

The nameserver-pair sweep is the cheapest family finder, and it has a blind spot
big enough to hide a thirteen-brand network in.

A group of people-search sites replied within three minutes of each other with a
byte-identical support template. Running the usual DNS test on them returned:

    dns1.registrar-servers.com  +  dns2.registrar-servers.com   ... for all of them

That is Namecheap's shared default. It is not evidence of anything — every
Namecheap customer resolves that way — so on the rank-2 signal alone these
thirteen brands look unrelated, and would have been worked as thirteen separate
entries.

> **A whole class of operators is invisible to the nameserver test**, namely
> everyone who never moved off their registrar's default DNS. That is a large,
> unglamorous majority.

### Two sweeps that cover the gap

**By URL path — rank 1, and conclusive on its own.** These sites all serve:

    /api/helper/optOutLight/search

One request per domain settles it:

    while IFS='|' read -r id dom _; do
      code=$(curl -s -o /dev/null -w '%{http_code}' -m 8 \
             "https://www.$dom/api/helper/optOutLight/search")
      [ "$code" != "404" ] && echo "$id $dom $code"
    done < doms.txt

**Read 429 as a hit, not a miss.** Rate limiting means the route exists and the
host is defending it; only 404 is a negative. Probing a dozen sibling domains in
quick succession will trip that — which is itself a small confirmation that one
system is watching all of them.

**By A record — corroboration, not proof.** Resolve every domain and group by
address:

    cat doms.txt | xargs -P 40 -n 2 sh -c \
      'echo "$0|$1|$(dig +short +time=3 +tries=1 A "$1" | grep -E "^[0-9]" | sort | tr "\n" " ")"'

Twelve of the thirteen clustered on three **adjacent** addresses —
`146.235.220.52`, `146.235.225.48`, `146.235.230.19`. Adjacency inside one small
range is worth more than a single shared IP, which on shared hosting can mean
nothing at all.

**And note the one that did not cluster.** The thirteenth resolves elsewhere
entirely, yet serves the same path and the same template.

> **Co-location supports a family; it does not define one.** Infrastructure moves,
> brands get migrated, and one straggler on a different host is normal. Never let a
> non-matching IP remove a brand that the path test already caught.

### Ranking, revised

The order that actually worked across both sweeps this week:

1. **Identical non-obvious URL path** — decisive alone, cheap, and immune to the
   registrar-default problem.
2. **Identical vanity nameserver pair** (Cloudflare-style) — decisive when
   present, but silent for registrar-default users.
3. **Adjacent IPs in one small range** — strong corroboration.
4. **Byte-identical support template**, especially with same-minute timing.
5. Everything previously listed.

**A caution that applies to all of them.** These thirteen present *different*
signer names, telephone numbers and postal addresses — Orlando FL on one, Woodland
Hills CA on another. Contact details are the layer most deliberately varied, so
their disagreement is not counter-evidence to anything.

## Mining an IP sweep without fooling yourself (added 2026-08-19)

Grouping all 639 tracked domains by first A record produced clusters of 23, 17, 16,
9 and 8 brands. Almost all of it was noise.

    141.193.213.10   23 brands   \
    198.202.211.1    17 brands    |  shared web hosts, PaaS
    141.193.213.20   16 brands    |  and CDN front ends
    15.197.225.128    9 brands    |
    18.165.25.x       3 each     /   (CloudFront)
    76.76.21.21       4 brands       (Vercel)
    151.101.194.159   3 brands       (Fastly)
    162.159.134.42    4 brands       (Cloudflare)

> **A big IP cluster is usually a hosting provider, and the bigger it is the more
> likely that is.** Twenty-three unrelated data brokers on one address means they
> all bought the same website builder. Treat cluster *size* as evidence **against**
> a family, not for it.

### The clusters worth testing are small and thematically coherent

Two stood out — not because of size, but because each contained a brand already
proven to be in a family:

    167.234.220.189   checksecrets · inmatessearcher · peoplesearchusa · sealedrecords
    50.87.253.236     arrestwarrant · texaswarrantroundup · verifypublicrecords · verifyrecords

`peoplesearchusa` was already a confirmed member of the thirteen-brand
`optOutLight` platform. The second group looked equally plausible: four
warrant-and-records sites on one address, obviously thematically related.

**Then the path test decided both, in opposite directions:**

    checksecrets.com          200      arrestwarrant.org          404
    inmatessearcher.com       200      texaswarrantroundup.org    404
    sealedrecords.net         429      verifypublicrecords.com    404
                                       verifyrecords.com          404

The first three joined the family, taking it from thirteen brands to **sixteen**.
The second four were rejected outright, despite sharing an IP *and* a theme.

> **Use a known member as the seed, then confirm with rank 1.** An IP cluster
> containing a confirmed family member is a lead worth one HTTP request per domain.
> An IP cluster containing four thematically similar sites is a coincidence until
> the path test says otherwise — and here it said otherwise.

That is the whole method in one line: **IP proposes, path disposes.**

### And a note on what the new members sell

The three additions run **inmate-search, sealed-records and mugshot** branded
fronts alongside the people-search ones. Same platform, same opt-out route,
materially more sensitive content. Where a family spans categories like this, the
criminal-record question in the standard letter stops being boilerplate:

> If any criminal, court, arrest or mugshot entry is attributed to me, tell me what
> it is and its source, whether or not you remove it — an entry hidden rather than
> corrected returns when the source is next ingested.

---

## Citing one sibling's granted request to the rest (added 2026-08-20)

The sixteen-brand `optOutLight` family had produced exactly one confirmed removal —
from `privaterecords`, which actioned it **from the email thread** without any form
being completed.

The consolidated letter to the other members led with that, in their own words:

> "There is already a precedent within your own platform. On 19 August,
> privaterecords wrote to me: *'From the information you provided, we have removed
> your information from our database.'* … So the request below is one you have
> already granted once, for the same person, on the same platform."

**Four confirmations came back within 28 to 36 minutes**, all quoting the same
sentence back.

> **A confirmed removal at one sibling is the strongest thing you can put in a
> letter to the others.** It is not an accusation, it concedes nothing, it costs
> them nothing to match — and it makes refusal conspicuous, because the same
> operator on the same platform has already done it once for the same person.

### Why it works better than the legal argument

The statutory framing invites a jurisdictional reply ("only California
consumers…"). The precedent framing does not: there is nothing to argue about, and
the cheapest response available to the recipient is to do the same thing their
colleague did.

**Three conditions make it usable:**

1. **Quote the sibling verbatim**, so it reads as a fact rather than a
   characterisation.
2. **Say plainly that you are not asking anyone to confirm corporate structure** —
   only which sites they actioned. That removes the one thing they might feel
   obliged to resist.
3. **Do not use it as leverage.** The letter separated the fault report about the
   broken search form from the request itself, and said so. A precedent offered as
   help lands differently from one offered as pressure.

### Sequence the family, do not blanket it

This is the practical consequence for how to work a family at all:

> **Get one member to confirm first, then write to the rest citing it.** A
> simultaneous blanket letter to sixteen brands has no precedent to lean on; a
> staggered one converts the first success into an argument for every subsequent
> request.

Five of sixteen are now confirmed. The remaining eleven get the same letter with
five precedents in it instead of one.
