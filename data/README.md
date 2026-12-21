# What is in `data/`

## Use these

| File | What it is | Edit it? |
|---|---|---|
| `brokers.csv` | The registry as one table: id, name, domain, priority, method, opt-out URL, email, route evidence, playbook path. | No, generated |
| `brokers.json` | The same registry with every field. | No, generated |
| `curated_brokers.json` | The source the two above are built from, together with the Optery slug list. | **Yes** |
| `dead_addresses.json` | Addresses known to be dead, and how each one fails. | Yes, when a letter bounces |
| `profile.example.json` | Template for your private `profile.json`. | Copy it |

Rebuild the generated files with `python3 scripts/build_registry.py`.

**Route evidence**, strongest first: `replied` a person there answered ·
`delivered` a message or autoresponder arrived · `published` the company printed
the address itself · `filed` it appears on a state register and nothing more ·
`none` no evidence.

**Priority**: 5 is an upstream aggregator or widely scraped site, 1 is niche.

## The maintainer's progress, not yours

`removal_ledger.json`, `coverage.json`, `corroboration.json` and
`reply_evidence.json` describe one person's requests. Ignore them for your own
status, which lives in the gitignored `removal_status.json`. A profile with
`"shared_ledger": false` (the default for a new one) never writes to or adopts
from the ledger.

## Your private files (gitignored)

`profile.json`, `removal_status.json`, `handoff_queue.json`, `reverify.json`.

## Research and working data

Inputs and outputs of the discovery and verification scripts. Safe to ignore
unless you are working on the registry itself.

| File | Contents |
|---|---|
| `register_profiles.json` | State-register filings: contacts and declared data categories |
| `broker_families.json`, `broker_leads.json` | Operators and brand names derived from the California register |
| `playbook_aliases.json` | Brokers whose playbook lives under another id |
| `optery_*` | Directory import: slugs, resolved domains, extra contact details |
| `address_published.json`, `contact_discovery.json`, `contact_precheck.json` | Checks on whether contact addresses are published and deliverable |
| `route_check.json`, `route_has_form.json`, `optout_page_scan.json` | Checks on opt-out URLs and removal pages |
| `redaction_allowlist.json`, `people_allowlist.json` | Narrow exemptions for the privacy check |
