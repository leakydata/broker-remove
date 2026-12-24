# Contributing

The most valuable thing you can contribute is a **broker playbook** — a
`brokers/<x>/<id>.md` describing how one broker's opt-out actually works, including
the parts that waste people's time. Registry entries are easy; playbooks are where
the real knowledge lives, and they're what makes the next person's removal fast.

You do not need to be a programmer to contribute one. If you opted out of a site
manually and took notes, that's a contribution.

## Adding a broker

1. Add an entry to `data/curated_brokers.json`:

   ```json
   {
     "id": "examplebroker",
     "name": "Example Broker",
     "domain": "examplebroker.com",
     "priority": 3,
     "method": "web_form",
     "optout_url": "https://examplebroker.com/opt-out",
     "needs_email_confirm": true,
     "email_to": "privacy@examplebroker.com",
     "notes": "One line on anything surprising."
   }
   ```

2. Run `uv run scripts/build_registry.py` then `uv run scripts/validate.py`.
3. Write `brokers/<x>/<id>.md` using `brokers/_TEMPLATE.md`, where `<x>` is the first character of the id (digits go in `0-9/`). `scaffold_playbook.py` puts it in the right place for you.
4. Open a pull request.

### Fields

| Field | Meaning |
|---|---|
| `id` | lowercase, underscores, stable — it's the key everything joins on |
| `priority` | 1–5. **5** = upstream aggregator or very widely scraped; **1** = niche |
| `method` | `web_form`, `web_form_captcha`, `email`, `account_required`, `postal`, `phone` |
| `needs_email_confirm` | `true` if the request is void until a link is clicked |
| `email_to` | **Verify this address.** See below. |

## Verify email addresses — do not guess

`privacy@<domain>` is a coin flip. We shipped a request to
`privacy@peoplefinders.com` and it hard-bounced with a 550; the real contact was
`customercare@peoplefinders.com`.

This matters more than it sounds: **a bounced request looks exactly like a pending
one.** Someone can believe they opted out for months while nothing happened.

Find the real address in the broker's privacy policy, or in a state data broker
registry — California, Vermont, Oregon and Texas all require registration and
publish contact details. If you send one, check for a bounce and record the result.

`email_verified` means **there is positive evidence the address accepts mail** —
a reply, an acknowledgement, a ticket reference — not that it looks plausible.
Set `email_verified_by` alongside it (`delivery_evidence`, `privacy_policy`,
`state_registry`, `broker_reply`, `bounced`) so the claim says on what basis.

This matters more than it sounds. The field once defaulted to `true` for every
bulk-imported entry, so 504 of 536 addresses asserted a verification nobody had
done, and the validator check that keys off it passed silently on all of them.
Four of the first thirteen such addresses hard-bounced. Three of those brokers
published no alternative address anywhere on their site.

**An address that has answered outranks one that was filed.** The contact on a state
registration is often one employee, the accounts desk or the tax department. If a
privacy mailbox has replied, keep it in `email_to` with `broker_reply` (or
`delivery_evidence` for an automatic reply) and put the filed one in `email_alt`.
`import_state_registries.py` leaves such rows alone.

Two bounce classes are worth knowing because neither means the address is wrong:

- `550 5.7.133 SenderNotAuthenticatedForGroup` (Microsoft 365) and *"the group you
  tried to contact may not exist, or you may not have permission to post"*
  (Google Workspace) both mean the published address is an **internal-only
  distribution group**. It exists; it simply rejects the public. Look for a second
  address in the privacy policy — `dpo@`, `privacyrequests@`, `legal@`.
- A **persistent soft bounce** ("delivery incomplete, will retry") can be a dead
  domain: a DNS SERVFAIL looks temporary to the sending server, so it retries for
  48h before failing. Run `host <domain>` on any soft bounce that survives a day.

## Writing a good playbook

The template has the structure. What makes one genuinely useful:

- **Name the step that silently eats data.** LexisNexis and Acxiom both discard
  typed values that weren't committed with "Add Person" / "+", and only complain at
  the very end. That single sentence saves someone twenty minutes.
- **Say where the CAPTCHA is** — page load or submit. Page-load gates (Cloudflare on
  PeopleFinders) block automation entirely; submit gates don't.
- **Record scope limits honestly.** LexisNexis suppression doesn't touch
  FCRA-regulated products. PeopleConnect only covers name searches, not phone or
  address lookups. "Removed" is rarely total, and pretending otherwise is worse
  than useless.
- **Note the fallbacks** — phone number, postal address, privacy email.
- **Flag upsells.** Some "opt-out" pages funnel into a paid removal service. The
  free statutory path always exists.

## A B2B letter that lists only consumer webmail cannot find anything

This is the most expensive mistake available when writing to a contact-enrichment,
sales-intelligence or email-finder company, and it is invisible: the reply comes back
truthful, negative, and final.

**Their index is not keyed to personal email.** Hunter put it plainly when asked:

> *"no, we can't search by name or phone number. Our system only ever indexes
> professional email addresses, so a personal one doesn't function as a lookup key…
> gmail and other consumer webmail addresses aren't something we collect or store at
> all, by design, not just 'not found'."*

So a letter listing four Gmail addresses gets searched exactly as sent, returns nothing,
and the ticket closes as resolved. Nobody has done anything wrong and the outcome is
worthless.

**Three keys belong in every B2B letter, and none of them is a consumer address:**

1. **Any former institutional or work address**, even — especially — a closed one. A
   university or ex-employer address is the single likeliest thing in a B2B index under
   someone's name. Mark it inline as closed so no verification link is ever sent there,
   and say that any "confirm by email" step attached to it is unusable by design.

2. **The public profile URL**, given explicitly as a *suppression key rather than a
   search hint*. A public profile is re-scraped continuously, so an exclusion keyed to
   nothing is undone at the next pass. It is the only identifier a person can supply
   that is both stable and is itself the collection input.

3. **An instruction to search their own constructed addresses.** These files hold
   `first.last@employer` patterns generated from a name and an employment history rather
   than observed anywhere — Lusha's disclosure records the provenance of one such address
   in its own words as *"guessed emails based on full name and company email
   structures."* **A person cannot list an address that was invented for them.** Ask the
   company to generate the same patterns from the employment history it already holds and
   search those. Nothing new enters their systems: they are being asked to search what
   they have, not to reveal what it says.

And ask the binary that a template cannot answer by accident: **was anything found, or
nothing?** *"Any data we have associated with the info provided will be removed"* is true
whether they held a full record or nothing at all.

## What this project won't take

- **CAPTCHA-solving integrations**, whether a paid service or a local model. Partly
  terms-of-service, mostly that it backfires: brokers reject requests they flag as
  automated, so a defeated CAPTCHA can get a request thrown out rather than
  honored. The supported route for a gated site is
  `scripts/make_optout_email.py` — brokers must honor written requests under state
  privacy law, and email has no CAPTCHA.
- **False or inflated status claims.** The protected-person path
  (`make_protected_person_request.py`) is for people who genuinely hold or held
  those roles. Filing a present-tense claim for an ended role, or citing a statute
  as compelling when it isn't, gets requests declined and poisons the well for
  people who legitimately qualify.
- **Anything that submits more personal data than a form requires.** Every optional
  field filled is extra data handed to a data broker.
- **Scraping brokers for personal data.** This project removes data; it does not
  collect it.

## Verify addresses in bulk

`scripts/verify_emails.py` fetches each broker's privacy and contact pages,
extracts the addresses they publish, and compares them with the registry:

```bash
uv run scripts/verify_emails.py --unverified --limit 40           # propose
uv run scripts/verify_emails.py --unverified --limit 40 --apply   # write
uv run scripts/verify_emails.py --ids spokeo,radaris --apply
uv run scripts/verify_emails.py --filed --limit 3000              # state-registry addresses
```

`--filed` matters because an address filed with a state registry is real but often
belongs to one employee or a general mailbox. It counts as verified, so
`--unverified` never looks at it. The full run takes a while.

Verdicts are deliberately five-way, because collapsing them is how a working
address gets marked dead:

| Verdict | Meaning |
|---|---|
| `CONFIRMED` | the registry address appears on the broker's own site |
| `REPLACE` | the site publishes a better, more privacy-specific address |
| `NO_EMAIL` | site is up, publishes no address (a form or phone may still exist) |
| `BLOCKED` | site is up but refuses automated requests — says nothing about the address, so the flag is left untouched |
| `UNREACHABLE` | domain does not resolve, or nothing answers |

Nothing is written without `--apply`. Run `build_registry.py` afterwards.

## Running anything in this repo

All scripts run through [uv](https://docs.astral.sh/uv/) — no virtualenv, no
`pip install`, no Python setup:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh    # macOS/Linux, one time
uv run scripts/validate.py                          # then just run things
```

Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

Each script carries inline PEP 723 metadata declaring its Python requirement, so
uv fetches an interpreter automatically. Dependencies are deliberately empty —
everything is standard library, so this keeps working without a lockfile going
stale.

## Testing

```bash
uv run scripts/validate.py          # schema, duplicates, missing playbooks
uv run scripts/build_registry.py    # regenerate data/brokers.json
```

`validate.py` exits non-zero on errors, so it works as a pre-commit check.

Run `bash scripts/gate.sh` before every commit. Never commit `data/profile.json`,
`data/removal_status.json`, or `outbox/` —
they hold personal data and are gitignored. Check with `git status` before pushing.

## This repository is public — never commit personal data

The registry and playbooks are meant to be shared. The *person* using them is not.

`data/profile.json`, `data/removal_status.json` and `outbox/` are gitignored, but
gitignoring the source is not sufficient on its own. The failure mode that actually
bites is **tooling that copies text from a protected file into a tracked one** —
a status note containing an email address, scaffolded into `brokers/<x>/<id>.md`, is
laundered straight into public git history. That happened in this repo and is why
`scripts/redact.py` exists.

Two guards, both automatic:

- `scaffold_playbook.py` redacts profile values as it writes, replacing them with
  `[EMAIL]`, `[PHONE]`, `[PERSONAL]`, `[YEAR]`.
- `validate.py` **fails with an error** if any tracked file contains a value drawn
  from `profile.json`. Run it before every push:

  ```bash
  uv run scripts/validate.py     # exits non-zero on a leak
  uv run scripts/redact.py       # lists leaks on their own
  ```

When writing a playbook by hand, describe the *pattern*, never the person. "A
broker displayed a masked phone number the profile did not have" teaches the same
lesson as naming the number, and costs the author nothing.

Note that git history is permanent: a leak that is committed and later deleted is
still in the history and still public. Catch it before the commit.

## Working with a human in the loop

`scripts/handoff.py` queues the steps that need a person — CAPTCHAs, confirm
clicks, phone calls — so they can be cleared in one sitting instead of
interrupting someone once per broker.

```bash
uv run scripts/handoff.py list      # what's waiting, and roughly how long
uv run scripts/handoff.py done <broker>
```

The queue is gitignored: entries can contain single-use verification URLs.

Two rules make it work:

- **Every entry stands alone.** Broker, URL, exact steps. An entry that depends
  on a browser tab still being open is worthless an hour later, and that is
  usually how long it waits.
- **Notify per batch, not per item**, and lead with the cost — "4 CAPTCHAs, ~5
  min" tells someone whether to do it now. Anything that expires (24-hour
  confirmation links) goes first and gets said out loud.

